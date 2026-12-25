# study-ops sync

A Chrome and Firefox extension that saves accepted submissions to your own GitHub repository, one folder per problem. LeetCode, HackerRank, GeeksforGeeks and CodeChef work today. See [PLAN.md](PLAN.md) for the design and Codeforces, which is next.

## Build and load it

Needs Node 24 or later.

```bash
npm install
npm run build
```

- **Chrome:** open `chrome://extensions`, turn on Developer mode, choose **Load unpacked** and pick `dist/chrome`.
- **Firefox 140 or later:** open `about:debugging#/runtime/this-firefox`, choose **Load Temporary Add-on** and pick `dist/firefox/manifest.json`. Firefox removes it when it closes.

## Set it up

1. Open the extension's settings and connect GitHub with a [fine-grained access token](https://github.com/settings/personal-access-tokens/new). Choose only your solutions repositories, and give them **Contents: read and write**.
2. Enter a repository for each platform you use, as `owner/name`.
3. Submit on any of the four sites. When it is accepted, the solution is committed and a message appears in the corner of the page.

Anything accepted before setup, or while offline, waits in the extension's popup and syncs later. Contest submissions are not synced.

## Sign in with GitHub instead of a token

Register a GitHub App with **Contents: read and write**, turn on **Device Flow**, then build with its client ID. The client ID is public.

```bash
STUDY_OPS_GITHUB_CLIENT_ID=Iv23... npm run build
```

Each user also has to install the app on their solutions repository.

## Check it

```bash
npm run typecheck
npm test              # layout, GitHub and detector rules
npm run test:e2e      # the built extension in Chromium, against local stand-ins for each site and GitHub
npm run lint:firefox  # Mozilla's add-on checks, after a build
```

The browser test needs Chromium once: `npx playwright-core install chromium`.

## Add a platform

Write a `Detector` in `src/platforms/`, add its folder rule to `src/layout.ts`, start it in `src/content.ts`, and add the site to `src/platforms/index.ts` and `scripts/manifest.mjs`.
