# 05-verify

Try to prove the build does not meet the design. Report what happened, not what should happen. Owner: `qa-engineer`.

## Inputs

| Source | File/Location | Section/Scope | Why |
|---|---|---|---|
| Design | [02-design/output](../02-design/output/) | Acceptance checks in `[slug]-design.md` | What to test |
| Previous stage | [04-build/output](../04-build/output/) | Known gaps in `[slug]-build.md` | Where to push |
| Done | [definition-of-done.md](../../shared/definition-of-done.md) | Full file | The bar |
| Skill | [prove it works](../../.claude/skills/principle-prove-it-works/SKILL.md) | Full file | What counts as evidence |
| Skill, once screens exist | [create-verification-skill](../../.claude/skills/create-verification-skill/SKILL.md) | Full file | Makes a repeatable way to drive this app |

## Process

1. Run the check command in [tech-stack.md](../../shared/tech-stack.md).
2. Run the product on every device or browser it promises to support. Use the project's own verification skill, or make one.
3. Do each acceptance check and record pass, fail or not tested, with evidence.
4. Try the awkward cases: no network, permission refused, large text, dark mode, closed halfway, the very first tap after opening.
5. Have `security-reviewer` review the finished code.
6. Send failures back to 04-build. Do not fix them here.

## Checkpoints

| After Step | Agent Presents | Human Decides |
|---|---|---|
| 5 | Results, with the untested list first | Whether to fix more or release |

## Outputs

| Artifact | Location | Format |
|---|---|---|
| Verify note | `output/[slug]-verify.md` | One row per check: result and evidence |
| Security review | `output/[slug]-security.md` | Findings by severity |
