# The project standard

Works for any stack, team size and tracker. Repos that already use different file names keep them when the file does the same job; the roles below matter, the names are defaults.

## The one test for every line

Write a line only if an agent couldn't work it out by reading the code, or would have to rediscover it every session. Current models read a repo well. They can't see decisions made in conversation, commands with non-obvious flags, production boundaries, or why an odd-looking choice is deliberate.

Rules that must never bend belong in a check (hook, CI job, setting, deny rule), not in prose. Prose is for judgment.

## Files

Always:

| File | Job | Budget |
| --- | --- | --- |
| `AGENTS.md` | The canonical agent guide: what this is, how to work, boundaries, invariants, commands, verification, where things live | 700 words |
| `CLAUDE.md` | `@AGENTS.md` on the first line. Claude Code reads only `CLAUDE.md` when both exist, so a plain link would hide the rules. Claude-only notes go below the import | 1 line + notes |
| `README.md` | For humans: what it is, setup, the main commands | 400 words |
| `.github/pull_request_template.md` | Summary and evidence | 10 lines |

When there is something to say:

| File | Job | Budget |
| --- | --- | --- |
| `CONTEXT.md` | Current state: who it's for, status, current focus, open owner decisions. Rewrite it, don't append | 300 words |
| `ARCHITECTURE.md` | Boundaries, data flow and the invariants they protect. Current system only; anything planned is labelled as planned | 1,000 words |
| `docs/README.md` | Router: one line per doc. Create it once `docs/` holds two or more files | 1 line per doc |
| `docs/decisions/NNNN-title.md` | Decision records for hard-to-reverse, surprising choices with real alternatives. Each says what would invalidate it | 1,000 words each |
| `docs/operations/*.md` | Runbooks: deploy, release, recovery, CI internals | per topic |
| `docs/WORKFLOW.md` | Branch, PR, tracking and merge rules, once they outgrow a few lines in `AGENTS.md` | 800 words |
| `<area>/AGENTS.md` | Rules that only apply inside one package or app. Loaded only when an agent works there | 300 words |

Create folders only when they hold real content. No `.gitkeep`, no placeholder docs, no packages for surfaces nobody is building.

## Where things live

| Information | Home |
| --- | --- |
| How the code behaves | The code and its tests |
| How to work here, invariants, commands | `AGENTS.md` |
| Current status and open decisions | `CONTEXT.md` |
| Why a hard-to-reverse choice was made | `docs/decisions/` |
| How to operate, deploy or recover | `docs/operations/` |
| A local reason the code can't show | A short comment next to the code |
| Evidence: what changed, checks run on which commit, risk, rollback | The PR body |
| Plans, sequencing, research, owners, next steps | The tracker named in `AGENTS.md`. With no tracker, a GitHub issue. Never committed |
| Agent scratch files | Outside the worktree |

## Leave out

These were useful for older models or never helped. Delete them on sight:

- File-by-file maps and architecture tours the code already shows.
- Generic advice the model follows anyway: write clean code, handle errors, think step by step, be thorough, keep going.
- Emphasis to force compliance (IMPORTANT, MUST, capitals). If a rule keeps getting missed, the file is too long or the rule needs a check.
- Process ceremony: mandatory review rounds, tiers, fix-round caps, required stage sequences, prescribed models. Review depth is the engineer's call; risky areas are named so they get attention.
- Agent or model names in canonical docs (`CODEX_HANDOFF.md`, "Claude owns the UI"). Harnesses change; roles don't.
- Approval narration ("the owner approved X on Tuesday"). State the direction as direction.
- Evidence in docs (test counts, run IDs, SHAs, "measured at"). It belongs in the PR and makes docs grow without bound.
- Committed plans, roadmaps, research dumps and scratch notes.
- Gates the platform doesn't enforce, described as if it did. On GitHub Free private repos, say plainly that branch rules are conventions.

## Writing style for agent docs

- Specific and checkable: "Put API handlers in `src/api/handlers`, one per file", not "follow best practices".
- Name the replacement when you ban something: "use named exports", not "don't use default exports".
- Link to the owner of a fact instead of repeating it. One fact, one home.
- `@path` imports load the file into every session. Use them for `AGENTS.md` and nothing else; plain links load on demand.
- Present tense for what exists, an explicit status for what's planned.

## Repository conventions

- One long-lived branch, `main`. Add a second only when `main` can't stay releasable, and write down why.
- Branches: `<type>/<topic>`, plus the tracker key when tracked (`fix/ABC-123-import`).
- PR title `type(scope): summary` becomes the squash commit. History stays linear, authored by the person who owns the PR, with no bot or AI authors.
- Draft PR first, from an isolated worktree. Link partial work with `Refs`; use `Closes` only when merging satisfies everything.
- Checks: fast ones (format, lint, types, unit) on every PR; heavy suites once per landing, not on every push.
