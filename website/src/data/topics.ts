import { slug } from '../lib/url';
import { PROBLEMS } from './problems';
import type { Problem } from './types';

/** A topic or pattern with its own page. The two overlap ("Backtracking" is both), so they share one list. */
export interface Topic { slug: string; name: string; isTopic: boolean; problems: Problem[] }

const MIN = 15; // with fewer problems than this, the page would have too little on it
const all = new Map<string, Topic>();
for (const p of PROBLEMS) {
  const names = [...p.topics.map(name => ({ name, isTopic: true })), ...(p.pattern ? [{ name: p.pattern, isTopic: false }] : [])];
  for (const { name, isTopic } of names) {
    const key = slug(name), t = all.get(key) ?? { slug: key, name, isTopic, problems: [] };
    if (isTopic && !t.isTopic) { t.name = name; t.isTopic = true; }
    if (t.problems[t.problems.length - 1] !== p) t.problems.push(p);
    all.set(key, t);
  }
}
export const TOPIC_PAGES = [...all.values()].filter(t => t.problems.length >= MIN).sort((a, b) => b.problems.length - a.problems.length || a.name.localeCompare(b.name));
const bySlug = new Map(TOPIC_PAGES.map(t => [t.slug, t]));
export const topicPage = (nameOrSlug: string) => bySlug.get(slug(nameOrSlug));
