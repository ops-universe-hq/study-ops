import { PROBLEMS } from '../data/problems';
import { platformName } from '../data/site';
import type { Problem } from '../data/types';

// The one search index. The hero box, the header's Cmd/Ctrl+K panel and the solution browser all use it.
const SKIP = new Set(['a', 'an', 'the', 'of', 'on', 'in', 'to', 'for', 'and', 'with']);
const words = (s: string) => s.toLowerCase().replace(/#/g, '').split(/[^\p{L}\p{N}+']+/u).filter(Boolean);
const tokens = (q: string) => { const w = words(q), k = w.filter(x => !SKIP.has(x)); return k.length ? k : w; };

const textOf = (...parts: string[]) => {
  const t = parts.join(' ').toLowerCase();
  return t.includes('dynamic programming') ? t + ' dp' : t;
};
const INDEX = PROBLEMS.map(p => {
  const text = textOf(p.title, p.pattern, ...p.topics, platformName(p.platform));
  return { p, num: String(p.num ?? ''), title: p.title.toLowerCase(), text, words: words(text) };
});
type Entry = (typeof INDEX)[number];
const BY_ID = new Map(INDEX.map(e => [e.p.id, e]));

// Short words match the start of a word; longer ones match anywhere, with or without a plural "s".
const hit = (e: { text: string; words: string[]; num?: string }, t: string) => {
  if (e.num && e.num === t) return true;
  if (t.length < 3) return e.words.some(w => w.startsWith(t));
  return e.text.includes(t) || (t.length > 3 && t.endsWith('s') && e.text.includes(t.slice(0, -1)));
};

export const matches = (p: Problem, q: string) => tokens(q).every(t => hit(BY_ID.get(p.id)!, t));
export const nameMatches = (name: string, q: string) => {
  const text = textOf(name), e = { text, words: words(text) }, ts = tokens(q);
  return ts.length > 0 && ts.every(t => hit(e, t));
};

// Every word matches in `exact`, best titles first. `close` is only filled when nothing is exact:
// problems that share at least two words, and at least half, of the query.
export function findProblems(q: string): { exact: Problem[]; close: Problem[] } {
  const ts = tokens(q), s = q.trim().toLowerCase();
  const rank = (e: Entry) => (e.num && e.num === s.replace(/^#/, '') ? 0 : e.title.startsWith(s) ? 1 : e.title.includes(s) ? 2 : 3);
  const exact = INDEX.filter(e => ts.every(t => hit(e, t))).sort((a, b) => rank(a) - rank(b)).map(e => e.p);
  if (exact.length) return { exact, close: [] };
  const close = INDEX.map(e => ({ p: e.p, n: ts.filter(t => hit(e, t)).length }))
    .filter(x => x.n >= 2 && x.n * 2 >= ts.length).sort((a, b) => b.n - a.n).map(x => x.p);
  return { exact, close };
}
