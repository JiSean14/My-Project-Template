# Pipeline

One run is one slug: the first release (`mvp`), then one slug per feature. Files are named `[slug]-[artifact].md`.

| Task | Go to | Owner | Output |
|---|---|---|---|
| A new idea, or "should we build this?" | [01-shape](stages/01-shape/CONTEXT.md) | `product-manager` | `[slug]-brief.md` |
| Screens, flow and acceptance checks | [02-design](stages/02-design/CONTEXT.md) | `ux-designer` | `[slug]-design.md` |
| Data, services and the build order | [03-architecture](stages/03-architecture/CONTEXT.md) | `solution-architect` | `[slug]-architecture.md` |
| Write the code | [04-build](stages/04-build/CONTEXT.md) | `frontend-engineer` | code in `app/`, `[slug]-build.md` |
| Prove it works | [05-verify](stages/05-verify/CONTEXT.md) | `qa-engineer` | `[slug]-verify.md` |
| Release it | [06-release](stages/06-release/CONTEXT.md) | `release-manager` | `[slug]-release.md` |

**Shortcuts.** A bug fix starts at 04 and still goes through 05. A feature with no new data or service can skip 03, and 04 then works through the acceptance checks in order. A typo or copy change needs no stage at all.
