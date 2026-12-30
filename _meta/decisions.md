# Decisions

Why this workspace is built this way. Change one by editing it here, with the date and the reason. A new project adds its own below.

## Process: ICM, following `_core/`
The folders decide what happens next and where a person approves it. Nothing else here is allowed to route work.

## Code discipline: nine skills from pstack, without its router
Copied one by one and named in the stage contracts. `poteto-mode`, pstack's router, is left out because it and ICM would both try to choose the workflow. So are skills that send work to several agents at once. pstack is strong on code and pull requests, but has no stage for shaping the product, no store release steps, and no fixed place where the owner approves a stage.

## gstack: not installed
It installs into the home folder, which is new in every cloud chat, and its plan and ship commands do the same jobs as stages 01, 03 and 06. One idea was borrowed: 01-shape challenges the request first.

## Team: ten roles, some in the main chat
Makers who need the owner work in the main chat. Code review, QA and security always run separately, so nobody clears their own work. It is a judgment, not something measured here. Independent reviews have since found mistakes the makers had missed.

## Touch and movement: two parts of Software Mansion's skill
They make the touch and animation libraries most React Native apps use. Only `gestures` and `animations` were copied.

What we learned ourselves is in the [touch checklist](../kits/mobile/touch-checklist.md).

## Mobile parts in a kit of their own
So that a project that is not a phone app can delete them in one go. The two skills stay in `.claude/skills/`, because Claude finds skills only there.

## Looked at and left out
- `deanpeters/Product-Manager-Skills`: its license forbids commercial use.
- `gdroz3r/mobile-security-review`: no license.
- `dpearson2699/swift-ios-skills`: its license is not an open one.
- `argent` (github.com/software-mansion/argent) for simulated iPhones: not tried yet. It reports use to its maker unless `argent telemetry disable` is run first, and some of its programs are closed.

## Copied files

| What | From | Commit |
|---|---|---|
| `_core/` | github.com/RinDig/Interpretable-Context-Methodology | `02ba5d8` |
| `.claude/skills/icm-architect` | github.com/RinDig/icm-architect | `8bc2f56` |
| `tdd`, `typescript-best-practices`, `create-verification-skill`, `maintain-verification-skill`, five `principle-*` | github.com/backnotprop/pstack, a mirror of cursor/plugins | `8b6f0a1` |
| `gestures`, `animations` | github.com/software-mansion-labs/skills, `skills/react-native-best-practices/references` | `c957b4e` |

All are copied unedited and MIT licensed, with the license kept beside the files. Software Mansion's repository names the license but has no file with its text, so `LICENSE.md` beside those two says that.

## This project

Nothing yet.
