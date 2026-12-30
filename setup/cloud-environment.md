# Cloud environment

For work in Claude Code on the web. The environment is a setting of your Claude account and not a file, so it does not come with this template. Claude can propose one, and you approve it.

## One for each project

- **Name:** the project's name. Its keys are then not shared with other projects.
- **Network:** limited. Package registries and GitHub, where pstack comes from, are allowed already. Add a website only when the work needs it.
- **Keys:** through the secure form only. Never in the chat, the repository, the environment's variables or its setup script. Those can be read.
- **Setup script:** only if installing takes long in every new chat.

Choose this environment and the `main` branch each time you start a chat.

## Good to know

- The machine is thrown away afterwards. Only what is committed and pushed stays. Write what the next chat must know into the repository.
- A key saved for a website is added on the way out, and Claude never sees it. If a tool refuses to start without one, give it a made-up value.
- `gh api` works there. `gh pr` and `gh run` may not.
- Deleting a branch may be refused. The owner then does it on the repository's branches page.
- GitHub runs checks for free in a public repository. In a private one they use up free minutes. Mac machines use far more than others.
- A phone simulator does not run there. GitHub's machines can run one, as [the mobile kit](../kits/mobile/README.md) explains.
