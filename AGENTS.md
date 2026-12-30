# {{PROJECT_NAME}}

If the title above still has curly brackets, this is a fresh copy. When the owner types `setup`, run [setup/questionnaire.md](setup/questionnaire.md) before anything else.

## How work is done: pstack

This project works the pstack way. All of it is in `.claude/`: 60 skills, principles among them, and two agents. [pstack.txt](.claude/pstack.txt) lists what belongs to it. Do not edit those files.

- **Building, fixing, designing, testing or releasing anything:** follow `poteto-mode`. The owner starts it with `/poteto-mode` and the task. If they only wrote the task, do not send them back: read [its SKILL.md](.claude/skills/poteto-mode/SKILL.md) and follow it.
- **A plain question:** just answer it.
- **Agents:** the owner chose this way of working, so start the agents that its steps ask for. No more than those.

pstack names some tools from Cursor. [Its own page](.claude/docs/harness/claude-code.md) translates them. In addition:

| pstack says | Here |
|---|---|
| `/pstack:<name>`, `pstack:poteto-agent`, `pstack:comment-sicko` | The same without `pstack:` |
| `<pstack>` | `.claude/` |
| `~/.claude/rules/pstack-models.md` | [.claude/rules/pstack-models.md](.claude/rules/pstack-models.md) |
| `/deslop` | Reread the diff before the commit, and cut what is not needed |
| `control-ui` | The project's own `verify-*` skill, else Playwright |
| `control-ui`, for a phone app | The virtual phone in `kits/mobile/`, and a browser copy for looks |
| `gh pr ...`, when it is refused in the cloud | `gh api` with the same request |

## Owner rules

These win over pstack wherever the two differ, also for every agent it starts. pstack goes ahead without asking on anything that can be undone. That holds here too, except:

- **Ask first, every time,** before anything that spends money, opens an account, goes public, chooses a permanent ID, or writes to someone outside the project.
- **The owner approves every merge into `main`.** One branch and one pull request per feature, from the newest `main`. "Merge everything" or "do not stop" covers only what they named. The `Shipping` and `Autopilot-full` playbooks stop before the merge until then.
- **A noticeable change to how something looks** goes to the owner as a picture before it is built.
- **Plain words.** The owner may not be an engineer. Leave principle names, playbook names and checklists out of replies to them. Those belong in the pull request.
- **Never commit** keys, passwords, `.env` files or anyone's private pictures and recordings.

## Project documents

pstack describes each change in its pull request. The three pages in `docs/` describe the whole product.

1. **A new product or a big feature:** update the brief and the design first, and wait for the owner's approval before building. This holds even where pstack would go ahead.
2. **A change to a screen, the data or how parts fit together** updates the matching page in the same pull request.
3. **The pages say how things are now.** Rewrite and take out, never add a history. Git has that.
4. **A small fix** that changes none of this needs no document.

What was tried and tested goes in the pull request. What stays open goes under "Known limits" in the architecture.

## Where things are

| Place | Holds |
|---|---|
| [docs/product-brief.md](docs/product-brief.md) | What is being built, for whom, and what is left out |
| [docs/design.md](docs/design.md) | What each screen does, how it looks, and the checks it must pass |
| [docs/architecture.md](docs/architecture.md) | How the parts fit together, what data is kept, and known limits |
| [shared/tech-stack.md](shared/tech-stack.md) | Tools, code folder and the check command |
| [shared/working-guide.md](shared/working-guide.md) | How work goes with the owner, and lessons. Read it before the first task |
| [shared/code-rules.md](shared/code-rules.md) | What pstack does not say about code for real users |
| [shared/launch-checklist.md](shared/launch-checklist.md) | Everything before the public gets it |
| [shared/decisions.md](shared/decisions.md) | What was decided, and why |
| [setup/](setup/) | First questions, and the cloud environment |
| `kits/mobile/` | Only for phone apps. Read its README before touching one |
| `app/` | The code, once there is some |
