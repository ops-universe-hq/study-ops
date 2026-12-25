# Contributing to study-ops

Thanks for helping. This guide covers adding problems and solutions. For site changes, see [Working on the website](#working-on-the-website).

**Pick a way in:**

- **Add a solution** to a new problem, or in another language: [open a pull request](#open-a-pull-request).
- **Suggest a problem** you'd like solved: [submit it as Wanted](#submit-a-problem-and-wanted-problems).
- **Report a mistake** in a solution or explanation: [open an issue](https://github.com/ops-universe-hq/study-ops/issues/new/choose).

> [!NOTE]
> The site is built from the `solutions/` folder, so a merged solution shows up on it a few minutes later. Most existing problems have code but no write-up yet, and adding a summary and approach to one is a great first contribution.

## Folder layout

Each problem has one folder, inside its platform's folder:

```text
solutions/
├── leetcode/
│   └── 0003-longest-substring-without-repeating-characters/
│       ├── README.md
│       ├── solution.py
│       ├── solution.js
│       ├── Solution.java
│       └── solution.cpp
├── geeksforgeeks/
│   └── height-of-heap/
├── hackerrank/
├── codeforces/
└── codechef/
```

If a folder doesn't exist yet, create it. Check for an existing one first: about 2,490 problems are already here.

**Naming:**

- Use the problem's title in lowercase, with hyphens between words and no other punctuation.
- Put the platform's own number or code first if it has one:

| Platform | Folder name | Example |
| --- | --- | --- |
| LeetCode | Four-digit number, then title | `0049-group-anagrams` |
| GeeksforGeeks | Title | `height-of-heap` |
| HackerRank | Title | `climbing-the-leaderboard` |
| Codeforces | Contest and letter, then title | `4a-watermelon` |
| CodeChef | Problem code, then title | `flow001-add-two-numbers` |

## Files

| File | Language | Needed? |
| --- | --- | --- |
| `README.md` | Summary and approach | Always |
| `solution.py` | Python 3 | Any subset |
| `solution.js` | JavaScript (Node) | Any subset |
| `Solution.java` | Java | Any subset |
| `solution.cpp` | C++17 | Any subset |
| `solution.sql` | SQL | Database problems |
| `solution.sh` | Bash | Shell problems |

One language is enough. If you have a genuinely different second solution in the same language, put it in `alternates/` as `solution_2.py`, `solution_3.py` and so on, with the extension of its language. The site shows each one as its own tab.

A folder with only a `README.md` is a [Wanted](#submit-a-problem-and-wanted-problems) problem.

### README.md

Copy this and fill it in:

```markdown
---
title: Longest Substring Without Repeating Characters
platform: leetcode
number: 3
difficulty: Medium
topics: [Strings, Hash]
pattern: Sliding window
time: O(n)
space: O(k)
url: https://leetcode.com/problems/longest-substring-without-repeating-characters/
---

## Summary

Find the length of the longest stretch of a string in which no character appears twice.

## Approach

Keep a window of characters with no repeats. Move its right end one step at a time.
If the new character is already inside, drop characters from the left until it isn't.
Record the longest window seen.

## Complexity

- Time: O(n). Each character enters and leaves the window at most once.
- Space: O(k), where k is the size of the character set.
```

- `platform` is the folder name: `leetcode`, `geeksforgeeks`, `hackerrank`, `codeforces` or `codechef`.
- `difficulty` is `Easy`, `Medium` or `Hard`. Use your best judgement if the platform doesn't give one.
- Leave out `number` if there isn't one.
- `solutions` is optional, and says where each file came from. List every file in `alternates/` there:

  ```yaml
  solutions:
    - { file: solution.py, origin: contributor }
    - { file: alternates/solution_2.py, origin: contributor }
  ```

  `origin` is `contributor` for your own code, or `generated` if an AI tool wrote it. The imported solutions use `automation` for ones added by an automation and `unknown` where that wasn't recorded. `manual` is for ones the maintainer wrote by hand.

## Don't copy problem statements

Problem statements, examples, constraints and editorials belong to the platforms.

- **Do** link to the problem and describe it in a sentence or two of your own.
- **Do** write the approach yourself, and make up your own examples.
- **Don't** paste or lightly reword the statement, or include the platform's images.
- **Don't** submit someone else's solution as your own, or post solutions to contests that are still running.

Pull requests that copy a statement can't be merged until it's removed.

## Code style

Write for someone reading the solution for the first time.

- Keep the function or class signature the platform gives you, so the code can be pasted in and run.
- Choose names that explain themselves: `left` and `right`, not `a` and `b`.
- Comment on why a step works, not on what the line says.
- Submit one clear solution per language. Add another to `alternates/` only if it takes a different approach, and explain both in the README.
- Remove debug output, unused code and commented-out attempts.

| Language | Conventions |
| --- | --- |
| Python | 4 spaces, `snake_case`, [PEP 8](https://peps.python.org/pep-0008/). The platform's own method names are fine as they are |
| JavaScript | 2 spaces, `const` and `let`, semicolons, standard library only |
| Java | 4 spaces, `camelCase`, list the imports you use |
| C++ | 4 spaces, C++17, include the headers you use |

## Testing

You can let a command make the folder, or add your file to one that exists. It finds the problem by its link or title, never replaces a solution, and checks the result:

```bash
node scripts/add-solution.mjs hackerrank --title "Plus Minus" --url https://www.hackerrank.com/challenges/plus-minus/problem --difficulty Easy --origin contributor solution.py
```

Run `npm run data` in `website/` to check your folder: the file names, the details at the top of the README, and that nothing looks like a copied statement. The same check runs on your pull request. Nothing runs the solutions themselves, so please test before you open a pull request:

1. **Submit it on the platform** and make sure it is accepted.
2. **Try the edge cases** that apply: empty input, one item, duplicates, negative numbers and the largest input allowed.
3. **Check the complexity** in your README matches the code.
4. **Test each language separately.** A direct translation can still fail, for example on integer overflow in Java or C++.

Say in the pull request which languages were accepted. If you can't submit one, say so and describe how you tested it.

## Submit a problem, and Wanted problems

You can add a problem without solving it:

1. **Send it in.** Give the title, platform, link and a short summary in your own words. A solution is optional.
2. **It gets reviewed.** A maintainer checks the details.
3. **It's added.** With a solution, it's ready to study. Without one, it's listed as **Wanted**.

The site's [Submit your problem](https://ops-universe-hq.github.io/study-ops/#submit) form will do this for you by opening a pull request, but it's a preview and **doesn't send anything yet**. Until it does, use the [new problem issue form](https://github.com/ops-universe-hq/study-ops/issues/new?template=new-problem.yml).

**A Wanted problem** is a folder with only a `README.md`, marked `wanted: true` at the top. Leave out the approach and complexity.

**To solve one:**

1. Look for `wanted: true` under `solutions/`, or browse the [`help wanted` issues](https://github.com/ops-universe-hq/study-ops/issues?q=is%3Aopen+label%3A%22help+wanted%22).
2. Comment on the issue, if there is one, so two people don't solve it at once.
3. Add your solution, complete the README and remove the `wanted: true` line.

## Open a pull request

1. [Fork the repository](https://github.com/ops-universe-hq/study-ops/fork) and clone your fork.
2. Create a branch:

   ```bash
   git switch -c add-leetcode-0049-group-anagrams
   ```

3. Add the problem folder.
4. Commit with a short message that says what you added:

   ```bash
   git commit -m "Add LeetCode 49 Group Anagrams in Python and Java"
   ```

5. Push the branch and open a pull request against `main`. Add `Closes #` and the issue number if there is one.

Please keep each pull request to one problem, or one small group of related problems.

### Checklist

- [ ] The folder and file names follow the layout above.
- [ ] `README.md` has the details at the top, a summary and, unless it's Wanted, the approach and complexity.
- [ ] The summary is in my own words and links to the problem.
- [ ] Each solution was accepted on the platform, or I explained how I tested it.
- [ ] The code is my own work and has no debug output.
- [ ] I'm happy for it to be shared under the MIT license.

## Working on the website

```bash
cd website
npm install
npm run dev      # http://localhost:5173/study-ops/
npm run build    # type-check and build
```

Before you open a pull request, make sure `npm run build` passes. Check your change in the light and dark themes and at phone width, and include a screenshot if it changes how something looks.

## License

study-ops uses the [MIT License](LICENSE). By contributing, you agree to share your work under it, and you confirm you have the right to do so.
