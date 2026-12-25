# study-ops sync

A Chrome and Firefox extension that saves the problems you solve. Solutions are kept in your browser with no account needed, and can also go to your own GitHub repository, one folder per problem. LeetCode, HackerRank, GeeksforGeeks and CodeChef work today. See [PLAN.md](PLAN.md) for the design and Codeforces, which is next.

## Build and load it

Needs Node 24 or later.

```bash
npm install
npm run build
```

- **Chrome:** open `chrome://extensions`, turn on Developer mode, choose **Load unpacked** and pick `dist/chrome`.
- **Firefox 140 or later:** open `about:debugging#/runtime/this-firefox`, choose **Load Temporary Add-on** and pick `dist/firefox/manifest.json`. Firefox removes it when it closes.

## Set it up

Setup opens after installing and asks where to save. **Only in this browser** is already chosen, so choose **Continue** and start solving. Submit on any of the four sites, and when it is accepted, the solution is saved in the browser and a message appears in the corner of the page. The extension's popup shows your progress. Contest submissions are not saved.

Removing the extension deletes what it saved, so use **Download my solutions** in Settings first.

### Save to GitHub too (optional)

Choose **In this browser and on GitHub** during setup, or **Connect GitHub** in Settings any time later:

1. Choose **Continue with GitHub** or **Continue with Google**, and enter the code on GitHub. Google sign-in happens on GitHub's own page. A build without a registered GitHub App asks for a [fine-grained access token](https://github.com/settings/personal-access-tokens/new) with **Contents: read and write** instead.
2. Pick or create a repository for each site you use.

To start over, choose **Run setup again** in Settings. Your saved solutions are kept.

Solutions you already saved for those sites are committed too. Anything GitHub can't take right away, such as when you're offline, waits and syncs later.

## Turn on sign-in

Sign-in needs a GitHub App, registered once for everyone:

1. [Register it with the settings filled in](https://github.com/organizations/ops-universe-hq/settings/apps/new?name=study-ops-sync&url=https%3A%2F%2Fgithub.com%2Fops-universe-hq%2Fstudy-ops&public=true&webhook_active=false&contents=write&administration=write).
2. Tick **Enable Device Flow** before creating it.
3. Put its client ID and the name from its address (`github.com/apps/<slug>`) in `github-app.json`, then build. Both are public. Never add a client secret or private key.

**Contents** saves solutions. **Administration** is only used to create repositories. Without it, the Create button links to GitHub's own form instead.

## Check it

```bash
npm run typecheck
npm test              # layout, GitHub and detector rules
npm run test:e2e      # the built extension in Chromium, against local stand-ins for each site and GitHub
npm run lint:firefox  # Mozilla's add-on checks, after a build
```

The browser test needs Chromium once: `npx playwright-core install chromium`.

## Add a platform

Write a `Detector` in `src/platforms/`, add its folder rule to `src/layout.ts`, start it in `src/content.ts`, and add the site to `src/platforms/index.ts` and `scripts/manifest.mjs`. Its logo goes in `src/platforms/logos.ts`, with a colour in `src/pages/page.css`.

## Publish it

The store text, images, permission reasons and steps are in [store](store/README.md). `npm run package` makes a ZIP for each store.
