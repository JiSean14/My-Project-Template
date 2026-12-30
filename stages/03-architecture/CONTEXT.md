# 03-architecture

Decide how the approved design will work underneath, and split the work. Owner: `solution-architect`.

## Inputs

| Source | File/Location | Section/Scope | Why |
|---|---|---|---|
| Previous stage | [02-design/output](../02-design/output/) | `[slug]-design.md` | What must work |
| Product | [product.md](../../shared/product.md) | Accounts, server, sync, business model | Limits |
| Tech | [tech-stack.md](../../shared/tech-stack.md) | Full file | What is already chosen |

## Process

1. List the data kept, where it lives, how long, and each permission with its reason.
2. Start from "no server". Add a service only when an acceptance check needs one.
3. For each service needed, compare two options with their costs and how hard they are to leave.
4. Define the agreement between app and server: each request, its reply and its errors. Skip if there is no server.
5. Split the work into small ordered pieces that each leave the app working. Name the role for each.
6. Have `security-reviewer` review the draft, and resolve its findings.

## Checkpoints

| After Step | Agent Presents | Human Decides |
|---|---|---|
| 3 | Service options and costs | Which to use. Record it in `tech-stack.md` |

## Audit

| Check | Pass Condition |
|---|---|
| Covered | Every acceptance check is served by a named piece of work |
| Lean | Every service and dependency names the check that needs it |

## Outputs

| Artifact | Location | Format |
|---|---|---|
| Architecture | `output/[slug]-architecture.md` | Data, services, agreement, build order with roles |
| Security review | `output/[slug]-security.md` | Findings by severity |
