# {{PROJECT_NAME}}

An ICM workspace that takes a product from idea to launch. Folders are the process: each stage reads files, does one job, writes a file, and stops for a check.

If the title above still has curly brackets, this is a fresh copy. Run `setup` before anything else.

## Folder map

| Folder | Holds |
|---|---|
| `stages/` | The pipeline, 01 to 06. One contract (`CONTEXT.md`) and one `output/` each |
| `shared/` | Rules every run follows: product, tech, code, done, team, launch, and the working guide |
| `setup/` | First questions, and how to set up a cloud environment |
| `kits/mobile/` | Only for phone apps: store rules, touch checklist, virtual phone, lessons |
| `app/` | The code. Made in stage 04 |
| `_core/` | ICM rules and templates, copied. Do not edit |
| `_meta/` | Decisions about this workspace, and where copied files came from |
| `.claude/agents/` | The team: one file per role, with its limits and skills |
| `.claude/skills/` | Agent skills. The stage contracts say which to read and when |

## Triggers

| Keyword | Action |
|---|---|
| `setup` | Run [setup/questionnaire.md](setup/questionnaire.md) |
| `status` | List each stage's `output/` files by slug, and say which stage each slug is waiting on |

## Routing

Before any work, read the [working guide](shared/working-guide.md). Then read [CONTEXT.md](CONTEXT.md) to pick a stage, then only that stage's contract and the files it lists. [shared/team.md](shared/team.md) says whether its owner works in this chat or as a separate agent.

## Rules

- A stage does not start until the owner has approved the previous stage's output for that slug.
- One home per fact. Link to it, do not copy it.
- Stage folders and files follow `_core/CONVENTIONS.md`. If the `icm-architect` skill suggests different names, keep the ones here.
- Permanent IDs, public releases and anything that spends money: ask the owner every time.
- One branch and one pull request into `main` per feature. Start the branch from the newest `main`. Merge only when its checks have passed and the owner has approved the feature, then delete the branch.
- Never commit keys, passwords, `.env` files or anyone's private pictures and recordings.
