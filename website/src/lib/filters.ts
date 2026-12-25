import { PROBLEMS } from '../data/problems';
import { LANGS, PLATFORMS } from '../data/site';
import type { Difficulty, Lang, Problem } from '../data/types';
import { byRelevance, matches } from './search';

export const DIFFS: Difficulty[] = ['Easy', 'Medium', 'Hard'];
const uniq = (a: string[]) => [...new Set(a)].sort();
// A topic used only once is still searchable, but isn't worth a filter.
const allTopics = PROBLEMS.flatMap(p => p.topics);
const uses = new Map<string, number>();
for (const t of allTopics) uses.set(t, (uses.get(t) ?? 0) + 1);
export const TOPICS = uniq(allTopics.filter(t => uses.get(t)! > 1)).sort((a, b) => uses.get(b)! - uses.get(a)!); // most used first
export const PATTERNS = uniq(PROBLEMS.map(p => p.pattern).filter(Boolean));
export const USED_LANGS = (Object.keys(LANGS) as Lang[]).filter(l => PROBLEMS.some(p => p.langs.includes(l)));
export const STATUS = ['Solved', 'Wanted'];
const statusOf = (p: Problem) => (p.wanted ? 'Wanted' : 'Solved');

export interface Filters {
  q: string;
  platform: string;
  diff: string[];
  topics: string[];
  patterns: string[];
  langs: string[];
  time: string[];
  status: string[];
  sort: SortKey;
}
export type ListKey = 'diff' | 'topics' | 'patterns' | 'langs' | 'time' | 'status';
export const EMPTY: Filters = { q: '', platform: 'all', diff: [], topics: [], patterns: [], langs: [], time: [], status: [], sort: 'relevance' };

const order = new Map(PROBLEMS.map((p, i) => [p.id, i]));
const byOrder = (a: Problem, b: Problem) => order.get(a.id)! - order.get(b.id)!;
const rank = (d: Difficulty) => DIFFS.indexOf(d);
export const SORTS = {
  relevance: ['Default order', byOrder],
  title: ['Title A to Z', (a: Problem, b: Problem) => a.title.localeCompare(b.title)],
  easy: ['Easiest first', (a: Problem, b: Problem) => rank(a.diff) - rank(b.diff) || byOrder(a, b)],
  hard: ['Hardest first', (a: Problem, b: Problem) => rank(b.diff) - rank(a.diff) || byOrder(a, b)],
  number: ['Problem number', (a: Problem, b: Problem) => (a.num ?? 1e9) - (b.num ?? 1e9) || byOrder(a, b)],
} as const;
export type SortKey = keyof typeof SORTS;

const matching = (f: Filters) =>
  PROBLEMS.filter(p =>
    (f.platform === 'all' || p.platform === f.platform) &&
    (!f.q.trim() || matches(p, f.q)) &&
    (!f.diff.length || f.diff.includes(p.diff)) &&
    (!f.topics.length || f.topics.some(t => p.topics.includes(t))) &&
    (!f.patterns.length || f.patterns.includes(p.pattern)) &&
    (!f.langs.length || f.langs.some(l => p.langs.includes(l as Lang))) &&
    (!f.time.length || f.time.includes(p.time)) &&
    (!f.status.length || f.status.includes(statusOf(p)))
  );

export const countProblems = (f: Filters) => matching(f).length;

export function applyFilters(f: Filters): Problem[] {
  return matching(f).sort(f.sort === 'relevance' && f.q.trim() ? byRelevance(f.q) : SORTS[f.sort][1]); // a search lists its best matches first
}

export const toggle = (f: Filters, k: ListKey, v: string): Filters =>
  ({ ...f, [k]: f[k].includes(v) ? f[k].filter(x => x !== v) : [...f[k], v] });

export type Chip = { label: string; remove: (f: Filters) => Filters };
export function chips(f: Filters): Chip[] {
  const c: Chip[] = [];
  if (f.q.trim()) c.push({ label: `“${f.q.trim()}”`, remove: x => ({ ...x, q: '' }) });
  if (f.platform !== 'all') c.push({ label: PLATFORMS.find(p => p.id === f.platform)!.name, remove: x => ({ ...x, platform: 'all' }) });
  for (const k of ['diff', 'topics', 'patterns', 'time', 'status'] as const)
    for (const v of f[k]) c.push({ label: v, remove: x => toggle(x, k, v) });
  for (const v of f.langs) c.push({ label: LANGS[v as Lang], remove: x => toggle(x, 'langs', v) });
  return c;
}

export const related = (p: Problem) => PROBLEMS.filter(x => x.id !== p.id && x.topics.some(t => p.topics.includes(t))).slice(0, 3);
