# Decisions

What was decided and why. Change one by editing it here, with the date and the reason.

## The way of working: all of pstack, December 2026
The first version of this template had six stages with an approval after each, ten roles, and nine skills picked from pstack. It was replaced to try pstack as a whole: its router chooses the way of working for each task, and its principles, reviews and checks come with it. The [version before](https://github.com/JiSean14/My-Project-Template/tree/f9b658f) can still be read.

What that costs: fewer fixed moments where the owner approves, no document for each stage, and more agents, which use more of the allowance. The owner rules in [AGENTS.md](../AGENTS.md) keep the approvals that matter most.

## Loaded as a plugin, not copied
From Cursor's own repository, github.com/cursor/plugins (MIT), which has a version made for Claude Code. Copying would add hundreds of files that go out of date. The other side: each new cloud chat gets the newest version, so it can change without anyone here deciding so. Seen in version 0.15.51: it has skills and agents only, and nothing that runs by itself.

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
