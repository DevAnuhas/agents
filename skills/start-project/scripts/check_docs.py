#!/usr/bin/env python3
"""Check a repository's agent instructions and docs against the start-project standard.

Errors fail the run. Warnings report drift (budgets, unlisted docs); --strict fails on them too.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from urllib.parse import unquote

EXCLUDED = {".git", "node_modules", ".next", ".turbo", ".cache", ".venv", "venv", "dist", "build",
            "out", "coverage", "target", "vendor", ".claude", ".agents", ".worktrees"}
BUDGETS = {"AGENTS.md": 700, "README.md": 400, "CONTEXT.md": 300, "ARCHITECTURE.md": 1000,
           "docs/WORKFLOW.md": 800}
NESTED_AGENTS_BUDGET = 300
DECISION_BUDGET = 1000
PLAN_DIRS = ("plans", "docs/plans", "docs/exec-plans", "exec-plans")
LINK = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
HEADING = re.compile(r"^(#{1,6})\s+(.+?)\s*#*\s*$")
FENCE = re.compile(r"^\s*(```|~~~)")
INLINE_CODE = re.compile(r"`[^`]*`")
PLACEHOLDER = re.compile(r"\{\{[^}]*\}\}")
DECISION_NAME = re.compile(r"^(\d{3,4})-[a-z0-9]+(?:-[a-z0-9]+)*\.md$")


def prose_lines(text: str):
    """Yield (line_number, line) outside fenced code blocks, with inline code removed."""
    in_fence = False
    for number, line in enumerate(text.splitlines(), 1):
        if FENCE.match(line):
            in_fence = not in_fence
            continue
        if not in_fence:
            yield number, INLINE_CODE.sub("", line)


def words(path: Path) -> int:
    return sum(len(line.split()) for _, line in prose_lines(path.read_text(encoding="utf-8")))


def slug(text: str) -> str:
    text = re.sub(r"<[^>]+>", "", text.strip().lower())
    text = re.sub(r"[^\w\- ]", "", text, flags=re.UNICODE)
    return re.sub(r" ", "-", text)


def anchors(path: Path) -> set[str]:
    found: set[str] = set()
    seen: dict[str, int] = {}
    for _, line in prose_lines(path.read_text(encoding="utf-8")):
        match = HEADING.match(line)
        if match:
            base = slug(match.group(2))
            count = seen.get(base, 0)
            seen[base] = count + 1
            found.add(base if count == 0 else f"{base}-{count}")
    return found


def markdown_files(root: Path) -> list[Path]:
    return sorted(p for p in root.rglob("*.md")
                  if not any(part in EXCLUDED for part in p.relative_to(root).parts))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path.cwd())
    parser.add_argument("--strict", action="store_true", help="treat warnings as errors")
    args = parser.parse_args()
    root = args.root.expanduser().resolve()
    errors: list[str] = []
    warnings: list[str] = []

    for name in ("AGENTS.md", "README.md"):
        if not (root / name).is_file():
            errors.append(f"missing {name}")
    claude = root / "CLAUDE.md"
    if not claude.is_file():
        errors.append("missing CLAUDE.md (one line: @AGENTS.md)")
    elif not claude.is_symlink():
        first = next((l.strip() for l in claude.read_text(encoding="utf-8").splitlines() if l.strip()), "")
        if first != "@AGENTS.md":
            errors.append("CLAUDE.md must start with `@AGENTS.md`; Claude Code reads only CLAUDE.md when both exist")

    for relative in PLAN_DIRS:
        if (root / relative).is_dir():
            errors.append(f"committed plans in {relative}/: plans belong in the tracker")
    if (root / "docs" / "research").is_dir():
        warnings.append("docs/research/ exists: research belongs in the tracker or outside the repo")

    files = markdown_files(root)
    anchor_cache: dict[Path, set[str]] = {}
    for path in files:
        rel = path.relative_to(root)
        text = path.read_text(encoding="utf-8")
        for number, line in prose_lines(text):
            if PLACEHOLDER.search(line):
                errors.append(f"{rel}:{number}: template placeholder left in")
            for raw in LINK.findall(line):
                if raw.startswith(("http://", "https://", "mailto:", "tel:", "data:")):
                    continue
                target, _, anchor = raw.partition("#")
                resolved = (path.parent / unquote(target)).resolve() if target else path.resolve()
                if not resolved.exists():
                    errors.append(f"{rel}:{number}: broken link `{raw}`")
                    continue
                if anchor and resolved.is_file() and resolved.suffix.lower() == ".md":
                    if resolved not in anchor_cache:
                        anchor_cache[resolved] = anchors(resolved)
                    if anchor.lower() not in anchor_cache[resolved]:
                        errors.append(f"{rel}:{number}: missing anchor `{raw}`")

    for name, budget in BUDGETS.items():
        path = root / name
        if path.is_file() and (count := words(path)) > budget:
            warnings.append(f"{name}: {count} words, budget {budget}")
    for path in files:
        rel = path.relative_to(root)
        if path.name == "AGENTS.md" and rel != Path("AGENTS.md") and (count := words(path)) > NESTED_AGENTS_BUDGET:
            warnings.append(f"{rel}: {count} words, budget {NESTED_AGENTS_BUDGET} for a nested guide")

    docs = root / "docs"
    doc_files = [p for p in files if docs in p.parents and p.name != "README.md"]
    router = docs / "README.md"
    if len(doc_files) >= 2 and not router.is_file():
        warnings.append("docs/ has several files but no docs/README.md router")
    if router.is_file():
        router_text = router.read_text(encoding="utf-8")
        for path in doc_files:
            if path.parent == docs and path.name not in router_text:
                warnings.append(f"docs/README.md does not list {path.relative_to(root)}")

    decisions = docs / "decisions"
    if decisions.is_dir():
        numbers: dict[int, str] = {}
        for path in sorted(decisions.glob("*.md")):
            if path.name == "README.md":
                continue
            match = DECISION_NAME.match(path.name)
            if not match:
                warnings.append(f"decision record name should be NNNN-title.md: {path.name}")
                continue
            number = int(match.group(1))
            if number in numbers:
                errors.append(f"decision number {number} used twice: {numbers[number]}, {path.name}")
            numbers[number] = path.name
            if (count := words(path)) > DECISION_BUDGET:
                warnings.append(f"docs/decisions/{path.name}: {count} words, budget {DECISION_BUDGET}")

    for message in errors:
        print(f"ERROR: {message}")
    for message in warnings:
        print(f"WARN: {message}")
    failed = bool(errors) or (args.strict and bool(warnings))
    print(f"{'FAILED' if failed else 'OK'}: {len(files)} markdown files, {len(errors)} errors, {len(warnings)} warnings")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
