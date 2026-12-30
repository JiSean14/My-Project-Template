#!/usr/bin/env bash
# For a project that is not a phone app: deletes the phone parts, and every line that points to them.
# Run once, during `setup`. Git still has everything afterwards.
set -euo pipefail
cd "$(dirname "$0")/.."
rm -rf kits .claude/skills/gestures .claude/skills/animations .github/workflows/virtual-phone.yml
grep -rlE 'kits/mobile' AGENTS.md README.md shared setup stages .claude/agents _meta --include='*.md' | while read -r file; do
  sed -i.bak '/kits\/mobile/d' "$file" && rm "$file.bak"
done
rm setup/remove-mobile-kit.sh
echo 'The mobile kit is gone.'
