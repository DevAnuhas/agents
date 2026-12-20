# agents

My global setup for coding agents (Claude Code and Codex): the instructions every session reads, the skills I wrote, and a script that wires it all up on a new machine.

## What's here

| Path | What it is |
| --- | --- |
| `AGENTS.md` | Global instructions. Codex reads it through `~/.codex/AGENTS.md` (a link); Claude Code through `~/.claude/CLAUDE.md` (an `@` import) |
| `skills/` | Every skill I use: mine, plus third-party ones copied unchanged (credited in [THIRD_PARTY.md](THIRD_PARTY.md)) |
| `.skill-lock.json` | Where each third-party skill comes from, kept by the [`skills` CLI](https://github.com/vercel-labs/skills), so they can be updated |
| `claude/plugins.txt` | Claude Code plugins to install on a new machine |
| `install.sh` | Links every skill into Claude Code and Codex, sets the global instructions, turns off AI attribution. Safe to re-run; anything it replaces goes to `~/.agents-backups/` |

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

Borrowing it? Fork it, rewrite `AGENTS.md` for yourself (it's written about me), and delete the skills and plugins you don't want from `skills/` and `claude/plugins.txt`.

## Day to day

- **Edit a skill or the global rules:** edit in `~/.agents`, commit, push. Links mean every agent sees the change at once.
- **Add a third-party skill:** `npx skills add <owner/repo> -g`, run `./install.sh`, add it to `THIRD_PARTY.md`, commit.
- **Update third-party skills:** `npx skills update -g`, commit.
- **Write a skill of your own:** create `skills/<name>/SKILL.md`, run `./install.sh`, commit.
- **Remove a skill:** `npx skills remove <name> -g` (or delete your own folder), run `./install.sh` to clear the dead link, commit.

Want a skill to stay on one machine only? List it in `.gitignore`.

## License

MIT for my files. Third-party skills keep their authors' licenses (MIT or Apache-2.0), listed in [THIRD_PARTY.md](THIRD_PARTY.md).
