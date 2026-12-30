#!/usr/bin/env bash
# Gets the newest pstack from Cursor and puts it in .claude/. Look at the changes before you commit them.
# .claude/pstack.txt lists what belongs to pstack, so that skills of your own stay.
set -euo pipefail
cd "$(dirname "$0")/../.claude"
new=$(mktemp -d)
git clone --quiet --depth 1 --filter=blob:none --sparse https://github.com/cursor/plugins.git "$new"
git -C "$new" sparse-checkout set harness/pstack
tree="$new/harness/pstack/claude-code"
test -f "$tree/skills/poteto-mode/SKILL.md" || { echo 'pstack is not where it was. Nothing was changed.'; exit 1; }
rm -rf "$tree/skills/statechart/scripts/test" # Over 400 files that only test pstack itself.

parts=$(cd "$tree" && ls -d skills/* agents/* docs README.md LICENSE)
for part in $parts; do
  if [ -e "$part" ] && ! grep -qxF "$part" pstack.txt 2>/dev/null; then
    echo "$part is yours, and pstack has one as well. Rename yours first. Nothing was changed."; exit 1
  fi
done
if [ -f pstack.txt ]; then grep -E '^(skills/[^/]+|agents/[^/]+|docs|README\.md|LICENSE)$' pstack.txt | while read -r part; do rm -rf "./$part"; done; fi
mkdir -p skills agents
for part in $parts; do cp -R "$tree/$part" "$part"; done
version=$(sed -n 's/.*"version": "\(.*\)".*/\1/p' "$tree/plugin.json")
{ echo "pstack $version, github.com/cursor/plugins, harness/pstack/claude-code, commit $(git -C "$new" rev-parse --short HEAD)"; echo "$parts"; } >pstack.txt
head -1 pstack.txt
