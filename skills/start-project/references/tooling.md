# Tooling

Stack-neutral. Expose every command through the stack's own task runner (`package.json` scripts, `Makefile`, `justfile`, `mise`, `cargo` aliases) so people, agents, hooks and CI all run the same thing.

## Command contract

| Command | Runs | Target |
| --- | --- | --- |
| `fmt` / `fmt:check` | Formatter, write / verify | about a second |
| `lint` | Linter | seconds |
| `typecheck` | Type checker, if the language has one | seconds |
| `test` | Unit tests, no network or shared services | under a minute |
| `check` | All of the above | under two minutes |
| `check:changed` | `check` limited to changed files where the tools allow | seconds |
| `test:e2e`, `test:integration` | Heavy suites, only once they exist | |

Put the real commands and their budgets in the `AGENTS.md` table. A command that doesn't exist yet is left out, not listed as a stub.

## Pre-push hook

Commit hooks in `.githooks/` and point Git at them from the install step (`"prepare": "git config core.hooksPath .githooks"`, or `make setup`). It's needed once per clone; worktrees share the setting.

```sh
#!/bin/sh
# .githooks/pre-push: fast checks only, so pushing stays quick.
set -e
{{check:changed command}}
```

The hook is a convenience, not protection: `--no-verify` skips it. CI is the real gate.

## CI (GitHub Actions)

One fast workflow on every PR. Heavy suites run once per landing: when the PR is marked ready, or in a merge queue if the plan has one. Never on every push to a draft.

```yaml
name: checks
on:
  pull_request:
    types: [opened, synchronize, reopened, ready_for_review, edited]
concurrency:
  group: checks-${{ github.event.pull_request.number }}
  cancel-in-progress: true
permissions:
  contents: read
jobs:
  fast:
    if: github.event.action != 'edited'
    runs-on: ubuntu-latest
    timeout-minutes: 15
    steps:
      - uses: actions/checkout@{{commit SHA of the current release}}
      # toolchain setup, pinned the same way
      - run: {{install command}}
      - run: {{check command}}
  pr-hygiene:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - uses: actions/checkout@{{commit SHA}}
        with:
          fetch-depth: 0
      - name: Title and attribution
        env:
          TITLE: ${{ github.event.pull_request.title }}
          BODY: ${{ github.event.pull_request.body }}
          BASE: ${{ github.event.pull_request.base.sha }}
          HEAD: ${{ github.event.pull_request.head.sha }}
        run: |
          printf '%s' "$TITLE" | grep -Eq '^(feat|fix|refactor|perf|test|docs|build|ci|chore|revert)(\([a-z0-9-]+\))?!?: .+' \
            || { echo "PR title must be 'type(scope): summary'"; exit 1; }
          pattern='Co-authored-by:.*(Claude|Codex|Copilot|Cursor|Gemini|noreply@anthropic\.com)|Generated with \[?(Claude|Codex|Copilot|Cursor|Gemini)'
          if { printf '%s\n' "$BODY"; git log --format='%B%n%an %ae' "$BASE..$HEAD"; } | grep -Eiq "$pattern"; then
            echo "Remove AI attribution from the PR body and commits"; exit 1
          fi
```

- Pin every third-party action to a full commit SHA, looked up at bootstrap. Tags can move.
- Pass PR text through `env`, never `${{ }}` inside `run`: PR titles are attacker-controlled on public repos.
- Never use `pull_request_target` to run PR code.
- Add path filters only once there is more than one heavy job worth skipping.

## Repository settings

Squash-only merges with the PR title as the commit subject, and branch cleanup:

```sh
gh api -X PATCH repos/{{owner}}/{{repo}} \
  -F allow_squash_merge=true -F allow_merge_commit=false -F allow_rebase_merge=false \
  -f squash_merge_commit_title=PR_TITLE -f squash_merge_commit_message=PR_BODY \
  -F delete_branch_on_merge=true
```

Then check what the plan actually enforces and write the answer into `AGENTS.md` boundaries:

- `gh api repos/{{owner}}/{{repo}}/branches/main/protection`: a 403 mentioning an upgrade means branch protection is unavailable (GitHub Free, private repo). Say so; don't describe the rules as protected.
- Where protection is available, require a PR, the `fast` and `pr-hygiene` checks, and linear history.
- Turn on secret scanning push protection where the plan includes it. Public repos get it free.

## Claude Code

`.claude/settings.json` in the repo carries `"attribution": false`, so every clone drops AI attribution regardless of personal settings. Add `permissions.allow` entries only for commands that are safe and run often (`fmt`, `lint`, `test`).
