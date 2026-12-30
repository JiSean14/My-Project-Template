# 01-shape

Turn an idea into a short brief that says what to build, for whom, and what to leave out. No code. Owner: `product-manager`.

## Inputs

| Source | File/Location | Section/Scope | Why |
|---|---|---|---|
| User | Conversation | This idea | The raw request |
| Product | [product.md](../../shared/product.md) | Full file | Audience and limits |

## Process

1. If `product.md` still has `{{` placeholders, stop and run `setup`.
2. Challenge the idea before agreeing with it: who has this problem, how do they cope today, what is the smallest version they would use weekly, what would prove the idea wrong?
3. Offer two or three scopes, smallest first, with your recommendation.
4. After the checkpoint, write the brief: problem, user, chosen scope, not doing, how we will know it worked, biggest risk.

## Checkpoints

| After Step | Agent Presents | Human Decides |
|---|---|---|
| 3 | The scopes | Which one to build, or none |

## Audit

| Check | Pass Condition |
|---|---|
| Small | The scope can be described in three sentences |
| Bounded | "Not doing" names at least two tempting things |

## Outputs

| Artifact | Location | Format |
|---|---|---|
| Brief | `output/[slug]-brief.md` | One page |
