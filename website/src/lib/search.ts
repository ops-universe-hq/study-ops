import { PROBLEMS } from '../data/problems';
import { platformName } from '../data/site';
import { ALIASES, SYNONYMS } from '../data/synonyms';
import type { Problem } from '../data/types';

// The one search index. The hero box, the header's Cmd/Ctrl+K panel and the solution browser all use it.
const SKIP = new Set(['a', 'an', 'the', 'of', 'on', 'in', 'to', 'for', 'and', 'with', 'that', 'is', 'problem', 'problems', 'solution', 'solutions']);
const words = (s: string) => s.toLowerCase().normalize('NFKD').replace(/[\p{M}#'’]/gu, '').split(/[^\p{L}\p{N}+]+/u).filter(Boolean);
const query = (q: string) => { const all = words(q), k = all.filter(x => !SKIP.has(x)); return { tokens: k.length ? k : all, joined: all.join('') }; };

// A phrase as separate words and with its spaces removed; `starts` is where each word begins in `joined`.
interface Phrase { words: string[]; joined: string; starts: number[] }
const phrase = (s: string): Phrase => {
  const w = words(s); let at = 0;
  return { words: w, joined: w.join(''), starts: w.map(x => (at += x.length) - x.length) };
};
// "twosum" is in "two sum", but only from the start of a word, so letters that meet by chance don't count.
const inJoined = (p: Phrase, s: string) => p.starts.some(i => p.joined.startsWith(s, i));

const GROUPS = SYNONYMS.map(g => g.map(t => words(t).join(' ')));
const synonymsOf = (texts: string[]) => {
  const all = texts.map(t => ` ${words(t).join(' ')} `);
  return GROUPS.filter(g => g.some(t => all.some(x => x.includes(` ${t} `) || x.includes(` ${t}s `)))).flat();
};

// Names count most, then pattern, topics and platform, then the description and its synonyms.
const entry = (names: string[], tags: string[] = [], summary = '', num = '') => ({
  num,
  names: names.map(phrase),
  tags: [...tags, ...synonymsOf([...names, ...tags])].map(phrase),
  text: summary ? [summary, ...synonymsOf([summary])].map(phrase) : [],
});
type Entry = ReturnType<typeof entry>;
const INDEX = PROBLEMS.map(p => ({ p, e: entry([p.title, ...(p.synonyms ?? ALIASES[p.id] ?? [])], [p.pattern, ...p.topics, platformName(p.platform)].filter(Boolean), p.summary, String(p.num ?? '')) }));

const singular = (t: string) => (t.length > 3 && t.endsWith('s') ? t.slice(0, -1) : t);
// In names and tags, words of four letters or more match anywhere ("array" finds "subarray").
const inName = (p: Phrase, t: string) => inJoined(p, t) || (t.length > 3 && p.words.some(w => w.includes(singular(t))));
// In descriptions, only from the start of a word, and very short words have to match in full.
const inText = (p: Phrase, t: string) => (t.length < 3 ? p.words.includes(t) : inJoined(p, singular(t)));

const NONE = 9;
// How well an entry fits, lowest first; NONE when some word of the query is nowhere in it.
function score(e: Entry, { tokens, joined }: ReturnType<typeof query>): number {
  if (e.num && e.num === joined) return 0;
  if (joined) {
    if (e.names.some(n => n.joined === joined)) return 1;
    if (e.names[0].joined.startsWith(joined)) return 2;
    if (e.names.some(n => inJoined(n, joined))) return 3;
  }
  const name = (t: string) => t === e.num || e.names.some(p => inName(p, t));
  const tag = (t: string) => name(t) || e.tags.some(p => inName(p, t));
  const text = (t: string) => tag(t) || e.text.some(p => inText(p, t));
  if (tokens.every(name)) return 4;
  if (tokens.every(tag) || (joined.length > 1 && e.tags.some(p => inJoined(p, joined)))) return 5;
  if (tokens.every(text) || (joined.length > 2 && e.text.some(p => inJoined(p, joined)))) return 6;
  return NONE;
}

// The browser asks about the same query many times per render, so the last one is kept.
let last: { q: string; scores: Map<string, number> } | null = null;
const scoresFor = (q: string) => {
  if (last?.q !== q) { const x = query(q); last = { q, scores: new Map(INDEX.map(({ p, e }) => [p.id, score(e, x)])) }; }
  return last!.scores;
};

export const matches = (p: Problem, q: string) => scoresFor(q).get(p.id)! < NONE;
export const byRelevance = (q: string) => { const s = scoresFor(q); return (a: Problem, b: Problem) => s.get(a.id)! - s.get(b.id)!; };

const NAMES = new Map<string, Entry>();
export const nameMatches = (name: string, q: string) => {
  if (!NAMES.has(name)) NAMES.set(name, entry([name]));
  const x = query(q);
  return x.tokens.length > 0 && score(NAMES.get(name)!, x) < NONE;
};

// Every word matches in `exact`, best first. `close` is only filled when nothing is exact:
// problems that share at least two words, and at least half, of the query.
export function findProblems(q: string): { exact: Problem[]; close: Problem[] } {
  const exact = PROBLEMS.filter(p => matches(p, q)).sort(byRelevance(q));
  if (exact.length) return { exact, close: [] };
  const { tokens } = query(q);
  const close = INDEX.map(({ p, e }) => ({ p, n: tokens.filter(t => score(e, { tokens: [t], joined: t }) < NONE).length }))
    .filter(x => x.n >= 2 && x.n * 2 >= tokens.length).sort((a, b) => b.n - a.n).map(x => x.p);
  return { exact, close };
}
