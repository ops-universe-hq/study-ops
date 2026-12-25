# study-ops website

The marketing site and solution browser for study-ops, built with React, TypeScript and Vite.

## Run it

```bash
cd website
npm install
npm run dev      # local dev server
npm run build    # type-check and build to dist/
```

The site is served from `/study-ops/` (from `src/data/live.json`), so the dev server runs at http://localhost:5173/study-ops/. Pushing to `main` deploys it to GitHub Pages.

## What's here

- `src/components/Header.tsx`: navigation, global search (Ctrl+K or Cmd+K) and the Light, Dark and System theme toggle.
- `src/components/Hero.tsx` and `Story.tsx`: the platform-tile hero and the home page story.
- `src/components/Explorer.tsx` and `Filters.tsx`: the solution browser with platform tabs, filters for difficulty, topic, pattern, language and time complexity, search and sort.
- `src/pages/`: problem page, Downloads (OS-detected desktop builds, Chrome and Firefox sync extensions, AI assistant), Pricing and Contact.
- `scripts/build-data.mjs`: checks every folder in `../solutions/`, stops with a list of what's wrong if one breaks the rules in CONTRIBUTING.md, and reads them into `src/data/generated/problems.json` (the list and search) and `public/code/<id>.json` (every solution and where it came from, loaded when a problem opens). It runs before `dev`, `build` and `typecheck`; run `npm run data` after editing a solution while the dev server is up. It also writes the public JSON API to `public/api/v1/` ([guide](../docs/API.md)). All of these are ignored by git.
- `../scripts/import-solutions.mjs`: fills `../solutions/` from leetcode-ops, geekforgeek-ops and hackerRank-ops: `node scripts/import-solutions.mjs --from <folder holding all three>`. It takes titles, links, difficulty, tags and code, never problem statements, and leaves existing files alone. Other Python versions of a problem go into its `alternates/` folder. It needs `python3`, to tell whether two files are the same solution. `scripts/import-overrides.json` holds the details those repos lack and maps renamed problems to one entry.
- `src/data/synonyms.ts`: search synonyms ("dp" and "dynamic programming") and other names for a problem ("2 sum" for Two Sum).

## Pages and search engines

Every page has its own address (`/pricing/`, `/problems/leetcode/two-sum/`, `/topics/sliding-window/`), listed in `src/lib/routes.ts`. `npm run build` ends with `scripts/prerender.mjs`, which writes each one to `dist/` as finished HTML, plus `404.html` and `sitemap.xml`. React then takes the page over, so the first render must not depend on the visitor's device: use `useInBrowser()` for that.

- Titles, descriptions and which pages search engines may list are in `src/lib/seo.ts`. A problem is listed once it has a summary or an approach; the rest are `noindex` until someone writes one.
- `src/data/live.json` holds the site's address. A custom domain is changed there.
- Old addresses (`#pricing`, `#p-leetcode-two-sum`) are sent on by the script at the top of `index.html`.
- `npm run preview` serves the built pages. `npm run dev` renders in the browser only.

## Not wired up yet

- The contact form has no backend and says so when submitted.
- Extension buttons show "Coming soon". So do the desktop downloads until a `desktop-v*` release is published; the Pages workflow then links to it. To see that state locally: `VITE_DESKTOP_RELEASE=desktop-v0.1.0 npm run dev`.
- Prices, the contact email and social links are still to be decided.
