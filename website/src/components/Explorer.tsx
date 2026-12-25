import { useEffect, useMemo, useState } from 'react';
import { LANGS, PLATFORMS, TIME } from '../data/site';
import type { Lang } from '../data/types';
import { DIFFS, EMPTY, PATTERNS, STATUS, TOPICS, USED_LANGS, applyFilters, countProblems, toggle, type Filters, type ListKey } from '../lib/filters';
import { Chips, EmptyState, SearchBox, SortSelect } from './Filters';
import PlatformIcon from './PlatformIcon';
import ProblemCard from './ProblemCard';

type Set = (f: Filters) => void;
const GROUPS: { key: ListKey; label: string; values: string[]; name: (v: string) => string; open: boolean }[] = [
  { key: 'diff', label: 'Difficulty', values: DIFFS, name: v => v, open: true },
  { key: 'status', label: 'Status', values: STATUS, name: v => v, open: true },
  { key: 'topics', label: 'Topic', values: TOPICS, name: v => v, open: true },
  { key: 'langs', label: 'Language', values: USED_LANGS, name: v => LANGS[v as Lang], open: true },
  { key: 'patterns', label: 'Pattern', values: PATTERNS, name: v => v, open: false },
  { key: 'time', label: 'Time complexity', values: TIME, name: v => v, open: false },
];
const SHOW = 6;
const PAGE = 60; // cards drawn at a time

// Shop-style facet sidebar: each option shows how many problems it would give with the other filters kept.
function Facets({ f, set }: { f: Filters; set: Set }) {
  const [more, setMore] = useState<Record<string, boolean>>({});
  const count = (k: ListKey, v: string) => countProblems({ ...f, [k]: [v] });
  return (
    <div className="facets">
      <details className="facet" open>
        <summary>Platform</summary>
        <div className="facet-list">
          {[{ id: 'all' as const, name: 'All platforms' }, ...PLATFORMS].map(p => (
            <label key={p.id} className="fopt">
              <input type="radio" name="platform" checked={f.platform === p.id} onChange={() => set({ ...f, platform: p.id })} />
              <span className="pname"><PlatformIcon id={p.id} />{p.name}</span>
              <em>{'soon' in p && p.soon ? 'Soon' : countProblems({ ...f, platform: p.id })}</em>
            </label>
          ))}
        </div>
      </details>
      {GROUPS.map(g => {
        const vals = more[g.key] || g.values.length <= SHOW + 2 ? g.values : g.values.filter((v, i) => i < SHOW || f[g.key].includes(v)); // a chosen one always shows
        return (
          <details key={g.key} className="facet" open={g.open}>
            <summary>{g.label}{f[g.key].length > 0 && <b className="fcount">{f[g.key].length}</b>}</summary>
            <div className="facet-list">
              {vals.map(v => {
                const n = count(g.key, v), on = f[g.key].includes(v);
                return (
                  <label key={v} data-filter={`${g.key}:${v}`} className={'fopt' + (!n && !on ? ' dim' : '')}>
                    <input type="checkbox" checked={on} onChange={() => set(toggle(f, g.key, v))} />
                    <span>{g.name(v)}</span><em>{n}</em>
                  </label>
                );
              })}
              {vals.length < g.values.length && <button type="button" className="more" onClick={() => setMore({ ...more, [g.key]: true })}>Show {g.values.length - vals.length} more</button>}
              {more[g.key] && g.values.length > SHOW + 2 && <button type="button" className="more" onClick={() => setMore({ ...more, [g.key]: false })}>Show fewer</button>}
            </div>
          </details>
        );
      })}
    </div>
  );
}

// E-commerce style browser: filters on the left (a slide-over drawer on small screens), results on the right.
export default function Explorer({ f, set }: { f: Filters; set: Set }) {
  const list = useMemo(() => applyFilters(f), [f]);
  const [shown, setShown] = useState(PAGE);
  useEffect(() => setShown(PAGE), [f]);
  const [drawer, setDrawer] = useState(false);
  const active = f.diff.length + f.topics.length + f.patterns.length + f.langs.length + f.time.length + f.status.length + (f.platform !== 'all' ? 1 : 0);
  const pristine = active === 0 && !f.q && f.sort === EMPTY.sort;
  useEffect(() => {
    if (!drawer) return;
    const esc = (e: KeyboardEvent) => { if (e.key === 'Escape') setDrawer(false); };
    addEventListener('keydown', esc);
    document.body.classList.add('no-scroll');
    return () => { removeEventListener('keydown', esc); document.body.classList.remove('no-scroll'); };
  }, [drawer]);
  return (
    <div className="shop">
      {drawer && <div className="scrim" onClick={() => setDrawer(false)} />}
      <aside className={'sidebar' + (drawer ? ' open' : '')} aria-label="Filters">
        <div className="sidebar-head">
          <h3>Filters</h3>
          <button type="button" className="btn ghost reset" disabled={pristine} onClick={() => set({ ...EMPTY })}>Reset filters</button>
          <button type="button" className="drawer-close" aria-label="Close filters" onClick={() => setDrawer(false)}>×</button>
        </div>
        <Facets f={f} set={set} />
        <button type="button" className="btn primary drawer-done" onClick={() => setDrawer(false)}>Show {list.length} {list.length === 1 ? 'problem' : 'problems'}</button>
      </aside>
      <div className="shop-main">
        <div className="shop-bar">
          <SearchBox f={f} set={set} id="q" />
          <button type="button" className="btn ghost filters-btn" onClick={() => setDrawer(true)} aria-expanded={drawer}>
            Filters{active > 0 && <b className="fcount">{active}</b>}
          </button>
          <SortSelect f={f} set={set} />
        </div>
        <Chips f={f} set={set} n={list.length} />
        {list.length
          ? <>
              <div className="grid">{list.slice(0, shown).map(p => <ProblemCard key={p.id} p={p} />)}</div>
              {list.length > shown && (
                <p className="show-more"><button type="button" className="btn ghost" onClick={() => setShown(shown + PAGE)}>Show {Math.min(PAGE, list.length - shown)} more</button>
                  <span>Showing {shown} of {list.length.toLocaleString()}</span></p>
              )}
            </>
          : <EmptyState f={f} set={set} />}
        <p className="fine shop-note">LeetCode comes from the open library, and most of its descriptions are still to be written. GeeksforGeeks and HackerRank show a small sample until they are added. Missing a problem? <a href="#submit">Submit it</a>.</p>
      </div>
    </div>
  );
}
