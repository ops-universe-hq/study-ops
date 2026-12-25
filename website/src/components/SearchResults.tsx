import { useEffect, useMemo, useRef } from 'react';
import { platformName } from '../data/site';
import type { Problem } from '../data/types';
import { EMPTY, PATTERNS, TOPICS, type Filters } from '../lib/filters';
import { findProblems, nameMatches } from '../lib/search';
import { setPrefill } from '../lib/submit';
import PlatformIcon from './PlatformIcon';

export type Hit = { key: string; kind: 'Problem' | 'Close match' | 'Topic' | 'Pattern' | 'Page' | 'Submit' | 'All'; label: string; sub: string; problem?: Problem; go: () => void };
const PAGES = [
  { label: 'Solutions', hash: 'solutions', sub: 'Browse and filter every solution' },
  { label: 'Downloads', hash: 'downloads', sub: 'Desktop app, plugins and AI assistant' },
  { label: 'Pricing', hash: 'pricing', sub: 'Free, Pro, Teams and the AI add-on' },
  { label: 'Contact', hash: 'contact', sub: 'Contact form and links' },
  { label: 'Submit a problem', hash: 'submit', sub: 'Send in a problem that is missing' },
];

// Opens the solution browser, also when the address already points at it.
export const showSolutions = () => {
  if (location.hash === '#solutions') document.getElementById('solutions')?.scrollIntoView();
  else location.hash = 'solutions';
};

// Turns a query into rows for the hero dropdown and the Cmd/Ctrl+K panel. `pages` adds site pages.
export function useSearchHits(q: string, { filters, setFilters, close, pages = false }: { filters: Filters; setFilters: (f: Filters) => void; close: () => void; pages?: boolean }) {
  return useMemo(() => {
    const s = q.trim();
    const open = (hash: string) => () => { close(); location.hash = hash; };
    const browse = (f: Partial<Filters>) => () => { close(); setFilters({ ...EMPTY, sort: filters.sort, ...f }); showSolutions(); };
    const { exact, close: near } = findProblems(s);
    const row = (kind: 'Problem' | 'Close match') => (p: Problem): Hit =>
      ({ key: p.id, kind, label: p.title, problem: p, sub: `${platformName(p.platform)}${p.num ? ' · #' + p.num : ''}${p.pattern || p.topics[0] ? ' · ' + (p.pattern || p.topics[0]) : ''}`, go: open(p.id) });
    const pageHits = pages ? PAGES.filter(p => !s || nameMatches(p.label, s)).map<Hit>(p => ({ key: p.hash, kind: 'Page', label: p.label, sub: p.sub, go: open(p.hash) })) : [];
    const hits: Hit[] = exact.slice(0, s ? 6 : 5).map(row('Problem'));
    if (!exact.length) hits.push(...pageHits);
    if (s && !exact.length) hits.push({ key: 'submit', kind: 'Submit', label: `Submit “${s}”`, sub: 'Not in the library yet. Send it in for review', go: () => { setPrefill({ title: s, platform: 'all' }); open('submit')(); } });
    hits.push(...near.slice(0, 4).map(row('Close match')));
    if (s) {
      hits.push(...TOPICS.filter(t => nameMatches(t, s)).slice(0, 3).map<Hit>(t => ({ key: 't-' + t, kind: 'Topic', label: t, sub: 'Show every problem with this topic', go: browse({ topics: [t] }) })));
      hits.push(...PATTERNS.filter(t => nameMatches(t, s) && !TOPICS.includes(t)).slice(0, 3).map<Hit>(t => ({ key: 'p-' + t, kind: 'Pattern', label: t, sub: 'Show every problem with this pattern', go: browse({ patterns: [t] }) })));
      if (exact.length > 1) hits.push({ key: 'all', kind: 'All', label: `See all ${exact.length.toLocaleString()} results`, sub: 'Open them in the solution browser', go: browse({ q: s }) });
    }
    if (exact.length) hits.push(...pageHits);
    return { hits, count: exact.length };
  }, [q, filters.sort, setFilters, close, pages]);
}

const GLYPHS: Partial<Record<Hit['kind'], string>> = {
  Topic: 'M4 9h16M4 15h16M10 4 8 20M16 4l-2 16', Pattern: 'M4 9h16M4 15h16M10 4 8 20M16 4l-2 16',
  Page: 'M6 3h8l4 4v14H6V3ZM14 3v4h4', Submit: 'M12 5v14M5 12h14', All: 'M5 12h14M13 6l6 6-6 6',
};

export default function SearchResults({ id, hits, active, setActive }: { id: string; hits: Hit[]; active: number; setActive: (n: number) => void }) {
  const list = useRef<HTMLUListElement>(null);
  useEffect(() => { list.current?.querySelector('[aria-selected="true"]')?.scrollIntoView({ block: 'nearest' }); }, [active]);
  return (
    <ul id={id} className="hits" role="listbox" aria-label="Search results" ref={list}>
      {hits.map((h, n) => (
        // Keep focus in the input when a row is pressed, so the click lands before the list closes.
        <li key={h.key} id={`${id}-${n}`} role="option" aria-selected={n === active} className={h.kind === 'Submit' ? 'submit' : ''}
          onMouseMove={() => { if (n !== active) setActive(n); }} onMouseDown={e => e.preventDefault()} onClick={h.go}>
          <span className="hit-icon">{h.problem ? <PlatformIcon id={h.problem.platform} /> : <svg viewBox="0 0 24 24" aria-hidden="true"><path d={GLYPHS[h.kind]} /></svg>}</span>
          <span className="hit-text"><b>{h.label}</b><small>{h.kind === 'Close match' ? 'Close match · ' : ''}{h.sub}</small></span>
          {h.problem ? h.problem.diff && <span className={'diff ' + h.problem.diff.toLowerCase()}>{h.problem.diff}</span> : <span className="hit-kind">{h.kind === 'All' ? '' : h.kind}</span>}
        </li>
      ))}
    </ul>
  );
}
