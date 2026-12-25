<p align="center">
  <a href="https://ops-universe-hq.github.io/study-ops/">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="docs/images/banner-dark.png">
      <img src="docs/images/banner-light.png" alt="study-ops: worked solutions for coding problems, free and open source" width="100%">
    </picture>
  </a>
</p>

<p align="center">
  <a href="https://github.com/ops-universe-hq/study-ops/actions/workflows/pages.yml"><img src="https://github.com/ops-universe-hq/study-ops/actions/workflows/pages.yml/badge.svg?branch=main" alt="Pages deploy status"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-5b4be0" alt="License: MIT"></a>
  <a href="#platforms"><img src="https://img.shields.io/badge/platforms-5-0fa8bd" alt="Platforms: 5"></a>
  <a href="CONTRIBUTING.md"><img src="https://img.shields.io/badge/PRs-welcome-047857" alt="Pull requests welcome"></a>
</p>

<h3 align="center">
  <a href="https://ops-universe-hq.github.io/study-ops/">Open the live site</a>
  &nbsp;·&nbsp;
  <a href="CONTRIBUTING.md">Contribute</a>
  &nbsp;·&nbsp;
  <a href="#roadmap">Roadmap</a>
</h3>

study-ops is an open-source library of worked solutions to coding problems. Pick a platform, filter to the problem you need, and read the approach, the complexity and the code in one place.

It began as three separate collections, one each for LeetCode, GeeksforGeeks and HackerRank. Together they now hold 2,491 problems, in one home that anyone can read and add to.

## See it

### The website

<picture>
  <source media="(prefers-reduced-motion: reduce) and (prefers-color-scheme: dark)" srcset="docs/images/still-website-dark.webp">
  <source media="(prefers-reduced-motion: reduce)" srcset="docs/images/still-website-light.webp">
  <img src="docs/images/tour-website.webp" width="100%" alt="Animated tour of the website in the light and dark themes: the home page, the solution browser, a problem with its code, and the Downloads page">
</picture>

### The desktop app

In development for macOS and Windows.

<picture>
  <source media="(prefers-reduced-motion: reduce) and (prefers-color-scheme: dark)" srcset="docs/images/still-desktop-dark.webp">
  <source media="(prefers-reduced-motion: reduce)" srcset="docs/images/still-desktop-light.webp">
  <img src="docs/images/tour-desktop.webp" width="100%" alt="Animated tour of the desktop app in the light and dark themes: a problem open beside the list, and the command palette">
</picture>

## Platforms

