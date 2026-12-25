import { PROBLEMS } from '../data/problems';
import { LANGS, PLATFORMS } from '../data/site';
import type { Difficulty, Lang, Problem } from '../data/types';
import { byRelevance, matches } from './search';

export const DIFFS: Difficulty[] = ['Easy', 'Medium', 'Hard'];
// Most used first, so the ones shown before "Show more" are the useful ones.
const byUse = (a: string[]) => {
  const n = new Map<string, number>();
  for (const x of a) if (x) n.set(x, (n.get(x) ?? 0) + 1);
  return [...n].sort((x, y) => y[1] - x[1] || x[0].localeCompare(y[0])).map(([x]) => x);
};
export const TOPICS = byUse(PROBLEMS.flatMap(p => p.topics));
export const PATTERNS = byUse(PROBLEMS.map(p => p.pattern));

export interface Filters {
  q: string;
  platform: string;
  diff: string[];
  topics: string[];
  patterns: string[];
  langs: string[];
  time: string[];
  sort: SortKey;
}
export type ListKey = 'diff' | 'topics' | 'patterns' | 'langs' | 'time';
export const EMPTY: Filters = { q: '', platform: 'all', diff: [], topics: [], patterns: [], langs: [], time: [], sort: 'relevance' };

const order = new Map(PROBLEMS.map((p, i) => [p.id, i]));
const byOrder = (a: Problem, b: Problem) => order.get(a.id)! - order.get(b.id)!;
// Problems without a difficulty go last, whichever way the list is sorted.
const rank = (d: Difficulty | undefined, hardest = false) => (d ? (hardest ? 2 - DIFFS.indexOf(d) : DIFFS.indexOf(d)) : 9);
export const SORTS = {
  relevance: ['Default order', byOrder],
  title: ['Title A to Z', (a: Problem, b: Problem) => a.title.localeCompare(b.title)],
  easy: ['Easiest first', (a: Problem, b: Problem) => rank(a.diff) - rank(b.diff) || byOrder(a, b)],
  hard: ['Hardest first', (a: Problem, b: Problem) => rank(a.diff, true) - rank(b.diff, true) || byOrder(a, b)],
  number: ['Problem number', (a: Problem, b: Problem) => (a.num ?? 1e9) - (b.num ?? 1e9) || byOrder(a, b)],
} as const;
export type SortKey = keyof typeof SORTS;

const filtered = (f: Filters) =>
  PROBLEMS.filter(p =>
    (f.platform === 'all' || p.platform === f.platform) &&
    (!f.q.trim() || matches(p, f.q)) &&
    (!f.diff.length || (p.diff !== undefined && f.diff.includes(p.diff))) &&
    (!f.topics.length || f.topics.some(t => p.topics.includes(t))) &&
    (!f.patterns.length || f.patterns.includes(p.pattern)) &&
    (!f.langs.length || f.langs.some(l => p.langs.includes(l as Lang))) &&
    (!f.time.length || f.time.includes(p.time))
  );
// How many problems a set of filters gives, without the cost of sorting them.
export const countFiltered = (f: Filters) => filtered(f).length;
export function applyFilters(f: Filters): Problem[] {
  return filtered(f).sort(f.sort === 'relevance' && f.q.trim() ? byRelevance(f.q) : SORTS[f.sort][1]); // a search lists its best matches first
}

export const toggle = (f: Filters, k: ListKey, v: string): Filters =>
  ({ ...f, [k]: f[k].includes(v) ? f[k].filter(x => x !== v) : [...f[k], v] });

export type Chip = { label: string; remove: (f: Filters) => Filters };
export function chips(f: Filters): Chip[] {
  const c: Chip[] = [];
  if (f.q.trim()) c.push({ label: `“${f.q.trim()}”`, remove: x => ({ ...x, q: '' }) });
  if (f.platform !== 'all') c.push({ label: PLATFORMS.find(p => p.id === f.platform)!.name, remove: x => ({ ...x, platform: 'all' }) });
  for (const k of ['diff', 'topics', 'patterns', 'time'] as const)
    for (const v of f[k]) c.push({ label: v, remove: x => toggle(x, k, v) });
  for (const v of f.langs) c.push({ label: LANGS[v as Lang], remove: x => toggle(x, 'langs', v) });
  return c;
}

// The closest three: most shared topics, then the same pattern, platform and difficulty.
export const related = (p: Problem) => {
  const near = (x: Problem) => x.topics.filter(t => p.topics.includes(t)).length * 4 - x.topics.length + (p.pattern && x.pattern === p.pattern ? 3 : 0) + (x.platform === p.platform ? 1 : 0) + (x.diff === p.diff ? 1 : 0);
  return PROBLEMS.filter(x => x.id !== p.id && x.topics.some(t => p.topics.includes(t))).map(x => [near(x), x] as const).sort((a, b) => b[0] - a[0]).slice(0, 3).map(([, x]) => x);
};
