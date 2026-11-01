#!/usr/bin/env bash
# Install the skills, agents and orchestration engine.
#
#   ./scripts/install.sh                     Link skills + agents into this repo's .claude/
#                                            (already done in git; re-run after regenerating)
#   ./scripts/install.sh --global            Link all skills + agents into ~/.claude/ so every
#                                            project can use them (the engine stays per project)
#   ./scripts/install.sh --project <path>    Copy the whole team (skills, agents, engine,
#                                            commands, hooks) into another project
set -euo pipefail

REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
MODE="${1:-}"

link_into() {  # $1 = target .claude dir, $2 = "relative" or "absolute"
  local dst="$1" how="$2" n_s=0 n_a=0
  mkdir -p "$dst/skills" "$dst/agents"
  for d in "$REPO"/skills/*/*/; do
    local slug; slug="$(basename "$d")"
    local src="$REPO/skills/$(basename "$(dirname "$d")")/$slug"
    [ "$how" = relative ] && src="../../skills/$(basename "$(dirname "$d")")/$slug"
    ln -sfn "$src" "$dst/skills/$slug"; n_s=$((n_s + 1))
  done
  for f in "$REPO"/agents/*-agent.md; do
    local src="$f"; [ "$how" = relative ] && src="../../agents/$(basename "$f")"
    ln -sfn "$src" "$dst/agents/$(basename "$f")"; n_a=$((n_a + 1))
  done
  echo "linked $n_s skills and $n_a agents into $dst"
}

case "$MODE" in
  "")
    link_into "$REPO/.claude" relative
    ;;
  --global)
    link_into "$HOME/.claude" absolute
    echo "Note: the orchestration engine (memory, workflows, approvals) works per project."
    echo "Use --project <path> to add it to a project."
    ;;
  --project)
    TARGET="$(cd "${2:?usage: install.sh --project <path>}" && pwd)"
    mkdir -p "$TARGET/.claude/skills" "$TARGET/.claude/agents" "$TARGET/.claude/commands"
    rm -rf "$TARGET/orchestration" && cp -R "$REPO/orchestration" "$TARGET/orchestration"
    for d in "$REPO"/skills/*/*/; do
      rm -rf "$TARGET/.claude/skills/$(basename "$d")"
      cp -R "$d" "$TARGET/.claude/skills/$(basename "$d")"
    done
    cp "$REPO"/agents/*-agent.md "$TARGET/.claude/agents/"
    cp "$REPO"/.claude/commands/*.md "$TARGET/.claude/commands/"
    [ -f "$TARGET/.mcp.json.example" ] || cp "$REPO/.mcp.json.example" "$TARGET/"
    python3 - "$REPO/.claude/settings.json" "$TARGET/.claude/settings.json" <<'PY'
import json, sys
from pathlib import Path
src = json.loads(Path(sys.argv[1]).read_text())
p = Path(sys.argv[2])
dst = json.loads(p.read_text()) if p.exists() else {}
allow = dst.setdefault("permissions", {}).setdefault("allow", [])
for a in src["permissions"]["allow"]:
    if a not in allow:
        allow.append(a)
hooks = dst.setdefault("hooks", {})
for event, groups in src["hooks"].items():
    have = hooks.setdefault(event, [])
    for g in groups:
        if g not in have:
            have.append(g)
p.write_text(json.dumps(dst, indent=2) + "\n")
print(f"merged hooks and permissions into {p}")
PY
    touch "$TARGET/.gitignore"
    for line in "workspace/" ".mcp.json"; do
      grep -qxF "$line" "$TARGET/.gitignore" || echo "$line" >> "$TARGET/.gitignore"
    done
    echo "Installed into $TARGET"
    echo "Next: cd $TARGET && claude, then run /orchestrate <your goal>"
    ;;
  *)
    sed -n '2,10p' "$0"; exit 1 ;;
esac
