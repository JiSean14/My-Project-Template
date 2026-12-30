# Decisions

What was decided and why. Change one by editing it here, with the date and the reason.

## The way of working: all of pstack, December 2026
The first version of this template had six stages with an approval after each, ten roles, and nine skills picked from pstack. It was replaced to try pstack as a whole: its router chooses the way of working for each task, and its principles, reviews and checks come with it. The [version before](https://github.com/JiSean14/My-Project-Template/tree/f9b658f) can still be read.

What that costs: fewer fixed moments where the owner approves, fewer documents, and more agents, which use more of the allowance. The owner rules in [AGENTS.md](../AGENTS.md) keep the approvals that matter most.

## Three documents on top of pstack
pstack has nothing that describes the product as a whole. The brief, the design and the architecture come from the first version's stages, without the stages. Build notes and test reports were left out: in an earlier project the build note grew longer than the design, and pstack's pull requests hold the same.

## pstack is copied into the repository
[pstack.txt](../.claude/pstack.txt) says which version, and what belongs to it. It is the one Cursor makes for Claude Code, MIT, with its license in `.claude/LICENSE`. Nothing is edited. Only `skills/statechart/scripts/test` is left out: over 400 files that test pstack itself.

Two smaller ways were tried in new cloud chats, and neither loaded: naming the plugin in `.claude/settings.json`, and keeping it as one plugin folder. As ordinary skills it needs no download and no permission. It changes only when someone runs [update-pstack.sh](../setup/update-pstack.sh).

## The gestures and animations skills
From github.com/software-mansion-labs/skills, `skills/react-native-best-practices/references`, commit `c957b4e`, unedited, MIT. They make the touch and animation libraries most React Native apps use. pstack has nothing for these.

Phone apps have their own lessons in [the touch checklist](../kits/mobile/touch-checklist.md).

## Looked at and left out
- `deanpeters/Product-Manager-Skills`: its license forbids commercial use.
- `gdroz3r/mobile-security-review`: no license.
- `dpearson2699/swift-ios-skills`: its license is not an open one.
- gstack: installs into the home folder, which a cloud chat forgets, and has a router of its own.

## This project

Nothing yet.
