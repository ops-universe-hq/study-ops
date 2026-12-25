# Browser sync extension: plan

A Chrome and Firefox extension that commits each accepted submission to the user's own GitHub repository, one folder per problem. Launch platforms: LeetCode, HackerRank, GeeksforGeeks, Codeforces and CodeChef. LeetCode comes first.

## Architecture

```
 platform page                          background                        GitHub
┌────────────────────────┐   message   ┌───────────────────────────┐   ┌────────────┐
│ detector               │────────────▶│ queue (storage.local)     │──▶│ one commit │
│  1. sees verdict URL   │             │  → folder layout          │   │ per solve  │
│  2. reads code + facts │◀────────────│  → commit, retry on race  │   └────────────┘
│ toast                  │   result    └───────────────────────────┘
└────────────────────────┘
```

- **Detect without patching the page.** Every platform's page asks its server for the verdict. The content script watches for that request with `PerformanceObserver`, then asks the platform for the accepted submission itself. It does not override `fetch`, scrape the editor or need the `webRequest` permission.
- **Queue before committing.** A submission is stored before GitHub is called, so being offline, signed out or restarted loses nothing. Retrying is safe because identical code is never committed twice.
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

Permissions: `storage`, plus access to the platform's site and `api.github.com`.

## GitHub auth

1. **Device flow with a GitHub App** is the main path. The user picks which repositories the app can reach, the only permission is Contents (read and write), and no client secret has to ship in the extension. GitHub's normal web flow needs a secret, which would mean running a server. This turns on once the app is registered and its client ID is set at build time.
2. **Fine-grained personal access token** works today, and stays for people who prefer it.

Tokens live in `storage.local`, never in synced storage. Content scripts never receive them.

## Per-platform detectors

Each detector implements two functions: `match(request, page)` spots the verdict request and returns a submission ID, and `resolve(id, request)` waits for the verdict and returns the submission, or nothing if it was not accepted.

| Platform | Verdict signal | Status |
| --- | --- | --- |
| LeetCode | `/submissions/detail/<id>/check/` or `/v2/check/`, then GraphQL `submissionDetails` | Built |
| HackerRank | A submit, then REST polling of the challenge's `submissions/<id>` until `score_processed` is 3 | Built |
| GeeksforGeeks | A submit, then a new accepted entry in the problem's `submissions/user/` list, since no address holds the ID | Built |
| CodeChef | Polling of its IDE submit endpoint by solution ID | To confirm |
| Codeforces | The public `user.status` API after a submit; source has to come from the submission page | To confirm, the least direct of the five |

LeetCode, HackerRank and GeeksforGeeks contest submissions are not synced, so a public repository can't leak answers during a live contest. Codeforces and CodeChef need the same rule.

## Repository layout

The same rules as `publish-solution` in leetcode-ops:

| Platform | Folder |
| --- | --- |
| LeetCode | `Solutions/0001-two-sum/` |
| GeeksforGeeks | `<Topic>/<slug>/`, without the ID that ends most slugs, under the first of the problem's topics that already has a folder |
| HackerRank | `<Track>/<Domain>/<slug>/`, reusing the repository's own spelling, such as `Linux_Shell` or `CPP` |
| Codeforces | To decide, for example `<contest>/<index>-<slug>/` |
| CodeChef | To decide, for example `<code>-<slug>/` |

- Files are `<folder>_1.py`, `<folder>_2.cpp` and so on. An unnumbered file counts as 1.
- Code that is already in the folder in the same language is skipped.
- An existing README is never changed. A new one has the title, difficulty, topics and a link. It leaves out the problem statement, following "What not to do" in the [launch plan](../docs/LAUNCH_AND_GROWTH.md).
- Each platform has its own repository setting.

## Order of work

1. LeetCode end to end, in both browser builds.
2. HackerRank, then GeeksforGeeks, which already have a layout to match.
3. CodeChef and Codeforces.
4. Register the GitHub App, then submit to the stores.