| Platform | Solutions collected | Status |
| --- | ---: | --- |
| [LeetCode](https://leetcode.com/) | 1,406 | On the site |
| [GeeksforGeeks](https://www.geeksforgeeks.org/) | 615 | On the site |
| [HackerRank](https://www.hackerrank.com/) | 470 | On the site |
| [Codeforces](https://codeforces.com/) | – | Coming soon |
| [CodeChef](https://www.codechef.com/) | – | Coming soon |

> [!NOTE]
> The code for every solution is on the site. Written explanations are still thin: 51 problems have a short summary, and [one](https://ops-universe-hq.github.io/study-ops/problems/leetcode/longest-substring-without-repeating-characters/) has a full walkthrough. Adding one is a great first contribution.

## Features

- **Filters that narrow quickly:** platform, difficulty, topic, pattern, language and time complexity.
- **Search from anywhere:** press <kbd>Ctrl</kbd> <kbd>K</kbd> or <kbd>⌘</kbd> <kbd>K</kbd> to find problems, topics and pages.
- **Problem pages:** press <kbd>J</kbd> and <kbd>K</kbd> for the next and previous problem, and copy the code in one click. There are code tabs for C++, Python, JavaScript (Node), Java, SQL and Bash, with a summary and approach where someone has written them.
- **[JSON API](docs/API.md):** the whole library as plain JSON files, free to build on, with no key.
- **Light, dark and system themes**, with layouts for phones, tablets and desktops.
- **Accessible by default:** keyboard friendly, and animations respect reduced motion.

## Roadmap

| | What | Status |
| --- | --- | --- |
| 🌐 | **Website:** browse, filter and read solutions | [Live](https://ops-universe-hq.github.io/study-ops/) |
| 🔄 | **Sync extension for Chrome, Firefox, Edge and Safari:** commits your accepted submissions to your own GitHub repository | Planned |
| 💻 | **Desktop app:** the library offline on macOS and Windows, built with Tauri | Planned |
| 🤖 | **AI assistant:** worked solutions to learn from, using your own API key (BYOK) and choice of model. It never submits answers for you | Planned |

Have an idea? [Open an issue](https://github.com/ops-universe-hq/study-ops/issues/new/choose).

## Run the website locally

**You need** [Git](https://git-scm.com/) and [Node.js](https://nodejs.org/) 20 or later. Deploys use version 24. There are no accounts, keys or databases to set up.

**1. Get the code and install it**

```bash
git clone https://github.com/ops-universe-hq/study-ops.git
cd study-ops/website
npm install
```

**2. Start the site**

```bash
npm run dev
```

**3. Open <http://localhost:5173/study-ops/>.** Keep the `/study-ops/` at the end, because the live site uses the same path. Edits to the site show up as you save.

### Commands

Run these inside `website/`:

| Command | What it does |
| --- | --- |
| `npm run dev` | Starts the site with live reload |
| `npm run data` | Reads `solutions/` again. Run it after editing a solution while the site is running |
| `npm run typecheck` | Checks the types without building |
| `npm run build` | Checks the types and builds the site into `website/dist/` |
| `npm run preview` | Serves that build, to check it before a pull request |

### If something goes wrong

- **The page is blank or not found:** check that the address ends in `/study-ops/`.
- **Port 5173 is busy:** Vite picks the next free port. Use the address it prints.
- **"Problems in solutions/" appears:** a problem's `README.md` has a mistake in its details block. The message names the folder and what to fix.

Changes to `website/` or `solutions/` deploy to the [live site](https://ops-universe-hq.github.io/study-ops/) when they reach `main`.

## Repository structure

```text
study-ops/
├── solutions/              The library: one folder per problem
│   ├── leetcode/
│   │   └── 0001-two-sum/
│   │       ├── README.md   Title, link, difficulty, topics and write-up
│   │       ├── solution.cpp
│   │       ├── solution.py
│   │       └── Solution.java
│   ├── geeksforgeeks/
│   └── hackerrank/
├── website/                The site: React, TypeScript and Vite
│   ├── public/             Icons and the 404 page
│   ├── scripts/            Turns solutions/ into the site's data
│   └── src/
│       ├── components/     Header, search, filters, cards, code tabs
│       ├── data/           Platforms, page text and search synonyms
│       ├── lib/            Routing, filters, search and theme
│       ├── pages/          One file per page
│       └── styles.css      Colours for both themes, and all styles
├── scripts/                Imports solutions from the original archives
├── docs/                   JSON API guide, launch plan and README images
├── .github/                Issue forms, pull request template, deploy workflow
├── CONTRIBUTING.md
└── LICENSE
```

**Where to make a change:**

| To | Go to |
| --- | --- |
| Add or fix a solution | `solutions/<platform>/<problem>/`, using the [contributing guide](CONTRIBUTING.md#folder-layout) |
| Write a summary or approach | That problem's `README.md` |
| Teach search another name for a problem | `website/src/data/synonyms.ts` |
| Change a page | `website/src/pages/` |
| Change colours or layout | `website/src/styles.css` |

The site has no copy of its own to keep in step: it is built from `solutions/` each time. [`website/README.md`](website/README.md) explains how.

## Contributing

New problems, solutions in another language, clearer explanations and site fixes are all welcome. **[Read the contributing guide](CONTRIBUTING.md)** for the folder layout, code style and pull request checklist.

**Not ready to write code?** Submit a problem without a solution and it becomes a **Wanted** problem that anyone can pick up:

1. Tell us the title, platform and link, with a short summary in your own words.
2. A maintainer reviews it and adds it as Wanted.
3. Someone adds a solution through a pull request.

The site's [Submit your problem](https://ops-universe-hq.github.io/study-ops/submit/) form is a preview and doesn't send anything yet. For now, please use the [new problem issue form](https://github.com/ops-universe-hq/study-ops/issues/new?template=new-problem.yml).

## Not affiliated

study-ops is an independent project. It is not affiliated with or endorsed by LeetCode, GeeksforGeeks, HackerRank, Codeforces or CodeChef. Their names and logos are trademarks of their respective owners. Problem statements belong to the platforms, so study-ops links to them and never copies them.

## License

[MIT](LICENSE)
