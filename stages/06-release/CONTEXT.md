# 06-release

Get an approved version to testers, then to everyone. Owner: `release-manager`.

## Inputs

| Source | File/Location | Section/Scope | Why |
|---|---|---|---|
| Previous stage | [05-verify/output](../05-verify/output/) | `[slug]-verify.md` | Only release what passed |
| Product | [product.md](../../shared/product.md) | Permanent IDs, accounts | Identity |
| Launch | [launch-checklist.md](../../shared/launch-checklist.md) | Full file | What must be true before the public gets it |
| Stores, mobile only | [store-rules.md](../../kits/mobile/store-rules.md) | Full file | Requirements |

## Process

1. If a permanent ID, an account or a web address is missing, stop and ask.
2. Confirm every rule and price marked "check" on its live page.
3. Draft what the public will read: name, description, pictures, privacy answers.
4. After approval, release to a few testers first.
5. Collect their feedback. Problems go back to 04-build.
6. After approval, release to everyone, then record the version and how to go back to the one before.

## Checkpoints

| After Step | Agent Presents | Human Decides |
|---|---|---|
| 3 | Public text and privacy answers | Whether they are true and good |
| 3 | The exact commands and any cost | Whether to run them |
| 5 | Tester feedback | Whether to release to everyone |

## Outputs

| Artifact | Location | Format |
|---|---|---|
| Release note | `output/[slug]-release.md` | Versions, public text, status, next steps |
