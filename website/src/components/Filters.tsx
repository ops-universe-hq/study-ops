import { useEffect, useRef } from 'react';
import { LANGS, PLATFORMS, TIME, TOTAL } from '../data/site';
import type { Lang } from '../data/types';
import { setPrefill } from '../lib/submit';
import { DIFFS, EMPTY, PATTERNS, SORTS, STATUS, TOPICS, USED_LANGS, chips, toggle, type Filters, type ListKey, type SortKey } from '../lib/filters';

type Set = (f: Filters) => void;

export function PlatformTabs({ f, set }: { f: Filters; set: Set }) {
  return (
    <div className="ptabs" role="group" aria-label="Choose a platform">
      <button type="button" aria-pressed={f.platform === 'all'} onClick={() => set({ ...f, platform: 'all' })}>
        <b>All platforms</b><small>{TOTAL.toLocaleString()} solutions</small>
      </button>
      {PLATFORMS.map(p => (
        <button type="button" key={p.id} aria-pressed={f.platform === p.id} onClick={() => set({ ...f, platform: p.id })}>
          <b>{p.name}</b><small>{p.soon ? 'Coming soon' : `${p.count.toLocaleString()} solutions`}</small>
        </button>
      ))}
    </div>
  );
}

export function SearchBox({ f, set, id, placeholder = 'Search by name, number or pattern' }: { f: Filters; set: Set; id: string; placeholder?: string }) {
  return (
    <label className="search">
      <span className="sr">Search problems</span>
      <input id={id} type="search" value={f.q} placeholder={placeholder} onChange={e => set({ ...f, q: e.target.value })} />
    </label>
  );
}

const GROUPS: [ListKey, string, string[], (v: string) => string][] = [
  ['diff', 'Difficulty', DIFFS, v => v],
  ['topics', 'Topic', TOPICS, v => v],
  ['patterns', 'Pattern', PATTERNS, v => v],
  ['langs', 'Language', USED_LANGS, v => LANGS[v as Lang]],
  ['time', 'Time complexity', TIME, v => v],
  ['status', 'Status', STATUS, v => v],
];

// Each filter group is a dropdown; only one stays open, and a click elsewhere closes it.
export function FilterGroups({ f, set }: { f: Filters; set: Set }) {
  const box = useRef<HTMLDivElement>(null);
  useEffect(() => {
    const out = (e: MouseEvent) => {
      box.current?.querySelectorAll('details[open]').forEach(d => { if (!d.contains(e.target as Node)) d.removeAttribute('open'); });
    };
    document.addEventListener('mousedown', out);
    return () => document.removeEventListener('mousedown', out);
  }, []);
  return (
    <div className="groups" ref={box}>
      {GROUPS.map(([k, label, vals, name]) => (
        <details key={k} className="group">
          <summary>{label}{f[k].length > 0 && <em>{f[k].length}</em>}</summary>
          <div className="opts">
            {vals.map(v => (
              <button type="button" key={v} className="opt" aria-pressed={f[k].includes(v)} onClick={() => set(toggle(f, k, v))}>{name(v)}</button>
            ))}
          </div>
        </details>
      ))}
    </div>
  );
}

export function SortSelect({ f, set }: { f: Filters; set: Set }) {
  return (
    <label className="sort">
      <span>Sort</span>
      <select id="sort" value={f.sort} onChange={e => set({ ...f, sort: e.target.value as SortKey })}>
        {Object.entries(SORTS).map(([k, [l]]) => <option key={k} value={k}>{l}</option>)}
      </select>
    </label>
  );
}

export function Chips({ f, set, n }: { f: Filters; set: Set; n: number }) {
  const c = chips(f);
  return (
    <div className="chips" aria-live="polite">
      <span className="count"><b>{n.toLocaleString()}</b> {n === 1 ? 'problem' : 'problems'}</span>
      {c.map(ch => (
        <button type="button" className="chip" key={ch.label} onClick={() => set(ch.remove(f))} aria-label={`Remove filter ${ch.label}`}>
          {ch.label} <span aria-hidden="true">×</span>
        </button>
      ))}
      {c.length > 0 && <button type="button" className="clear" onClick={() => set({ ...EMPTY, sort: f.sort })}>Clear all</button>}
    </div>
  );
}

export function EmptyState({ f, set }: { f: Filters; set: Set }) {
  const p = PLATFORMS.find(x => x.id === f.platform);
  const toSubmit = () => { setPrefill({ title: f.q.trim(), platform: f.platform }); location.hash = 'submit'; };
  return (
    <div className="empty" role="status">
      <h3>We couldn't find that problem.</h3>
      {p?.soon
        ? <p>{p.name} is one of the five launch platforms, and its solutions are on the way. If you know the problem you want, submit it and it will be among the first.</p>
        : <p>It may not be in the library yet. Submit it and it will be reviewed and added, with your solution if you have one.</p>}
      <div className="cta-row">
        <button type="button" className="btn primary" onClick={toSubmit}>Submit your problem</button>
        <button type="button" className="btn ghost" onClick={() => set({ ...EMPTY })}>Show all problems</button>
      </div>
    </div>
  );
}
