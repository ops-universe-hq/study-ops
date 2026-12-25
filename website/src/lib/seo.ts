import { COVERED, LANGS, TOTAL, and, platformName } from '../data/site';
import type { Lang } from '../data/types';
import type { Route } from './routes';
import { LIVE, platformPath, problemPath, topicPath } from './url';

/** What search engines and link previews are told about a page. */
export interface Meta { title: string; description: string; path: string; index: boolean; ld?: object }

const lower = (name: string) => (name === name.toUpperCase() ? name : name.toLowerCase()); // keeps BFS
const langs = (l: Lang[]) => and(l.slice(0, 2).map(x => LANGS[x]));
const clip = (s: string, max = 160) => (s.length <= max ? s : `${s.slice(0, max - 1).replace(/\s+\S*$/, '')}…`);
const named = (title: string) => (title.length > 50 ? title : `${title} | study-ops`);
const crumbs = (...at: [string, string][]) => ({
  '@context': 'https://schema.org', '@type': 'BreadcrumbList',
  itemListElement: [['study-ops', ''], ...at].map(([name, path], i) => ({ '@type': 'ListItem', position: i + 1, name, item: LIVE + path })),
});

export function metaFor(route: Route): Meta {
  const n = (x: number) => x.toLocaleString('en-US');
  switch (route.view) {
    case 'home': return {
      title: 'study-ops: LeetCode, GeeksforGeeks and HackerRank solutions', path: '', index: true,
      description: `${n(TOTAL)} open-source solutions to ${COVERED} problems. Filter by topic, difficulty and language, and copy the code. Free to browse.`,
      ld: { '@context': 'https://schema.org', '@type': 'WebSite', name: 'study-ops', url: LIVE },
    };
    case 'downloads': return { title: named('Desktop app and browser extensions'), path: 'downloads/', index: true, description: 'The study-ops desktop app for macOS and Windows, and extensions that save your accepted submissions to your own GitHub repository. Coming soon.' };
    case 'pricing': return { title: named('Pricing: Free, Pro and Teams plans'), path: 'pricing/', index: true, description: 'Every solution on study-ops is free to browse. See the launch prices for Pro and Teams, which add an AI assistant, progress tracking and team tools.' };
    case 'contact': return { title: named('Contact'), path: 'contact/', index: true, description: 'Ask a question, report a wrong solution or talk to us about study-ops for your college or team.' };
    case 'submit': return { title: named('Submit a coding problem'), path: 'submit/', index: true, description: 'Suggest a coding problem that is missing from the study-ops library, with or without a solution.' };
    case 'platform': {
      const { id, name, count } = route.platform, path = platformPath(id);
      return { title: named(`${name} solutions: ${n(count)} problems with code`), path, index: true, ld: crumbs([name, path]),
        description: `Browse ${n(count)} solved ${name} problems with the full code for each. Free and open source.` };
    }
    case 'topic': {
      const { name, problems, slug } = route.topic, path = topicPath(slug);
      const on = [...new Set(problems.map(p => platformName(p.platform)))];
      return { title: named(`${name} problems and solutions`), path, index: true, ld: crumbs([name, path]),
        description: `${n(problems.length)} solved ${lower(name)} problems from ${and(on)}, each with the full code. Free and open source.` };
    }
    case 'problem': {
      const p = route.problem, site = platformName(p.platform), path = problemPath(p), code = p.wanted ? 'problem' : `${langs(p.langs)} solution`;
      return {
        title: named(`${p.title} (${site}${p.num ? ` ${p.num}` : ''}): ${code}`), path, index: p.explained, ld: crumbs([site, platformPath(p.platform)], [p.title, path]),
        description: clip(p.summary
          ? `${p.summary} ${p.wanted ? '' : `${code}${p.time ? `, ${p.time} time` : ''}.`}`.trim()
          : `${p.wanted ? 'No solution yet for' : `${code} to`} ${p.title}, ${p.num ? `${site} problem ${p.num}` : `a ${site} problem`}${p.topics.length ? `. Topics: ${and(p.topics)}` : ''}.`),
      };
    }
    default: return { title: named('Page not found'), path: '', index: false, description: 'This page is not on study-ops.' };
  }
}

// Keeps the head right as the visitor moves between pages. The first page's head is already in its HTML.
export function applyMeta(route: Route) {
  const m = metaFor(route), set = (selector: string, value: string) => document.head.querySelector(selector)?.setAttribute(selector.startsWith('link') ? 'href' : 'content', value);
  document.title = m.title;
  for (const s of ['meta[name="description"]', 'meta[property="og:description"]']) set(s, m.description);
  set('meta[property="og:title"]', m.title);
  for (const s of ['link[rel="canonical"]', 'meta[property="og:url"]']) set(s, LIVE + m.path);
  set('meta[name="robots"]', m.index ? 'index, follow' : 'noindex, follow');
}
