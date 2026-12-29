# Browser sync extension: plan

A Chrome and Firefox extension that saves each accepted submission in the browser and, if the user wants, commits it to their own GitHub repository, one folder per problem. Launch platforms: LeetCode, HackerRank, GeeksforGeeks, CodeChef, Codeforces and HackerEarth.

## Architecture

```
 platform page                          background                        GitHub
┌────────────────────────┐   message   ┌───────────────────────────┐   ┌────────────┐
│ detector               │────────────▶│ solutions (storage.local) │──▶│ one commit │
│  1. sees verdict URL   │             │  → folder layout          │   │ per solve  │
│  2. reads code + facts │◀────────────│  → commit, retry on race  │   └────────────┘
│ toast                  │   result    └───────────────────────────┘
└────────────────────────┘
```

- **Detect without patching the page.** Every platform's page asks its server for the verdict. The content script watches for that request with `PerformanceObserver`, then asks the platform for the accepted submission itself. It does not override `fetch`, scrape the editor or need the `webRequest` permission.
- **Local first, GitHub optional.** Every accepted solution is kept in the extension's own storage, with no account, the same approach as the desktop app. Connecting GitHub is a later choice, and adds what is already saved.
- **Save before committing.** A solution is stored before GitHub is called, so being offline, signed out or restarted loses nothing. Retrying is safe because identical code is never committed twice.
- **No server.** The extension talks only to the platform and to GitHub.
- **Small stack.** TypeScript and esbuild, no UI framework and no runtime dependencies.

## Manifest V3, cross-browser

One source tree and one manifest, with a small per-browser difference applied at build time:

| | Chrome | Firefox |
| --- | --- | --- |
| Background | `service_worker` | `scripts` (Firefox has no MV3 service worker) |
| Minimum version | 123 | 140, the first with built-in data consent |
| Extra keys | none | Add-on ID and `data_collection_permissions`, both required by Firefox Add-ons |
| Site access | Granted at install | Can be withdrawn, so the settings page checks and asks again |

Permissions: `storage` and `unlimitedStorage` (the browser may hold the only copy), `scripting` (to cover tabs that were already open), plus access to the platform's site and `api.github.com`.

## GitHub auth

1. **Device flow with a GitHub App** is the main path. The user picks which repositories the app can reach, and no client secret has to ship in the extension. GitHub's normal web flow needs a secret, which would mean running a server. The app needs Contents (read and write), and Administration (write) only to create repositories. This turns on once the app is registered and `github-app.json` is filled in.
2. **Google** works through GitHub, which accepts Google for both sign-up and sign-in. The Google button leads to the same flow. A separate Google login would need a server, and users would still have to connect GitHub.
3. **Fine-grained personal access token** stays for people who prefer it.

Setup opens after installing as a short wizard on one card. Step one asks where to save, with "Only in this browser" already chosen, which leads straight to "Start solving". Choosing GitHub adds one step in between: sign in, then pick or create a repository for each site. Saving works before setup is finished. Later visits show progress, with a link to connect or change GitHub. The order follows Jobright's outline (install, set up, open a site, go), with our own code, wording and design.

Tokens live in `storage.local`, never in synced storage. Content scripts never receive them.

## Per-platform detectors

Each detector implements two functions: `match(request, page)` spots the verdict request and returns a submission ID, and `resolve(id, request)` waits for the verdict and returns the submission, or nothing if it was not accepted.

| Platform | Verdict signal | Status |
| --- | --- | --- |
| LeetCode | `/submissions/detail/<id>/check/` or `/v2/check/`, then GraphQL `submissionDetails` | Built |
| HackerRank | A submit, then REST polling of the challenge's `submissions/<id>` until `score_processed` is 3 | Built |
| GeeksforGeeks | A submit, then a new accepted entry in the problem's `submissions/user/` list, since no address holds the ID | Built |
| CodeChef | `/api/ide/submit?solution_id=<id>`, then `submission-details` and `submission-code` | Built |
| Codeforces | The submit form, then the newest row of the user's own list, the public `user.status` API for the verdict, and the submission page for the code | Built, to try on a real account |
| HackerEarth | `/AJAX/tracelog/submission/<id>/state/120/`, which its page sends once the verdict is in, then `submission-json`, the problem's API and the submission page for the code | Built, to try on a real account |

## Past solutions

The background asks each site which problems are solved, and reads the newest accepted solution to each one that isn't saved. The requests are made by the content script in one of the site's tabs, because only the page has the user's sign-in. `src/import/` holds this.

| Platform | List of solved problems | Left out |
| --- | --- | --- |
| LeetCode | GraphQL `userProgressQuestionList`, then `questionSubmissionList` and `submissionDetails` for each | Submissions from the last two hours, which may be from a contest |
| HackerRank | `/rest/contests/master/submissions/` | Contests, including ProjectEuler+ |
| GeeksforGeeks | `problems/?status=solved`, plus the IDs in `problems/user/solved/` | Contests |
| CodeChef | The `recent/user` table, by username | Contest answers from the last 14 days, and submissions CodeChef gives no link to |
| Codeforces | The public `user.status` API, by username | Gyms and groups, and contest answers from the last 14 days |
| HackerEarth | The accepted rows of the user's submissions table, by username | Challenges and partial scores |

Past solutions go to GitHub up to 40 to a commit, because one commit each would run into GitHub's hourly limit. New ones always go first.

Contest submissions are not synced as they are made on any platform, so a public repository can't leak answers during a live contest.

## Repository layout

Each site has its own folder, so several can share a repository:

| Platform | Folder |
| --- | --- |
| LeetCode | `LeetCode/0001-two-sum/` |
| GeeksforGeeks | `GeeksforGeeks/<Topic>/<slug>/`, without the ID that ends most slugs, under the first of the problem's topics that already has a folder |
| HackerRank | `HackerRank/<Track>/<Domain>/<slug>/`, reusing the repository's own spelling, such as `Linux_Shell` or `CPP` |
| Codeforces | `Codeforces/2242A-bigrams/` |
| HackerEarth | `HackerEarth/<slug>/`, with the site's own slug |
| CodeChef | `CodeChef/FLOW001-add-two-numbers/` |

- A repository named after one site that already has solutions at the top, such as leetcode-ops, keeps that layout as long as no other site uses it. There, LeetCode and CodeChef problems go in `Solutions/` and the others at the top, as `publish-solution` does.
- Files already in a repository are never moved.
- Choosing another repository sends everything saved for that site to it.
- Files are `<folder>_1.py`, `<folder>_2.cpp` and so on. An unnumbered file counts as 1.
- Code that is already in the folder in the same language is skipped.
- An existing README is never changed. A new one has the title, difficulty, topics and a link. It leaves out the problem statement, following "What not to do" in the [launch plan](../docs/LAUNCH_AND_GROWTH.md).
- Each platform has its own repository setting.

## Other browsers

- **Safari:** many Mac users browse with Safari, so it gets a version once Chrome and Firefox are solid. Safari takes the same kind of extension, but it has to be wrapped in a Mac app with Xcode and published through the App Store, which needs a paid Apple Developer account. To check first: that the way we detect submissions, the background script and site permissions all work in Safari.

## Order of work

1. LeetCode, HackerRank, GeeksforGeeks and CodeChef. Built.
2. Codeforces and HackerEarth. Built, to try on real accounts.
3. Make Chrome and Firefox solid: run every platform in Firefox, and try all six on real accounts in both.
4. Register the GitHub App, then submit to the Chrome Web Store and Firefox Add-ons.
5. Safari.
