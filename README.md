# My Project Template

A starting point for building a product with Claude Code, the [pstack](https://github.com/cursor/plugins/tree/main/pstack) way. It holds no code of its own.

## Start a new project

1. On GitHub, choose **Use this template**, then **Create a new repository**. If the button is missing, turn on **Template repository** in this repository's settings.
2. Open the new repository in Claude Code. If it asks whether to trust the folder, say yes. Otherwise the commands below are missing.
3. Type `setup`. Claude asks a few questions and fills in the rest.

## Every day

Start a task with `/pstack:poteto-mode` and say what you want:

```
/pstack:poteto-mode the list jumps when I open it. show me it happening first, then fix it.
```

It picks the right way to work, does it, checks it, and opens a pull request. You approve before anything is merged.

| Type | For |
|---|---|
| `/pstack:poteto-mode` | Any real work. It uses the other skills by itself |
| `/pstack:poteto-help` | "Which skill do I need?" |
| `/pstack:ketchup` | What happened, and what is waiting for you |
| `/pstack:bro` | The last answer again, in plain words |
| `/pstack:teach` | Understanding something properly |
| `/pstack:correct` | A mistake that keeps coming back |
| `/pstack:setup-pstack` | How much thinking, and so how much of your allowance, it uses |

## What is inside

| Place | For |
|---|---|
| [AGENTS.md](AGENTS.md) | The main instructions: pstack, and your own rules on top |
| [.claude/skills/pstack/](.claude/skills/pstack/) | All of pstack, with its own [guide](.claude/skills/pstack/docs/guide/README.md) |
| [shared/](shared/) | Product, tools, code rules, working guide, launch checklist, decisions |
| [setup/](setup/) | First questions, and the cloud environment |
| [kits/mobile/](kits/mobile/README.md) | Only for phone apps. `setup` removes it if you do not need it |

## Keep it useful

When a project teaches something that would help the next one, add it here as well. Leave out names, keys, private pictures and anything true for one project only.
