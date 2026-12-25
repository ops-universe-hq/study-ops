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

It began with one developer's solved problems, spread across three platforms with nowhere good to keep them. The aim is one home for all of them that anyone can read and add to.

## See it

| Dark | Light |
| --- | --- |
| ![Home page in the dark theme](docs/images/home-dark.png) | ![Home page in the light theme](docs/images/home-light.png) |
| ![Solution browser in the dark theme](docs/images/browse-dark.png) | ![Solution browser in the light theme](docs/images/browse-light.png) |
| ![Problem page in the dark theme](docs/images/problem-dark.png) | ![Problem page in the light theme](docs/images/problem-light.png) |

## Platforms

| Platform | Solutions collected | Status |
| --- | ---: | --- |
| [LeetCode](https://leetcode.com/) | 1,287 | On the site, in Python |
| [GeeksforGeeks](https://www.geeksforgeeks.org/) | 395 | 17 samples on the site |
| [HackerRank](https://www.hackerrank.com/) | 341 | 14 samples on the site |
| [Codeforces](https://codeforces.com/) | – | Coming soon |
| [CodeChef](https://www.codechef.com/) | – | Coming soon |

> [!NOTE]
> The site is built from [`solutions/`](solutions). Another 75 LeetCode problems are listed as **Wanted**, with no solution yet. Most LeetCode problems still need a description and topics, and GeeksforGeeks and HackerRank show a few samples until they are added to the library.

## Features

- **Filters that narrow quickly:** platform, difficulty, topic, pattern, language and time complexity.
- **Search from anywhere:** press <kbd>Ctrl</kbd> <kbd>K</kbd> or <kbd>⌘</kbd> <kbd>K</kbd> to find problems, topics and pages.
- **Problem pages:** a short summary, the approach, a walkthrough, and the code, with where each solution came from. Solutions are in Python for now, with room for other languages.
- **Light, dark and system themes**, with layouts for phones, tablets and desktops.
- **Accessible by default:** keyboard friendly, and animations respect reduced motion.

## Roadmap

| | What | Status |
| --- | --- | --- |
| 🌐 | **Website:** browse, filter and read solutions | [Live](https://ops-universe-hq.github.io/study-ops/) |
| 🔄 | **Chrome and Firefox sync plugin:** commits your accepted submissions to your own GitHub repository | Planned |
| 💻 | **Desktop app:** the library offline on macOS and Windows, built with Tauri | Planned |
| 🤖 | **AI assistant:** worked solutions to learn from, using your own API key (BYOK) and choice of model. It never submits answers for you | Planned |

Have an idea? [Open an issue](https://github.com/ops-universe-hq/study-ops/issues/new/choose).

## Run the website locally

You need [Node.js](https://nodejs.org/) (deploys use version 24).

```bash
git clone https://github.com/ops-universe-hq/study-ops.git
cd study-ops/website
npm install
npm run dev
```

Then open <http://localhost:5173/study-ops/>. `npm run build` type-checks the site and builds it into `website/dist/`. Changes to `website/` or `solutions/` on `main` deploy to GitHub Pages automatically.

## Repository structure

```text
study-ops/
├── .github/          Issue and pull request templates, Pages deploy workflow
├── docs/             Launch and growth plan, README images
├── scripts/          Library checker
├── solutions/        The library: one folder per platform, then one per problem
├── website/          The site: React, TypeScript and Vite
│   ├── public/       Icons and the 404 page
│   └── src/
│       ├── components/
│       ├── data/     Platforms, the library loader and samples
│       ├── lib/      Routing, filters and search
│       └── pages/
├── CONTRIBUTING.md
└── LICENSE
```

## Contributing

New problems, solutions in another language, clearer explanations and site fixes are all welcome. **[Read the contributing guide](CONTRIBUTING.md)** for the folder layout, code style and pull request checklist.

**Not ready to write code?** Submit a problem without a solution and it becomes a **Wanted** problem that anyone can pick up:

1. Tell us the title, platform and link, with a short summary in your own words.
2. A maintainer reviews it and adds it as Wanted.
3. Someone adds a solution through a pull request.

The site's [Submit your problem](https://ops-universe-hq.github.io/study-ops/#submit) form is a preview and doesn't send anything yet. For now, please use the [new problem issue form](https://github.com/ops-universe-hq/study-ops/issues/new?template=new-problem.yml).

## Not affiliated

study-ops is an independent project. It is not affiliated with or endorsed by LeetCode, GeeksforGeeks, HackerRank, Codeforces or CodeChef. Their names and logos are trademarks of their respective owners. Problem statements belong to the platforms, so study-ops links to them and never copies them.

## License

[MIT](LICENSE)
