# Align an existing repo

Goal: the repo meets the standard with the least churn. Established file names stay if the file does the right job; content moves only when it's in the wrong home.

## 1. Inventory

- Fetch first and work from the current default branch in a fresh worktree. Note open PRs that touch the same docs; they will conflict.
- List every agent and doc surface: `AGENTS.md`, `CLAUDE.md` (and whether it imports `AGENTS.md`), nested `AGENTS.md`/`CLAUDE.md`, `.cursor/`, `.github/copilot-instructions.md`, `CONTEXT.md`, `README.md`, `ARCHITECTURE.md`, everything under `docs/`, the PR template, CI workflows, hooks, `.claude/settings.json`.
- Measure words per file and per heading. The biggest sections usually hold the problem (evidence logs, finished plans, runbooks inside the agent guide).
- Search for inbound links to anything you might move: `git grep -n '<file>.md'` across docs, code comments and workflows.

Done when every surface is listed with its size and role.

## 2. Map

Give every file or large section exactly one outcome:

| Outcome | When |
| --- | --- |
| Keep | Right content, right home |
| Trim | Right home, but holds lines from the standard's leave-out list |
| Move | Still true, wrong home (runbook in `AGENTS.md`, decision buried in a plan) |
| Delete | Obsolete per the standard, superseded, or committed plans and evidence. Git history keeps it; say where |
| Add | A missing always-file, or `CLAUDE.md` lacking the `@AGENTS.md` import |

Rules:

- Product invariants and decision records are the owner's. Copy them byte-for-byte; flag ones that look stale instead of editing them.
- Live plans move to the repo's tracker before they leave the repo. If the repo has no tracker, ask the owner where they go.
- Files read by code or tests (a script parsing `AGENTS.md`, a test reading a plan) keep their path and format, or move together with their readers in the same PR.
- Don't renumber decision records or rename established paths for consistency alone.

Show the owner the mapping and the before/after word counts. Done when the owner has approved deletions and any invariant flags.

## 3. Land

- One docs-only draft PR for the mapping. Tooling changes (hooks, CI, settings) go in their own PR so a CI problem can't block the docs.
- Repoint every inbound link; link removed history at its pinned commit where someone might need it.
- Run `check_docs.py`, `git diff --check`, and the repo's markdown formatter if it has one.
- In the PR body: the mapping table, word counts before and after, and which open PRs will conflict.

Done when the checker passes on the branch and the PR is a verified draft.
