---
name: start-project
description: Use when starting a new project or repository, aligning an existing repo to the standard layout, or when a change touches a repo's agent instructions or docs (AGENTS.md, CLAUDE.md, CONTEXT.md, README, docs/, decision records, PR template).
---

# Start project

One standard for every repository, whatever its stack, size or tracker: [references/standard.md](references/standard.md). Read it before any branch below. Three branches: **New** (day zero), **Align** (bring an existing repo to the standard) and **Maintain** (keep docs true during ordinary work).

## New

1. **Ask once.** One round of questions, your recommendation first on each:
   - name and one-line pitch;
   - GitHub owner and local folder;
   - visibility (private or public);
   - stack and package manager, recommended for this project rather than copied from the last one;
   - tracker: none (PRs only), GitHub Issues, or another named tool;
   - anything that must never break (empty is fine).

   Done when every answer is given or explicitly deferred. Deferred answers become open decisions in `CONTEXT.md`.
2. **Preflight.** Confirm the CLI is signed in as the chosen owner, the folder is empty or absent, and what the owner's GitHub plan enforces (branch protection, rulesets, secret scanning). Done when each is a checked fact, not an assumption.
3. **Scaffold** from [references/templates.md](references/templates.md): the always-files plus any conditional file that already has real content. Done when no placeholder text remains and every relative link resolves.
4. **Wire tooling** per [references/tooling.md](references/tooling.md): command contracts, pre-push hook, CI, repository settings. Done when each command in the `AGENTS.md` table runs green once on the empty project.
5. **Verify** with `python3 <this skill>/scripts/check_docs.py --root .`, plus a fresh Claude Code session's `/context` showing `AGENTS.md` under memory files (or report it as not run).
6. **Commit** `chore: bootstrap <name>` on `main`. Create and push the remote only if the owner asked. From here on, every change goes through a worktree and a PR.
7. **Report** each check as passed, failed or not run, the open decisions left for the owner, and anything the plan can't enforce.

## Align

Follow [references/align.md](references/align.md). Inventory first, show the owner the keep / move / trim / delete mapping, then land it as one docs-only draft PR (tooling changes in a second PR). Done when `check_docs.py` passes on the branch and every removed line is either moved, obsolete per the standard, or approved for deletion.

## Maintain

Use during ordinary work whenever a change makes guidance, a decision or a command inaccurate.

- Update the doc that owns the fact, in the same PR as the change. Use the routing table in the standard; edit before you add.
- Rewrite or delete stale text. Never append a second account of the new behaviour next to the old one.
- When an agent repeats a mistake, prefer a fix that removes the cause (a check, a hook, a clearer API). Add one line to `AGENTS.md` only when no check can catch it.
- Keep within the budgets. If a file grows past its budget, split by topic or move detail down the ladder; don't just raise the number.
- Run `check_docs.py` before pushing doc changes.
