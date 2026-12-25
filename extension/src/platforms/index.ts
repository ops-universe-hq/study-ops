import type { PlatformId } from '../types.ts';

/** The platforms that can sync today, for the settings page and popup. */
interface Platform {
  id: PlatformId; name: string; origin: string; example: string;
  /** The name offered for a new repository, and how to spot one the user already has. */
  repo: string; looksLike: RegExp;
  /** Where setup sends the user to solve something. */
  start: string;
}

export const PLATFORMS: Platform[] = [
  { id: 'leetcode', name: 'LeetCode', origin: 'https://leetcode.com/*', example: 'Solutions/0001-two-sum',
    repo: 'leetcode-ops', looksLike: /leetcode/i, start: 'https://leetcode.com/problemset/' },
  { id: 'hackerrank', name: 'HackerRank', origin: 'https://www.hackerrank.com/*', example: 'Algorithms/Warmup/solve-me-first',
    repo: 'hackerrank-ops', looksLike: /hacker-?rank/i, start: 'https://www.hackerrank.com/dashboard' },
  { id: 'gfg', name: 'GeeksforGeeks', origin: 'https://www.geeksforgeeks.org/*', example: 'Arrays/adding-one',
    repo: 'geeksforgeeks-ops', looksLike: /geeks?-?for-?geeks?|gfg/i, start: 'https://www.geeksforgeeks.org/explore' },
  { id: 'codechef', name: 'CodeChef', origin: 'https://www.codechef.com/*', example: 'Solutions/FLOW001-add-two-numbers',
    repo: 'codechef-ops', looksLike: /code-?chef/i, start: 'https://www.codechef.com/practice' },
];
