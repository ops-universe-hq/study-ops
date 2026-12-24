import type { Lang, Platform } from './types';

export const REPO = 'https://github.com/ops-universe-hq/study-ops';

// Solution counts are the folders in each source repo on Dec 24, 2026.
export const PLATFORMS: Platform[] = [
  { id: 'leetcode', name: 'LeetCode', count: 641, home: 'https://leetcode.com/', src: 'https://github.com/ankit-parekh-io/leetcode-ops' },
  { id: 'gfg', name: 'GeeksforGeeks', count: 395, home: 'https://www.geeksforgeeks.org/', src: 'https://github.com/ankit-parekh-io/geekforgeek-ops' },
  { id: 'hackerrank', name: 'HackerRank', count: 341, home: 'https://www.hackerrank.com/', src: 'https://github.com/ankit-parekh-io/hackerRank-ops' },
  { id: 'codeforces', name: 'Codeforces', count: 0, home: 'https://codeforces.com/', soon: true },
  { id: 'codechef', name: 'CodeChef', count: 0, home: 'https://www.codechef.com/', soon: true },
];
export const TOTAL = PLATFORMS.reduce((s, p) => s + p.count, 0);
export const platformName = (id: string) => PLATFORMS.find(p => p.id === id)?.name ?? id;

export const LANGS: Record<Lang, string> = { cpp: 'C++', py: 'Python', js: 'JavaScript', java: 'Java' };
export const TAB_LABELS: Record<Lang, string> = { cpp: 'C++', py: 'Python', js: 'JavaScript (Node)', java: 'Java' };
export const TIME = ['O(1)', 'O(log n)', 'O(n)', 'O(n log n)', 'O(n²) or more'];

export const PLUGINS = [
  { id: 'chrome', name: 'Chrome extension', store: 'Chrome Web Store', text: 'Works in Chrome and other Chromium browsers.' },
  { id: 'firefox', name: 'Firefox add-on', store: 'Firefox Add-ons', text: 'Works in Firefox on macOS, Windows and Linux.' },
];
export const SYNC_STEPS = [
  'Connect your GitHub account and pick the repository to sync to.',
  'Solve problems on LeetCode, GeeksforGeeks, HackerRank, Codeforces or CodeChef as you normally do.',
  'Each accepted submission is committed to your repository, one folder per problem with your code and a link back to the problem.',
];
export const BUILDS = [
  { id: 'mac-arm', os: 'mac', name: 'macOS', variant: 'Apple silicon', note: 'For Macs with M-series chips' },
  { id: 'mac-intel', os: 'mac', name: 'macOS', variant: 'Intel', note: 'For Macs with Intel processors' },
  { id: 'win', os: 'windows', name: 'Windows', variant: '64-bit', note: 'For Windows 10 and 11' },
];
export const AI_POINTS: [string, string][] = [
  ['Shows you a solution', 'Gives you a worked solution with the approach and the code, for you to read, learn from and copy. It never submits anything for you.'],
  ['Bring your own key', 'You add an API key from the AI provider you already use, and the assistant runs on it.'],
  ['Pick your model', 'Choose from the models your key gives you access to, and switch whenever you like.'],
  ['Desktop or Chrome', 'Install it as a desktop app or a Chrome extension once you have a plan.'],
];
export const TIERS: { name: string; for: string; pick?: boolean; addon?: boolean; cta: { label: string; href: string }; items: string[] }[] = [
  { name: 'Free', for: 'For everyone', cta: { label: 'Browse solutions', href: '#solutions' }, items: ['Browse and search every solution', 'All filters and problem pages', 'Basic GitHub sync from the Chrome and Firefox extensions', 'Desktop app'] },
  { name: 'Pro', for: 'For people practising every day', pick: true, cta: { label: 'Ask about Pro', href: '#contact' }, items: ['Everything in Free', 'Progress dashboard across all five platforms', 'Streaks and stats by topic and difficulty', 'Richer sync: notes and history in your repository'] },
  { name: 'Teams', for: 'For colleges and bootcamps', cta: { label: 'Talk to us', href: '#contact' }, items: ['Everything in Pro for every member', 'Shared problem lists and assignments', 'Class progress at a glance', 'Admin and seat management'] },
  { name: 'AI assistant', for: 'Add-on to any plan', addon: true, cta: { label: 'See how it works', href: '#downloads' }, items: ['Worked solutions to read and copy, never submitted for you', 'Bring your own API key', 'Choose your model', 'Desktop app or Chrome extension'] },
];
export const FAQ: [string, string][] = [
  ['Is the library really free?', 'Yes. Every solution, filter and problem page is free to browse, and the project is open source under the MIT license.'],
  ['When will prices be announced?', 'Before launch. Until then, paid plans show \u201cPricing coming soon\u201d.'],
  ['Which platforms are covered?', 'LeetCode, GeeksforGeeks and HackerRank today. Codeforces and CodeChef are coming.'],
  ['Does the AI assistant submit answers for me?', 'No. It gives you a worked solution to read and learn from, using your own API key. It never submits anything for you.'],
  ['Can I add a problem or a solution?', 'Yes. Use Submit a problem, with or without a solution. Each one is reviewed before it goes on the site.'],
];
// Email and social links are still to be added by the project owner.
export const CONTACT: { label: string; value: string; href?: string }[] = [
  { label: 'GitHub', value: 'github.com/ops-universe-hq', href: 'https://github.com/ops-universe-hq' },
  { label: 'Issues and ideas', value: 'Open an issue on study-ops', href: 'https://github.com/ops-universe-hq/study-ops/issues' },
  { label: 'Email', value: 'To be added' },
  { label: 'LinkedIn', value: 'To be added' },
  { label: 'X', value: 'To be added' },
];
