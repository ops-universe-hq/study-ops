# Store listing

Copy these into each store. The text is the same everywhere unless a store is named.

| Field | Value |
| --- | --- |
| Name | study-ops sync |
| Language | English |
| Category | Chrome: Education. Firefox: Other. Edge: Developer tools. Pick the closest if a store's list differs |
| Website | https://study-ops.ankit-parekh.dev/ |
| Support | https://github.com/ops-universe-hq/study-ops/issues |
| Privacy policy | https://github.com/ops-universe-hq/study-ops/blob/main/extension/PRIVACY.md |
| Price | Free |
| Licence (Firefox) | MIT |
| Firefox web address | study-ops-sync |

## Summary

This is also the manifest's description, and Chrome and Edge read it from there. It is 128 characters; Chrome allows 132 and Firefox 250.

> Saves your accepted LeetCode, HackerRank, GeeksforGeeks and CodeChef solutions, with an optional copy in your GitHub repository.

## Description

```text
study-ops sync keeps every coding problem you solve. Submit as usual, and when your solution is accepted, it is saved for you.

WORKS ON
• LeetCode
• HackerRank
• GeeksforGeeks
• CodeChef

WHAT YOU SOLVED BEFORE, TOO
Setup also brings in your past accepted solutions from each site you're signed in to. Choose Refresh whenever you like to update your counts and pick up anything missing, and watch the progress for each site.

SAVED IN YOUR BROWSER
Solutions are kept in your browser from the start, with no account. See how many you have solved on each site, and download them all whenever you like.

ON GITHUB TOO, IF YOU WANT
Connect GitHub and each solution is also added to your own repository, in a folder for that problem under its site's name. Pick a repository for each site, share one between them or create a new one, private by default. Files already there are never changed. If you're offline, solutions wait and sync later.

PRIVATE BY DESIGN
Nothing leaves your browser unless you connect GitHub, and then it goes straight to GitHub. There are no ads, analytics or tracking. The code is open source: https://github.com/ops-universe-hq/study-ops

GOOD TO KNOW
• Only accepted solutions are saved. Wrong answers and answers to running contests are not.
• For problems you solved before, it saves your newest accepted solution to each. With hundreds of them this takes a while.
• Removing the extension deletes what it saved in your browser, so download a copy first.

study-ops is an independent project. It is not affiliated with or endorsed by LeetCode, HackerRank, GeeksforGeeks, CodeChef or GitHub.
```

**Edge search terms:** leetcode, hackerrank, geeksforgeeks, codechef, github sync, coding practice, solutions

## Images

All are in [images](images). `npm run store:images` draws them again from the current build. They show the real extension with example data. The problem page in the first one is a plain stand-in, not a copy of a coding site.

| Image | Chrome | Firefox | Edge |
| --- | --- | --- | --- |
| Icon | `icon-chrome-128.png` | `../public/icons/128.png` | `icon-edge-300.png` |
| `screenshot-1` to `screenshot-5` (1280×800) | All five | All five | All five |
| `promo-small-440x280.png` | Yes | – | Yes |
| `promo-large-1400x560.png` | Marquee | – | Large tile |

## Single purpose

> Saves the user's own accepted solutions from coding practice sites, in the browser and, if the user chooses, in their own GitHub repository.

## Why each permission is needed

| Permission | Reason to give |
| --- | --- |
| `storage` | Keeps the user's saved solutions, their settings and, if they connect GitHub, their sign-in, in the browser. |
| `unlimitedStorage` | Saved solutions may exist only in the browser, and accumulate over years of practice. Without this, saving would fail at the 10 MB limit and the user would lose work. |
| `scripting` | Adds the extension's own content script to coding site tabs that were already open when it was installed or updated. Without this, a problem the user had open would not be saved. It only runs the packaged script, and only on the four coding sites. |
| `alarms` | Wakes the extension to look for past solutions once a day, only after the user turns that on in settings. It is off by default. |
| `https://leetcode.com/*`, `https://www.hackerrank.com/*`, `https://www.codechef.com/*` | The content script notices when the page receives the verdict on the user's submission, and reads that submission from the site if it was accepted. Problems appear at many addresses on these sites, and the sites change pages without reloading, so the script has to be there from the start. After setup, or when the user chooses Refresh, it also reads their past accepted solutions from the site. Settings also uses this access to tell the user when the browser is blocking a site. |
| `https://www.geeksforgeeks.org/*` | The same purpose. The content script runs only on `/problems/` and `/explore` pages, not on articles. |
| `https://api.github.com/*` | After the user connects GitHub: lists their repositories, creates one if they ask, and commits their solutions. A copy loaded from a ZIP file also checks here for a newer version. A copy from the store doesn't. |
| `https://github.com/login/*` | Used only when the user chooses to sign in: gets the sign-in code and exchanges it for a token, through GitHub's device flow. |

**Remote code:** No. All code is in the package. Replies from GitHub and the coding sites are read as data and never run.

## Data use

| Question | Answer |
| --- | --- |
| Chrome: data collected | Tick **Authentication information** (GitHub token) and **Website content** (the user's code and the problem's details). Leave the rest unticked |
| Chrome: the three certifications | All true: data is not sold, not used for unrelated purposes, and not used for credit decisions |
| Edge: personal information | Yes, with the privacy policy link. A GitHub username and token are kept if the user connects |
| Firefox | Read from the manifest: none required, `authenticationInfo` and `websiteContent` optional. Firefox asks when the user connects GitHub |

## Notes for reviewers

```text
No account is needed to test the main feature:
1. Install. Setup opens. Leave "Only in this browser" selected and choose Continue.
2. Sign in to a free LeetCode account and open https://leetcode.com/problems/two-sum/
3. Submit a correct solution. When it is accepted, a "Saved in study-ops" message appears at the bottom right.
4. Open the extension's popup to see it listed.
5. Finishing setup, or Refresh in the popup, also saves solutions the account had accepted before. It may open a tab for each site in the background, and closes it when done. For sites you aren't signed in to, it says so. LeetCode solutions from the last two hours are left for a later Refresh, because they may be from a running contest.

To test GitHub: in Settings choose Connect GitHub, then Continue with GitHub, and enter the code shown on GitHub's page. Then choose a repository for LeetCode. Any free GitHub account works.

In the store version, github.com and api.github.com are contacted only after the user connects GitHub. A copy you load unpacked also asks api.github.com once a day for the newest version number, because the browser doesn't update such copies.
```

Add this for Firefox, with `study-ops-sync-firefox-source.zip`:

```text
The code is TypeScript bundled with esbuild, not minified. To rebuild it, with Node 24 or later:
  npm ci
  npm run build
The result in dist/firefox matches the submitted package. There are no runtime dependencies.
```
