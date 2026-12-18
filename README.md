# agents

My global setup for coding agents (Claude Code and Codex): the instructions every session reads, the skills I wrote, and a script that wires it all up on a new machine.

## What's here

| Path | What it is |
| --- | --- |
| `AGENTS.md` | Global instructions. Codex reads it through `~/.codex/AGENTS.md` (a link); Claude Code through `~/.claude/CLAUDE.md` (an `@` import) |
| `skills/` | Skills I wrote. Third-party skills install into the same folder but aren't committed |
| `.skill-lock.json` | Where each third-party skill comes from, kept by the [`skills` CLI](https://github.com/vercel-labs/skills). `install.sh` restores them from it |
| `claude/plugins.txt` | Claude Code plugins to install on a new machine |
| `install.sh` | Restores third-party skills, links everything into Claude Code and Codex, turns off AI attribution. Safe to re-run; anything it replaces goes to `~/.agents-backups/` |

### My skills

- [`start-project`](skills/start-project/SKILL.md): start a repo, align an existing one, and keep its agent docs (`AGENTS.md`, `CLAUDE.md`, `docs/`, decision records) small and true. Includes a checker script.
- [`review-deep`](skills/review-deep/SKILL.md): a four-axis code review, one section at a time.
- [`ux-psychology-audit`](skills/ux-psychology-audit/SKILL.md): find cognitive friction in onboarding, forms, funnels and pricing.
- [`landing-page-copywriting`](skills/landing-page-copywriting/SKILL.md): landing page copy for a defined audience and goal.
- [`product-name`](skills/product-name/SKILL.md): product name ideas with rationale.

## Use it

On a new machine (needs Git, Node.js for `npx`, and Python 3):

```sh
git clone https://github.com/DevAnuhas/agents.git ~/.agents
~/.agents/install.sh --plugins
```

Then open Claude Code and run `/context`: `AGENTS.md` should be listed under memory files.

Borrowing it? Fork it, rewrite `AGENTS.md` for yourself (it's written about me), and trim `.skill-lock.json` and `claude/plugins.txt` to what you want.

## Day to day

- **Edit a skill or the global rules:** edit in `~/.agents`, commit, push. Links mean every agent sees the change at once.
- **Add a third-party skill:** `npx skills add <owner/repo> -g`, run `./install.sh`, commit the updated `.skill-lock.json`.
- **Update third-party skills:** `npx skills update -g`, commit the lock file.
- **Write a skill of your own:** create `skills/<name>/SKILL.md`, add `!skills/<name>/` to `.gitignore`, run `./install.sh`, commit.
- **Remove a skill:** `npx skills remove <name> -g` (or delete your own folder and its `.gitignore` line), run `./install.sh` to clear the dead link, commit.

Skills are ignored by default, so a third-party skill can't be committed by accident. Only folders listed in `.gitignore` with `!` are published.

## License

MIT for everything in this repo. Third-party skills are installed from their own repositories under their own licenses.
