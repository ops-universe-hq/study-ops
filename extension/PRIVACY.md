# study-ops sync: privacy policy

Published by Ankit Parekh. In effect from 1 January 2027.

study-ops sync is a browser extension that saves the coding problems you solve. The project has no server for it: we never receive your solutions, your sign-in or anything about how you use it. There is no analytics, advertising or tracking.

## What it reads

On LeetCode, HackerRank, GeeksforGeeks and CodeChef, the extension watches for the page asking for the verdict on a solution you submitted. If it was accepted, the extension asks that same site for:

- your code and its language
- the problem's title, link, number, difficulty and topics
- the submission's ID

It makes these requests while you are signed in to the site, so your browser sends that site its own cookies. The extension doesn't read or keep your cookies or password. It ignores wrong answers and contest submissions, and runs on no other sites.

## What it keeps in your browser

- the solutions above and when they were saved
- your settings, such as which repository each site uses
- if you connect GitHub: your GitHub username and an access token, which lets the extension work without asking you to sign in each time

This stays in the extension's own storage in this browser. It is not separately encrypted.

## What it sends, and to whom

**Nothing leaves your browser unless you connect GitHub.** If you do:

- signing in happens on GitHub's own page, even with Google, so the extension never sees a password
- your code and the problem details go straight to GitHub, into the repository you picked for that site
- the token goes to GitHub with each request, to prove it's you

If the repository is public, anyone can read what is saved there. GitHub handles this data under [its privacy statement](https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement). Nothing is sent to anyone else.

## Deleting it

- **Sign out** in Settings removes the token from your browser. To end the access on GitHub too, revoke it under [Authorized GitHub Apps](https://github.com/settings/apps/authorizations), or delete the token if you made one yourself.
- Removing the extension deletes everything it keeps in your browser. Use **Download my solutions** first if you want a copy.
- Anything already in your GitHub repository is yours, and stays until you delete it there.

## Limited use

The use of information received from the browser's APIs follows the [Chrome Web Store User Data Policy](https://developer.chrome.com/docs/webstore/program-policies/user-data-faq), including the Limited Use requirements. Your data is used only to save your solutions and show your progress. It is never sold, never used for advertising or credit decisions, and no person reads it.

## Changes and questions

Changes are made on this page, and its history shows each one. For questions, email Ankit Parekh at [ankit77parekh@gmail.com](mailto:ankit77parekh@gmail.com). You can also [open an issue](https://github.com/ops-universe-hq/study-ops/issues), but issues are public, so please don't include private details.
