#!/usr/bin/env sh
# Rebuilds the files in dist/ after you change the skill:
#   dist/ubee-design-skill.zip   upload in claude.ai (Settings > Capabilities > Skills)
#   dist/ubee-design-prompt.md   one file to paste into or attach to any chat assistant
set -e
cd "$(dirname "$0")"
mkdir -p dist
rm -f dist/ubee-design-skill.zip
(cd skills && zip -qr -X ../dist/ubee-design-skill.zip ubee-design -x '*/__pycache__/*' '*.pyc' '*/.DS_Store')
{
  echo "# Ubee design system (single-file version)"
  echo
  echo "Paste this whole file into your AI assistant, or attach it, and say: \"Use these Ubee design rules for everything I ask you to make in this chat.\""
  echo "For PowerPoint, also attach skills/ubee-design/assets/templates/ubee-template.pptx and ask the assistant to build on it."
  echo "For HTML, also attach skills/ubee-design/tokens/ubee.css and skills/ubee-design/assets/logo/ubee-logo-tagline-transparent.png."
  echo
  echo "---"
  echo
  awk 'NR==1 && /^---$/ {fm=1; next} fm && /^---$/ {fm=0; next} !fm' skills/ubee-design/SKILL.md
  echo
  echo "---"
  echo
  cat skills/ubee-design/references/design-guide.md
} > dist/ubee-design-prompt.md
echo "built dist/ubee-design-skill.zip and dist/ubee-design-prompt.md"
