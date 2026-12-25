import type { Solved } from '../storage.ts';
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

/** How many different problems are solved on each site, leaving out sites with none. */
export function countSolved(solved: Solved[]): { name: string; count: number }[] {
  return PLATFORMS.map(p => ({ name: p.name, count: new Set(solved.filter(s => s.submission.platform === p.id).map(s => s.submission.slug)).size }))
    .filter(p => p.count);
}

export function solvedSummary(solved: Solved[]): string {
  const sites = countSolved(solved);
  const total = sites.reduce((sum, s) => sum + s.count, 0);
  return `${total} ${total === 1 ? 'problem' : 'problems'} solved: ${sites.map(s => `${s.name} ${s.count}`).join(', ')}.`;
}
