#!/usr/bin/env sh
# Copies the ubee-design skill into your personal skill folders.
#   claude -> ~/.claude/skills   (Claude Code)
#   codex  -> ~/.agents/skills   (Codex, and Gemini CLI also reads it)
#   gemini -> ~/.gemini/skills   (Gemini CLI only; skip it if you installed "codex")
# Run from the repository root:  sh install.sh            (claude + codex)
#                                 sh install.sh gemini     (one tool)
set -e
SRC="$(cd "$(dirname "$0")" && pwd)/skills/ubee-design"
TOOLS="${*:-claude codex}"
for t in $TOOLS; do
  case "$t" in
    claude) DEST="$HOME/.claude/skills" ;;
    codex)  DEST="$HOME/.agents/skills" ;;
    gemini) DEST="$HOME/.gemini/skills" ;;
    *) echo "unknown tool: $t (use claude, codex or gemini)"; exit 1 ;;
  esac
  mkdir -p "$DEST"
  rm -rf "$DEST/ubee-design"
  cp -R "$SRC" "$DEST/ubee-design"
  echo "installed ubee-design for $t in $DEST/ubee-design"
done
echo "Restart your AI tool so it picks up the skill."
