# JSON API

The whole study-ops library as JSON, for anyone to build on. It's free, needs no key, and works from a web page as well as a server.

**Base address:** `https://ops-universe-hq.github.io/study-ops/api/v1/`

| File | What it holds |
| --- | --- |
| `index.json` | How many problems there are, by platform and language |
| `problems.json` | Every problem's details, without the code |
| `problems/{id}.json` | One problem's details, its approach and all its solutions |

These are plain files, so there is no search or paging on the server. Load `problems.json` once, filter it yourself, then fetch the problems you need by `id`.

## Example

```js
const api = 'https://ops-universe-hq.github.io/study-ops/api/v1/';
const { problems } = await (await fetch(api + 'problems.json')).json();
const easy = problems.filter(p => p.difficulty === 'Easy' && p.languages.includes('python'));

const problem = await (await fetch(`${api}problems/${easy[0].id}.json`)).json();
console.log(problem.title, problem.solutions[0].code);
```

## Fields

| Field | Type | Notes |
| --- | --- | --- |
| `id` | text | Such as `leetcode-two-sum` |
| `platform` | text | `leetcode`, `geeksforgeeks` or `hackerrank` |
| `number` | number or null | The platform's own problem number |
| `title` | text | |
| `difficulty` | text or null | `Easy`, `Medium` or `Hard` |
| `topics` | list | Can be empty |
| `pattern` | text or null | Such as `Hashing` |
| `summary` | text or null | A short description in our own words |
| `time`, `space` | text or null | Complexity of the main solution |
| `languages` | list | `cpp`, `python`, `javascript`, `java`, `sql`, `bash` |
| `wanted` | true or false | True when nobody has solved it here yet |
| `problemUrl` | text or null | The problem on its own platform |
| `pageUrl` | text | The problem on study-ops |
| `sourceUrl` | text | Its folder on GitHub |

`problems/{id}.json` adds:

| Field | Type | Notes |
| --- | --- | --- |
| `approach` | text or null | Markdown |
| `solutions` | list | Each has `language`, `code` and `origin`. The main solution comes first |

`origin` says where a solution came from: `manual`, `automation`, `contributor`, `generated` or `unknown`.

## Good to know

- **Many fields are null.** Most problems have no summary or complexity yet. [Adding one](../CONTRIBUTING.md) improves the API too.
- **Problem statements aren't included.** They belong to each platform, so use `problemUrl`.
- **It updates with the site**, a few minutes after a change reaches `main`. Please keep a copy instead of fetching every file on each visit.
- **Changes:** new fields can appear in `v1`. Removing or renaming one would mean a `v2`.
- **License:** the code is under the [MIT license](../LICENSE), so keep the license notice when you reuse it.
