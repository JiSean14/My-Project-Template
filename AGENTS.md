# {{PROJECT_NAME}}

If the title above still has curly brackets, this is a fresh copy. When the owner types `setup`, run [setup/questionnaire.md](setup/questionnaire.md) before anything else.

## How work is done: pstack

This project works the pstack way. [.claude/settings.json](.claude/settings.json) loads it as a plugin, with all its skills, principles and playbooks.

- **Building, fixing, designing, testing or releasing anything:** follow `poteto-mode`. The owner starts it with `/pstack:poteto-mode` and the task. If they only wrote the task, do not send them back: read `skills/poteto-mode/SKILL.md` in the newest folder under `~/.claude/plugins/cache/cursor-plugins/pstack/`, and follow it.
- **A plain question:** just answer it.
- **Which skill to use:** `/pstack:poteto-help`.
- **pstack is not there:** say so, and run `claude plugin marketplace add cursor/plugins --scope project` and `claude plugin install pstack@cursor-plugins --scope project`. Then a new chat has it. Do not carry on as if it were loaded.

pstack names some tools from Cursor. Its own `docs/harness/claude-code.md` translates them. In addition:

| pstack says | Here |
|---|---|
| `/deslop` | Reread the diff before the commit, and cut what is not needed |
| `control-ui` | The project's own `verify-*` skill, else Playwright |
| `control-ui`, for a phone app | The virtual phone in `kits/mobile/`, and a browser copy for looks |
| `gh pr ...`, when it is refused in the cloud | `gh api` with the same request |
| `~/.claude/rules/pstack-models.md` | [.claude/rules/pstack-models.md](.claude/rules/pstack-models.md) |

## Owner rules

These win over pstack wherever the two differ, also for every agent it starts. pstack goes ahead without asking on anything that can be undone. That holds here too, except:

- **Ask first, every time,** before anything that spends money, opens an account, goes public, chooses a permanent ID, or writes to someone outside the project.
- **The owner approves every merge into `main`.** One branch and one pull request per feature, from the newest `main`. "Merge everything" or "do not stop" covers only what they named. The `Shipping` and `Autopilot-full` playbooks stop before the merge until then.
- **A noticeable change to how something looks** goes to the owner as a picture before it is built.
- **Plain words.** The owner may not be an engineer. Leave principle names, playbook names and checklists out of replies to them. Those belong in the pull request.
- **Never commit** keys, passwords, `.env` files or anyone's private pictures and recordings.

## Where things are

| Place | Holds |
|---|---|
| [shared/product.md](shared/product.md) | What is being built, and for whom |
| [shared/tech-stack.md](shared/tech-stack.md) | Tools, code folder and the check command |
| [shared/working-guide.md](shared/working-guide.md) | How work goes with the owner, and lessons. Read it before the first task |
| [shared/code-rules.md](shared/code-rules.md) | What pstack does not say about code for real users |
| [shared/launch-checklist.md](shared/launch-checklist.md) | Everything before the public gets it |
| [shared/decisions.md](shared/decisions.md) | What was decided, and why |
| [setup/](setup/) | First questions, and the cloud environment |
| `kits/mobile/` | Only for phone apps. Read its README before touching one |
| `app/` | The code, once there is some |
