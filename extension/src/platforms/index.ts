import type { PlatformId } from '../types.ts';

/** The platforms that can sync today, for the settings page and popup. */
export const PLATFORMS: { id: PlatformId; name: string; origin: string; example: string }[] = [
  { id: 'leetcode', name: 'LeetCode', origin: 'https://leetcode.com/*', example: 'Solutions/0001-two-sum' },
  { id: 'hackerrank', name: 'HackerRank', origin: 'https://www.hackerrank.com/*', example: 'Algorithms/Warmup/solve-me-first' },
  { id: 'gfg', name: 'GeeksforGeeks', origin: 'https://www.geeksforgeeks.org/*', example: 'Arrays/adding-one' },
  { id: 'codechef', name: 'CodeChef', origin: 'https://www.codechef.com/*', example: 'Solutions/FLOW001-add-two-numbers' },
];
