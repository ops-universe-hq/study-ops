# Changelog

What changed in each version of the browser extension. A release on GitHub and the website show its version's part, so every release needs one: an opening sentence, then a list.

## 0.1.7

Adds Codeforces and HackerEarth.

- **Saves accepted Codeforces solutions**, after a contest or in a virtual one. Gyms and groups are left out.
- **Saves accepted HackerEarth practice solutions.** Partial scores and challenges are left out.
- **Brings in past solutions from both**, as on the other sites.
- **Asks for access to the two new sites.** Your browser may turn the extension off until you accept that.

## 0.1.6

Safer and faster saving to GitHub.

- **Keeps secrets off GitHub.** Before sending a solution, it looks for passwords, tokens, API keys and private keys. If it finds one, the solution stays in your browser, and the extension tells you which problem it was and why.
- **Skips what your repository already has.** On a new browser, or after reinstalling, it no longer reads every past solution again.
- **Sends past solutions in larger commits**, up to 100 at a time, so there are fewer of them.
- **Shows which account it reads from** on each site, and asks before it uses a different one than last time.
- **Fixes GeeksforGeeks saying you aren't signed in**, or missing problems you solved in the last day. The site was repeating an old answer.
- **Can look for past solutions once a day**, if you turn that on. It is off by default, and reads at most 50 problems from each site a day.

## 0.1.5

The extension now tells you when there is a newer version.

- **Says when an update is out**, on its toolbar icon, in its window and settings, and when it saves a solution. It checks about once a day, and you can check whenever you like.
- **Finishes the update with one button.** Unzip the new version over the same folder, then press **Reload** in the extension. Your solutions and settings stay.

## 0.1.4

The first public release.

- **Saves accepted solutions by itself** on LeetCode, HackerRank, GeeksforGeeks and CodeChef. Contest submissions are left alone.
- **Works without an account.** Solutions stay in your browser, and you can download them all.
- **Syncs to your own GitHub repository** if you want that. Each site gets its own folder, so all of them can share one repository. Files already there are never changed.
- **Brings in what you solved before**, with a progress bar for each site. Stop one site or all of them, and refresh to carry on.
- **Shows what it saved**: the problem, difficulty, language, topics and where the solution went.
