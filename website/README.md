# study-ops website

The marketing site and solution browser for study-ops, built with React, TypeScript and Vite.

## Run it

```bash
cd website
npm install
npm run dev      # local dev server
npm run build    # type-check and build to dist/
```

The site is served from `/study-ops/` (Vite's `base`), so the dev server runs at http://localhost:5173/study-ops/. Pushing to `main` deploys it to GitHub Pages.

## What's here

- `src/components/Header.tsx`: navigation, global search (Ctrl+K or Cmd+K) and the Light, Dark and System theme toggle.
- `src/components/Hero.tsx` and `Story.tsx`: the platform-tile hero and the home page story.
- `src/components/Explorer.tsx` and `Filters.tsx`: the solution browser with platform tabs, filters for difficulty, topic, pattern, language and time complexity, search and sort.
- `src/pages/`: problem page, Downloads (OS-detected desktop builds, Chrome and Firefox sync extensions, AI assistant), Pricing and Contact.
- `vite-library.mjs`: a Vite plugin that reads `../solutions/` when the site is built. Problem details go into the main bundle; write-ups and code load in groups of 50 when a problem is opened. A change in `solutions/` reloads the dev server.
- `src/data/library.ts` and `problems.ts`: the library's problems, plus samples from GeeksforGeeks and HackerRank until those are in `solutions/`.
- `src/data/synonyms.ts`: search synonyms ("dp" and "dynamic programming"). Other names for a problem ("2 sum" for Two Sum) come from `synonyms` in its README.

Routing uses the URL hash (`#downloads`, `#p-<id>`), so the site needs no server rewrites.

## Not wired up yet

- The contact form has no backend and says so when submitted.
- Download and extension buttons show "Coming soon".
- Prices, the contact email and social links are still to be decided.
