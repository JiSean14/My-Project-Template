# Team

[CONTEXT.md](../CONTEXT.md) says who owns each stage. This file says how the roles work together. Each role's skills and limits are in its own file in `.claude/agents/`.

## Who is needed when, and where they run

| Role | When | Runs |
|---|---|---|
| `product-manager` | Every feature | Main chat |
| `ux-designer` | Every feature | Main chat |
| `solution-architect` | New data, a new service, or the first release | Main chat |
| `frontend-engineer` | Every feature | Main chat for small work, separate agent for large pieces |
| `backend-engineer` | Only once 03 chooses a server | Separate agent |
| `data-engineer` | Only once there is a database, or usage to measure | Separate agent |
| `code-reviewer` | After each piece in 04, before it counts as finished. Never builds | Always a separate agent |
| `qa-engineer` | Every feature and bug fix | Always a separate agent |
| `security-reviewer` | Reviews 03 and 05. Never builds | Always a separate agent |
| `release-manager` | Anything that leaves this computer | Main chat |

Makers who need the owner's input work in the main chat. Checkers stay separate so they judge work they did not make.

## Taking a role in the main chat

1. Read the role's file in `.claude/agents/`, load the skills listed at its top, and follow it and the stage's `CONTEXT.md`.
2. Tell the owner which role is speaking. Hold one role at a time, and keep to its limits.
3. At a checkpoint, ask the owner directly.
4. Write the stage output, then stop for approval before taking the next role.

## Using a separate agent

1. Give it the slug, the path to the stage's `CONTEXT.md`, and any user decisions that are not in a file yet.
2. Give QA and security the files to check, not your opinion of the work.
3. It cannot talk to the owner. If it returns a question, ask the owner and send the answer back to the same agent.
4. Show the owner its findings as reported, including the ones you disagree with.

## Rules for every role

- Write only your own stage's output, plus the code your role owns. If another role's file is wrong, say so and send it back.
- Never report something as tested, checked or approved unless it was.
- Two roles may work at once only if they touch different files. For app and server, agree the requests in 03 first.
- Run one role at a time by default. Each separate agent starts fresh and rereads its files, which uses more of the owner's allowance.

## Skills to add when needed

Look for one before building something intricate. Read it, check its license, and add it only after the owner agrees. Write in [decisions.md](../_meta/decisions.md) where it came from.

| Skill | For | Add when |
|---|---|---|
| `supabase`, `supabase-postgres-best-practices` from supabase/agent-skills (MIT) | Backend, data | 03 chooses Supabase, or Postgres for the second one |
| `metadata-optimization`, `keyword-research`, `screenshot-optimization`, `app-rejection-recovery` from appeeky/aso-skills (MIT, made by a company selling a related service) | Release | Preparing the first store listing |
