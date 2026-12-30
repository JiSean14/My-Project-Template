# Mobile kit

Only for phone apps. It adds to the rules in `shared/` and does not replace them. The tools here are for **Expo (React Native)**, one codebase for iPhone and Android that needs no Mac to build. Another choice needs its own reason in [decisions.md](../../_meta/decisions.md).

## First steps

1. Install the Expo plugin for this project: `claude plugin install expo@claude-plugins-official --scope project`, then start a new chat. It brings the skills named below.
2. In stage 04, make the app in `app/` with Expo's own starter. That also writes `app/AGENTS.md` with Expo's current commands.
3. Copy `tests/worklets.test.ts` to `app/src/`, and the other two files in `tests/` to `app/test-support/`. It finds a mistake that closes the app while a finger moves. It needs `@babel/core` and its types.
4. Allow these websites in the [cloud environment](../../setup/cloud-environment.md): `api.expo.dev`, `expo.dev`, `docs.expo.dev`, `mcp.expo.dev`, `reactnative.dev`. For quick updates, save an Expo key for `api.expo.dev`.

## What is here

| File | For |
|---|---|
| [store-rules.md](store-rules.md) | What Apple and Google ask for, and the accounts |
| [touch-checklist.md](touch-checklist.md) | Before building or testing anything a finger moves |
| [virtual-phone/](virtual-phone/) | Using the app on a virtual Android phone on GitHub |
| [tests/](tests/) | The worklet test from step 3 |

## Skills for each role

From the Expo plugin, unless it says otherwise. Load only what the task needs.

| Role | Always | When needed |
|---|---|---|
| `solution-architect` | `expo-overview` | `expo-project-structure`, `expo-data-fetching`, `expo-examples`, `eas-hosting`, `expo-module` |
| `ux-designer` | `expo-native-ui` | `expo-design-system`, `expo-animation` |
| `frontend-engineer` | `expo-overview`, `expo-router`, `expo-ui` | `expo-native-ui`, `expo-design-system`, `expo-data-fetching`, `expo-dev-client`, `expo-module`, `expo-upgrade`. `gestures` and `animations`, already in this repository |
| `backend-engineer` | | `eas-hosting`, `expo-examples` |
| `data-engineer` | | `eas-observe`, `eas-update-insights` |
| `qa-engineer` | | `eas-simulator` (uses the Expo account, so ask first), `expo-dev-client` |
| `release-manager` | `eas-app-stores` | `eas-update`, `eas-update-insights`, `eas-workflows`, `expo-dev-client` |

## Extra rules

- Look up every Expo API in the docs for the installed version. It changes with each release.
- Install packages the way `app/AGENTS.md` says, so that versions fit together.
- Anything prefixed `EXPO_PUBLIC_` is inside the app and readable by anyone.
- Sign-in tokens go in the phone's secure storage.
- iPhone and Android are tested separately. What was learned on one is not true for the other.

## The virtual phone

The machine Claude works on cannot run one, but GitHub's can.

1. **Try the tools:** start the workflow `Virtual phone` without an app, on the Actions page or with `gh api -X POST repos/OWNER/REPO/actions/workflows/virtual-phone.yml/dispatches -f ref=main`. It uses Android's own Settings, and takes about 10 minutes.
2. **With your app:** have a workflow build an APK and upload it, then name that upload, the app's ID and words from its first screen.
3. **Write your own script** from [try-it.py](virtual-phone/try-it.py). Add a step for every new thing a person can do.
4. **Bring back what it saw:** `kits/mobile/virtual-phone/results.py "Virtual phone" <folder outside the repository>`. Open the pictures and look.

Before you believe a result:

- Did it start? A job that ends within seconds about payments or a spending limit never ran.
- Is it your version? A phone that is online can fetch an older published one. Use `OFFLINE=1` with `open-app.sh`.
- Did the step do anything? Read what is on the screen, not only "success".

It draws few pictures a second and its camera shows a test picture. Smooth movement, heat, battery, calls and the camera need a real phone. When only the screens changed, `swap-screens.sh` puts them into an app that was built before, which saves most of an hour.

A **browser copy** of the app is quicker for layout, colors and words. Swap the camera, database and other phone parts for pretend ones in Metro's `resolveRequest`. It proves nothing about touch or the phone.

## Learned the hard way

**Movement**
- Code that runs with the finger (a worklet) must not call a plain function. The app then closes. Neither a browser nor most tests show it.
- An animation that starts together with a view that was just added can get lost in Reanimated. React Native's own `Animated` did not have that.
- On a busy phone Reanimated could drop finished animations too early. `FORCE_REACT_RENDER_FOR_SETTLED_ANIMATIONS: false` under `reanimated.staticFeatureFlags` in `package.json` helped in version 4.7. It needs a new build.
- On Android, `SafeAreaView` learns the size of the phone's bars only after its first drawing, so its content jumps. A plain view padded with `useSafeAreaInsets()` does not.

**Camera and video**
- First prove on a real phone that it can record as wanted: a long session, heat, battery, an answered call, a locked screen.
- 4K with stabilisation dropped pictures on a mid-range phone. Without it, 4K was smooth.
- Phones hide some of their cameras from other apps, often the wide one. No app can change that.
- Copy video without encoding wherever possible. Encoding loses quality, and HDR colors.
- Store only file names. On iPhone the app's folder can move.
- Take the place out of a video before it is shared.

**Android builds and updates**
- Quick updates carry screens and code in TypeScript. A change to native code, a package or the app's settings needs a new file to install.
- Commit before publishing an update, so that it names the right version. Know how to go back to the one before.
- An installed app takes only updates with the same fingerprint. Some settings change the build without changing it.
- Making a release build smaller (R8) can remove code that is needed, and then the app closes on opening. Try exactly that build before a store gets it.
- GitHub can build an APK for free in a public repository. Such a test build is signed with a public test key and can never go to a store.

**iPhone**
- A simulated iPhone runs on GitHub's Macs and needs no Apple account. It has no camera, heat or calls.
- On a real one, installing without a paid membership lasts 7 days, and needs a Mac with Apple's newest Xcode.
- An app that is `inactive` was not left: a ringing call and Control Center also cause it.
- Sign-ins in secure storage can survive deleting the app.
- An app that offers sign-in through Google or others usually has to offer Apple's as well (check).
