# Working guide

Principles, how work goes with the owner, and what earlier projects taught. Read it at the start of a chat.

**What goes in here?**

| If it is | It goes in |
|---|---|
| A rule that must always hold | The other pages of `shared/` |
| Something learned, or how the owner likes to work | This page |
| About one feature | Its design or build note |

Written somewhere else already? Link to it, do not repeat it.

## Principles

1. **Smallest useful version first.** Decide what to leave out, and write it down.
2. **Real people before polish.** Five real users early teach more than another round of looks. Pretend users do not count.
3. **Prove it, do not assume it.** Use the real thing, look at it, and say what was not checked.
4. **Fix the cause, not the symptom.** Do not say "fixed" about a guess.
5. **Nobody clears their own work.** Reviews and tests are done by someone who did not build it.
6. **Spend late.** Free plans and no accounts until a check needs them. The owner decides on every cost.
7. **Collect little.** Data that is never collected cannot leak.
8. **Take away before adding.** Fewer files, fewer tools, fewer options.

## Start of a chat

1. Start from the newest `main`, in the project's own cloud environment. See [cloud-environment.md](../setup/cloud-environment.md).
2. Look at the open pull requests. Some wait on purpose. Do not merge or close one because it looks old.
3. Find what is built and what is open in the newest build note. What a screen must do is in the design, and the design wins.

## Working with the owner

- Assume they are not an engineer. Plain words, short answers, a clear next step. Explain a choice by what they would notice.
- **Show a noticeable change as a picture first,** and wait for their choice. One or a few real options, in the product's own style. No generic looks, and no variants nobody asked for.
- For anything that must be felt, such as a slider, make something they can try.
- When they test, say how to get it, what to look at, what is normal, and what could not be checked here.
- **Find it before they do.** The same fault coming back after "fixed" costs the most trust.
- Say it when a step was skipped, when something was only guessed, and when you were wrong.
- End a request for approval with one clear question that names exactly what will happen.
- Their pictures, recordings and contact details are private. Never put them in the repository.

## One feature, from start to end

1. A branch and one pull request, as [AGENTS.md](../AGENTS.md) says. A small fix to something the owner is still trying goes in the same one.
2. The design document first, then the code.
3. For something intricate, look for existing skills before building.
4. The check command, and a look at the thing running.
5. `code-reviewer` for new features, and for anything that touches sign-in, payments, personal data or something people could lose. **Before** the owner gets it, never after.
6. The real product, driven as a person would, on the devices it is for. Look at the pictures.
7. The owner tries it. Merge when they approve and the checks have passed.
8. The build note says what was built, why, what is open and what was tried.

## Proof

- **Passing tests are not proof.** Some faults show only on a real device, or in its simulator.
- **Make a repeatable check early.** Once screens exist, use `create-verification-skill`. Keep it true with `maintain-verification-skill`.
- **Film what moves.** Still pictures from before and after miss a blink that a person sees at once.
- **Count what fails now and then.** Run the old and the new version many times each. One pass proves nothing when it fails 1 time in 600.
- **Doubt the check as well.** Is it your version? Did the step do anything? A check can film the wrong moment, or open an older version, and still say "success".
- **Look at everything on the picture,** not only at what the check was asked to count. A second fault can sit beside the first.
- **Look for the cause before changing code.** A likely explanation costs a round when it is wrong.

## Learned the hard way

- **Screens must not move as they open.** Give them their real size before the first drawing, and keep room for what arrives later. Otherwise the first tap misses.
- **Check every screen** in light and dark, sideways, and with the largest text.
- **Many small drawn parts with shadows are heavy.** Draw them as one.
- **Test and live never share data or keys.** Prove that the test copy cannot reach the live server.
- **Write everything in a repository as if strangers read it.** It may have to be public for a while, for example for free checks. Tell the owner when it can go back to private.

Phone apps have more: [the mobile kit](../kits/mobile/README.md).

## Keep this true

Add a line when something cost more than one try, and take out what no longer holds.
