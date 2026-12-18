#!/usr/bin/env bash
# Wire this repo into Claude Code and Codex. Safe to re-run.
#   ./install.sh            restore third-party skills, link everything, set global instructions
#   ./install.sh --plugins  also installs the Claude Code plugins in claude/plugins.txt
set -euo pipefail

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
CLAUDE_DIR="${CLAUDE_CONFIG_DIR:-$HOME/.claude}"
CODEX_DIR="${CODEX_HOME:-$HOME/.codex}"
BACKUP="$HOME/.agents-backups/$(date +%Y%m%d-%H%M%S)"
WITH_PLUGINS=0
[ "${1:-}" = "--plugins" ] && WITH_PLUGINS=1

backup() { mkdir -p "$BACKUP"; mv "$1" "$BACKUP/$(basename "$1")"; echo "  backed up $1 -> $BACKUP/"; }

if [ "$HERE" = "$HOME/.agents" ]; then IMPORT="@~/.agents/AGENTS.md"; else IMPORT="@$HERE/AGENTS.md"; fi

echo "Third-party skills (from .skill-lock.json)"
if [ -f "$HERE/.skill-lock.json" ]; then
  missing="$(python3 - "$HERE" <<'PY'
import json, os, sys
here = sys.argv[1]
skills = json.load(open(os.path.join(here, ".skill-lock.json"))).get("skills", {})
by_source = {}
for name, entry in skills.items():
    if not os.path.isdir(os.path.join(here, "skills", name)):
        by_source.setdefault(entry["source"], []).append(name)
for source, names in sorted(by_source.items()):
    print(source + " " + " ".join(sorted(names)))
PY
)"
  if [ -z "$missing" ]; then echo "  all present"
  elif ! command -v npx >/dev/null 2>&1; then echo "  npx not found: install Node.js, then re-run to restore:"; printf '    %s\n' "$missing"
  else
    while IFS= read -r line; do
      repo="${line%% *}"; names="${line#* }"
      echo "  $repo: $names"
      # shellcheck disable=SC2086
      npx --yes skills add "$repo" -g -y --full-depth --skill $names >/dev/null
    done <<< "$missing"
  fi
fi

echo "Global instructions"
mkdir -p "$CODEX_DIR" "$CLAUDE_DIR/skills"
if [ "$(readlink "$CODEX_DIR/AGENTS.md" 2>/dev/null)" != "$HERE/AGENTS.md" ]; then
  [ -e "$CODEX_DIR/AGENTS.md" ] || [ -L "$CODEX_DIR/AGENTS.md" ] && backup "$CODEX_DIR/AGENTS.md"
  ln -s "$HERE/AGENTS.md" "$CODEX_DIR/AGENTS.md"
fi
echo "  Codex:  $CODEX_DIR/AGENTS.md -> $HERE/AGENTS.md"
if [ "$(head -n 1 "$CLAUDE_DIR/CLAUDE.md" 2>/dev/null)" != "$IMPORT" ]; then
  [ -e "$CLAUDE_DIR/CLAUDE.md" ] || [ -L "$CLAUDE_DIR/CLAUDE.md" ] && backup "$CLAUDE_DIR/CLAUDE.md"
  printf '%s\n' "$IMPORT" > "$CLAUDE_DIR/CLAUDE.md"
fi
echo "  Claude: $CLAUDE_DIR/CLAUDE.md imports $HERE/AGENTS.md"

echo "Skills (Codex reads $HERE/skills directly; Claude Code gets links)"
linked=0
for dir in "$HERE"/skills/*/; do
  name="$(basename "$dir")"; src="${dir%/}"; dst="$CLAUDE_DIR/skills/$name"
  if [ -L "$dst" ] && [ "$(readlink "$dst")" = "$src" ]; then continue; fi
  if [ -L "$dst" ]; then rm "$dst"
  elif [ -e "$dst" ]; then
    if diff -rq -x .DS_Store "$src" "$dst" >/dev/null 2>&1; then rm -rf "$dst"; else backup "$dst"; fi
  fi
  ln -s "$src" "$dst"; linked=$((linked + 1))
done
echo "  $linked new or repointed links"
for link in "$CLAUDE_DIR"/skills/*; do
  [ -L "$link" ] || continue
  case "$(readlink "$link")" in
    "$HERE"/skills/*|*/.agents/skills/*)
      [ -e "$link" ] || { rm "$link"; echo "  removed dangling link $(basename "$link")"; } ;;
  esac
done

echo "Claude Code settings"
python3 - "$CLAUDE_DIR/settings.json" "$BACKUP" <<'PY'
import json, os, shutil, sys
path, backup = sys.argv[1], sys.argv[2]
data = {}
if os.path.exists(path):
    with open(path) as f:
        data = json.load(f)
if data.get("attribution") is not False:
    if os.path.exists(path):
        os.makedirs(backup, exist_ok=True)
        shutil.copy2(path, os.path.join(backup, "settings.json"))
    data["attribution"] = False
    with open(path, "w") as f:
        json.dump(data, f, indent=2)
        f.write("\n")
print("  attribution: false")
PY

if [ "$WITH_PLUGINS" = 1 ]; then
  echo "Claude Code plugins"
  installed="$(claude plugin list 2>/dev/null || true)"
  while IFS= read -r plugin; do
    [ -z "$plugin" ] && continue
    if printf '%s' "$installed" | grep -q "$plugin"; then echo "  $plugin already installed"
    else claude plugin install "$plugin" --scope user && echo "  installed $plugin"; fi
  done < "$HERE/claude/plugins.txt"
fi

echo "Done. Open a new Claude Code session and run /context to see AGENTS.md under memory files."
