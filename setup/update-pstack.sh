#!/usr/bin/env bash
# Replaces .claude/skills/pstack with the newest version from Cursor. Look at the changes before you commit them.
set -euo pipefail
cd "$(dirname "$0")/.."
new=$(mktemp -d)
git clone --quiet --depth 1 --filter=blob:none --sparse https://github.com/cursor/plugins.git "$new"
git -C "$new" sparse-checkout set harness/pstack
test -f "$new/harness/pstack/claude-code/.claude-plugin/plugin.json" || { echo 'pstack is not where it was. Nothing was changed.'; exit 1; }
rm -rf .claude/skills/pstack
cp -R "$new/harness/pstack/claude-code" .claude/skills/pstack
rm -rf .claude/skills/pstack/skills/statechart/scripts/test # Over 400 files that only test pstack itself.
echo "pstack is now at cursor/plugins $(git -C "$new" rev-parse --short HEAD). Write that in shared/decisions.md."
