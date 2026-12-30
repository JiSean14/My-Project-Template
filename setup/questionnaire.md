# Setup questionnaire

Agent: ask everything in one message, in plain words. The owner can say "skip" to take the default. Write the answers into [docs/product-brief.md](../docs/product-brief.md), replacing each placeholder.

1. What is the project called? `{{PROJECT_NAME}}`
2. What does it do, in one sentence? `{{ONE_LINER}}`
3. Who is it for, and what do they use today instead? `{{AUDIENCE}}`
4. What kind of product is it: a phone app, a website, a tool for a computer, something else? `{{PRODUCT_KIND}}`
5. How will it make money? Default: free, decide later. `{{BUSINESS_MODEL}}`
6. Does it need accounts, a server or syncing between devices? Default: no. `{{BACKEND_NEEDS}}`
7. Two or three products whose look you like, and one you dislike. `{{LOOK}}`
8. Which country do you run it from, and where should it start? `{{COUNTRIES}}`
9. Which accounts do you have already, such as GitHub, a store or hosting? Names only, never passwords. `{{ACCOUNTS}}`
10. What can you test on? `{{DEVICES}}`
11. How much thinking should pstack use? **Large** is its own default and uses the most of your allowance. **Medium** and **small** use less.

## After the answers

1. Put the project's name in the title of [AGENTS.md](../AGENTS.md), and take out the line below it about a fresh copy. Replace [README.md](../README.md) with a short one for this project.
2. **Phone app:** follow "First steps" in [the mobile kit](../kits/mobile/README.md).
3. **Anything else:** ask the owner, then run `setup/remove-mobile-kit.sh`. It deletes the phone parts and the lines that point to them.
4. For question 11, follow pstack's `setup-pstack` skill with that budget, but write the result to [.claude/rules/pstack-models.md](../.claude/rules/pstack-models.md). It holds **large** now.
5. Search `AGENTS.md`, `docs/` and `shared/` for `{{`. In `product-brief.md` none may be left. The lines in _italics_ in `docs/` stay until there is something to write. Those in `tech-stack.md` wait for the first code.
6. Offer to set up [the cloud environment](cloud-environment.md).
7. Show the owner how to start: `/poteto-mode` and their idea. Say that it asks about the idea, then shows them the brief and the design to approve, before it builds.
