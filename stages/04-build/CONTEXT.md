# 04-build

Write the code for an approved architecture, one small working piece at a time. Owner: `frontend-engineer`, with `backend-engineer` and `data-engineer` for the pieces that name them.

## Inputs

| Source | File/Location | Section/Scope | Why |
|---|---|---|---|
| Previous stage | [03-architecture/output](../03-architecture/output/) | `[slug]-architecture.md` | How it works and the build order |
| Design | [02-design/output](../02-design/output/) | `[slug]-design.md` | What each screen must do |
| App rules, if any | `AGENTS.md` in the code folder | Full file | Commands and rules of the tools used |
| Working guide | [working-guide.md](../../shared/working-guide.md) | Full file | Principles, how work goes with the owner, and what was learned |
| Code rules | [code-rules.md](../../shared/code-rules.md) | Full file | House rules |
| Skill | [typescript-best-practices](../../.claude/skills/typescript-best-practices/SKILL.md) | Full file | Every TypeScript edit |
| Skill | [subtract before you add](../../.claude/skills/principle-subtract-before-you-add/SKILL.md) | Full file | Keep the code small |
| Skill, bugs only | [tdd](../../.claude/skills/tdd/SKILL.md), [fix root causes](../../.claude/skills/principle-fix-root-causes/SKILL.md) | Full files | Failing test first, real cause |
| Touch and movement, mobile only | [touch-checklist.md](../../kits/mobile/touch-checklist.md) | Full file | Before building anything a finger moves |
| Mobile kit, mobile only | [README.md](../../kits/mobile/README.md) | Full file | Tools, lessons and extra skills |

Do not load the brief, other slugs, or skills the task does not need.

## Process

1. Install what the code needs, if that was not done yet.
2. Take the next piece from the build order.
3. Look up any library or service in its current docs, for the installed version, before using it.
4. For something intricate, first look for existing skills about it. Read them, check their license, and ask the owner before adding one. Never run downloaded scripts.
5. Build the piece, with tests for logic that can break.
6. Run the check command in [tech-stack.md](../../shared/tech-stack.md), look at the piece running, then commit. Have `code-reviewer` review it, and fix or answer its findings.
7. Repeat until the build order is finished. If the design or architecture proves wrong, stop and send it back to its owner.

## Audit

| Check | Pass Condition |
|---|---|
| Clean | The check command passes |
| Seen | The piece was used while running, not only tested |
| Reviewed | `code-reviewer` ran `/code-review` on each piece as a separate agent, and its findings are fixed or answered in the build note |

## Outputs

| Artifact | Location | Format |
|---|---|---|
| Code | `app/` | Small commits |
| Build note | `output/[slug]-build.md` | What was built, changes from the plan, new dependencies, known gaps |
