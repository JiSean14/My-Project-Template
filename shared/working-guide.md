# Working guide

How work goes with the owner, and what earlier projects taught. pstack covers how to build, review and prove things. This page holds only what it does not say.

Something learned, or how the owner likes to work, goes here. A rule for one feature goes in its pull request. Written somewhere else already? Link to it.

## Principles besides pstack's

1. **Real people before polish.** Five real users early teach more than another round of looks. Pretend users do not count.
2. **Spend late.** Free plans and no accounts until something needs them.
3. **Collect little.** Data that is never collected cannot leak.

## Start of a chat

1. Start from the newest `main`, in the project's own cloud environment. See [cloud-environment.md](../setup/cloud-environment.md).
2. Look at the open pull requests. Some wait on purpose. Do not merge or close one because it looks old.

## Working with the owner

- Short answers and a clear next step. Explain a choice by what they would notice.
- **A new idea first gets questions,** not code: who has the problem, what they do today, and what the smallest useful version leaves out.
- **Pictures:** one or a few real options, in the product's own style. No generic looks, and no variants nobody asked for.
- For anything that must be felt, such as a slider, make something they can try.
- When they test, say how to get it, what to look at, what is normal, and what could not be checked here.
- **Find it before they do.** The same fault coming back after "fixed" costs the most trust.
- Say it when a step was skipped, when something was only guessed, and when you were wrong.
- End a request for approval with one clear question that names exactly what will happen.
- A small fix to something they are still trying goes in the same pull request.

## Proof, besides what pstack asks

- **Make a repeatable check early.** Once screens exist, use `create-verification-skill`.
- **Film what moves.** Still pictures from before and after miss a blink that a person sees at once.
- **Count what fails now and then.** Run the old and the new version many times each. One pass proves nothing when it fails 1 time in 600.
- **Doubt the check as well.** Is it your version? Did the step do anything? A check can film the wrong moment, or open an older version, and still say "success".
- **Look at everything on the picture,** not only at what the check was asked to count.

## Learned the hard way

- **Screens must not move as they open.** Give them their real size before the first drawing, and keep room for what arrives later. Otherwise the first tap misses.
- **Check every screen** in light and dark, sideways, and with the largest text.
- **Many small drawn parts with shadows are heavy.** Draw them as one.
- **Test and live never share data or keys.** Prove that the test copy cannot reach the live server.
- **Write everything in a repository as if strangers read it.** It may have to be public for a while, for example for free checks. Tell the owner when it can go back to private.

Phone apps have more: [the mobile kit](../kits/mobile/README.md).

## Keep this true

Add a line when something cost more than one try. When a mistake comes back, a line is not enough: use `correct`, which makes it impossible.
