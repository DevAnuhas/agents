# Templates

Placeholders are `{{like this}}`; `check_docs.py` fails while any remain. Delete a section rather than leave it empty or generic.

## AGENTS.md

```markdown
# {{Name}}

{{One or two sentences: what it is, who it's for, the stack.}}

## How to work

- Check open PRs, branches and {{tracker}} once; continue existing work instead of starting a parallel version.
- One worktree and one draft PR per outcome. Workflow details: {{docs/WORKFLOW.md, or delete this line}}.
- Update the doc that owns a rule in the same PR that changes it.

## Boundaries

- No secrets or real user data in the repo; tests use synthetic fixtures.
- {{Production deploys, migrations on shared data, paid resources, publishing: who authorizes them.}}
- {{What the platform does not enforce, e.g. "GitHub Free: branch rules are conventions, not protections."}}

## Invariants

The rules worth blocking a change over.

- {{Rule, stated so a reviewer can cite it. Add these as they become real; delete the section until then.}}

## Commands

| Task | Command | Budget |
| --- | --- | --- |
| Install | `{{cmd}}` | |
| Format | `{{cmd}}` | {{< 2 s}} |
| Lint | `{{cmd}}` | |
| Typecheck | `{{cmd}}` | |
| Unit tests | `{{cmd}}` | |
| All fast checks | `{{cmd}}` | |
| Changed files only | `{{cmd}}` | |

## Verification

- Run the checks for what you changed; CI runs the full suite.
- {{How to see the running app or service, and what "verified" means for user-facing work.}}
- Report each check as passed, failed, blocked or not run on the head commit.

## Where things live

- **Repo:** code, this guide, {{ARCHITECTURE.md}}, decisions in `docs/decisions/`, runbooks in `docs/operations/`.
- **PR:** evidence: what changed, checks on its head, risk, rollback.
- **{{Tracker}}:** plans, sequencing, research and next steps. Never committed.

## Task map

| Task | Read |
| --- | --- |
| {{Common task}} | {{doc or path}} |
| Anything else | [Docs map](docs/README.md) |
```

## CLAUDE.md

```markdown
@AGENTS.md
```

Nothing else unless a rule truly applies only to Claude Code. Explain nothing here: the import line is the point.

## README.md

```markdown
# {{Name}}

{{What it is and who it's for, in two sentences.}}

## Setup

{{Prerequisites and the install command.}}

## Commands

{{The three or four commands a person runs daily. Link to AGENTS.md for the full table.}}
```

## CONTEXT.md

```markdown
# Context

**Status:** {{prototype / private beta / live}} · **Updated:** {{YYYY-MM-DD}}

## Who it's for

{{One paragraph.}}

## Current focus

- {{The outcome being worked on now, with a link to its tracker item or PR.}}

## Open decisions

- {{Decision the owner still has to make, with the options.}}
```

## docs/README.md

```markdown
# Docs

| Doc | Read it when |
| --- | --- |
| [{{Title}}]({{path}}) | {{task}} |
```

## Decision record (`docs/decisions/NNNN-title.md`)

```markdown
# NNNN. {{Decision}}

**Status:** {{proposed / accepted / superseded by NNNN}} · **Date:** {{YYYY-MM-DD}}

## Context

{{The forces and constraints, briefly.}}

## Decision

{{What we do.}}

## Alternatives

{{What else was considered and why not. Keep only what prevents re-litigating.}}

## Consequences

{{What gets easier, what gets harder, what this rules out.}}

## Revisit if

{{The condition that would invalidate this decision.}}
```

Number from `0001`. Never renumber or reuse a number. To reverse part of a decision, write a new record that names what it supersedes and mark the old one.

## docs/WORKFLOW.md

Only when the workflow outgrows `AGENTS.md`. Sections: Tracking (what needs an issue: user reports, material risk, handoffs, acceptance after merge; everything else is PR only), Branch and PR (naming, draft, `Refs` vs `Closes`, stacked PRs), Checks (what runs on draft, ready and merge), Merge (method, who merges, what is not enforced by the platform), Releases (link to `docs/operations/`).

## .github/pull_request_template.md

```markdown
## Summary
-

## Evidence
- **Change:** what was wrong and what happens now.
- **Checks:** what ran on this head commit, each passed / failed / blocked / not run.
- **Risk:** data, auth, migrations, dependencies or CI touched; how to roll back. "None" if none.
```

## .gitignore additions

```gitignore
CLAUDE.local.md
.claude/settings.local.json
.env
.env.*
!.env.example
```

## .claude/settings.json

```json
{
  "attribution": false
}
```

Needs Claude Code 2.1.281 or later. For older versions use `{"attribution": {"commit": "", "pr": ""}}`.
