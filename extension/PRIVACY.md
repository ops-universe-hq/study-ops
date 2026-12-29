# study-ops sync: privacy policy

Published by Ankit Parekh. In effect from 1 January 2027.

study-ops sync is a browser extension that saves the coding problems you solve. The project has no server for it: we never receive your solutions, your sign-in or anything about how you use it. There is no analytics, advertising or tracking.

## What it reads

On LeetCode, HackerRank, GeeksforGeeks, CodeChef and HackerEarth, the extension watches for the page asking for the verdict on a solution you submitted. On Codeforces, it notices that you sent the submit form, and then asks Codeforces' public API for the verdict. If it was accepted, the extension asks that same site for:

- your code and its language
- the problem's title, link, number, difficulty and topics
- the submission's ID and when it was made

When you finish setup or choose **Refresh**, it also asks each site which problems you have solved, and reads your newest accepted solution to each one that isn't saved yet. It first asks the site for your username there, and shows it, so you can see which account it reads from. It may open a tab for the site in the background, and closes it when done.

If you tick **Do this every day**, it does the same once a day while your browser is open, for up to 50 problems on each site you've brought solutions in from. This is off unless you turn it on.

It makes these requests while you are signed in to the site, so your browser sends that site its own cookies. The extension doesn't read or keep your cookies or password. On LeetCode it passes the site's own security code (its CSRF token) back to LeetCode, which requires it. It doesn't save wrong answers. It ignores submissions made in a contest, except that past solutions can include ones from contests that have ended. It runs on no other sites.

## What it keeps in your browser

- the solutions above and when they were saved
- your settings, such as which repository each site uses
- when it last checked for a newer version, and what that version was
- how many problems each site says you have solved, and the names of some of those on GeeksforGeeks
- your username on each site, to tell you if a different account is signed in later
- whether you turned on the daily import, and when it last ran
- which site your last submission was on, when, and whether it was saved
- if you connect GitHub: your GitHub username and an access token, which lets the extension work without asking you to sign in each time

This stays in the extension's own storage in this browser. It is not separately encrypted.

## What it sends, and to whom

**Your solutions and settings never leave your browser unless you connect GitHub.** If you do:

- signing in happens on GitHub's own page, even with Google, so the extension never sees a password
- your code and the problem details go straight to GitHub, into the repository you picked for that site
- before bringing in past solutions, the extension asks GitHub for the list of files in that repository, to skip what is already there
- the token goes to GitHub with each request, to prove it's you

Before sending a solution, the extension looks for passwords, tokens and keys in it. It does this in your browser. If it finds one, it doesn't send that solution, and tells you. It can't recognise every secret, so please don't put any in your code.

If the repository is public, anyone can read what is saved there. GitHub handles this data under [its privacy statement](https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement). Nothing is sent to anyone else.

If you installed the extension from a ZIP file, it also asks GitHub about once a day whether there is a newer version, whether or not you connected GitHub. The request has no account, token or solution in it. As with any request, GitHub can see your IP address and browser. Copies from a browser's store don't do this, because the browser updates them.

## Deleting it

- **Sign out** in Settings removes the token from your browser. To end the access on GitHub too, revoke it under [Authorized GitHub Apps](https://github.com/settings/apps/authorizations), or delete the token if you made one yourself.
- Removing the extension deletes everything it keeps in your browser. Use **Download my solutions** first if you want a copy.
- Anything already in your GitHub repository is yours, and stays until you delete it there.

## Limited use

The use of information received from the browser's APIs follows the [Chrome Web Store User Data Policy](https://developer.chrome.com/docs/webstore/program-policies/user-data-faq), including the Limited Use requirements. Your data is used only to save your solutions and show your progress. It is never sold, never used for advertising or credit decisions, and no person reads it.

## Changes and questions

Changes are made on this page, and its history shows each one. For questions, email Ankit Parekh at [ankit77parekh@gmail.com](mailto:ankit77parekh@gmail.com). You can also [open an issue](https://github.com/ops-universe-hq/study-ops/issues), but issues are public, so please don't include private details.
