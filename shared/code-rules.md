# Code rules

pstack's principles cover how code is shaped. These cover the people who use it. If the code folder has its own `AGENTS.md`, that covers its tools.

- Colors, spacing and fonts come from the theme file. No hard-coded values in screens.
- Every screen handles loading, empty, error and offline, where they can occur.
- Every control has a name for screen readers, and text still fits at large sizes.
- Data from a server, storage or a link is checked before the app trusts it.
- Whatever ships to a device or browser is readable by anyone. Secrets never go in it.
- Ask for a permission at the moment it is needed, never when the app opens.
- Counting money or usage is one step on the server, so a repeat or a lost answer never counts twice.
- Work that cannot reach the promised quality fails and says so. It never quietly gives something poorer.
- A new dependency needs a one-line reason in the pull request.
