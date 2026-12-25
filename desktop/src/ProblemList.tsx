import { useEffect, useLayoutEffect, useState, type RefObject } from 'react';
import { Chips, EmptyState, SortSelect } from '@site/components/Filters';
import PlatformIcon from '@site/components/PlatformIcon';
import { platformName } from '@site/data/site';
import type { Problem } from '@site/data/types';
import { EMPTY, type Filters } from '@site/lib/filters';
import Icon from './Icon';
import { shortcut } from './platform';

/** Every row is this tall (`.row-item` in desktop.css), so only those near the visible part are drawn. */
const ROW = 54;
const SPARE = 8;

interface Props {
  problems: Problem[];
  current: Problem | undefined;
  filters: Filters;
  setFilters: (f: Filters) => void;
  savedIds: ReadonlySet<string>;
  savedOnly: boolean;
  /** Leaves the Saved view, keeping the filters. */
  onShowAll: () => void;
  onPick: (p: Problem) => void;
  onPalette: () => void;
  onSidebar: () => void;
  sidebarOpen: boolean;
  listRef: RefObject<HTMLDivElement>;
  searchRef: RefObject<HTMLInputElement>;
}

function NoSaved({ any, onClear, onShowAll }: { any: boolean; onClear: () => void; onShowAll: () => void }) {
  return (
    <div className="empty" role="status">
      <h3>{any ? 'No saved problems match' : 'Nothing saved yet'}</h3>
      <p>{any ? 'Your saved problems are hidden by the filters you have on.' : <>Press <kbd>S</kbd> on any problem to keep it here.</>}</p>
      <button type="button" className="btn ghost" onClick={any ? onClear : onShowAll}>{any ? 'Clear filters' : 'Show all problems'}</button>
    </div>
  );
}

export default function ProblemList({ problems, current, filters, setFilters, savedIds, savedOnly, onShowAll, onPick, onPalette, onSidebar, sidebarOpen, listRef, searchRef }: Props) {
  const [view, setView] = useState({ top: 0, height: 900 });
  const measure = () => {
    const el = listRef.current;
    if (el) setView(v => (v.top === el.scrollTop && v.height === el.clientHeight ? v : { top: el.scrollTop, height: el.clientHeight }));
  };
  const at = current ? problems.indexOf(current) : -1;
  // Before drawing, so the chosen row is always there for the keyboard and screen readers.
  useLayoutEffect(() => {
    const el = listRef.current;
    if (!el || at < 0) return;
    if (at * ROW < el.scrollTop) el.scrollTop = at * ROW;
    else if ((at + 1) * ROW > el.scrollTop + el.clientHeight) el.scrollTop = (at + 1) * ROW - el.clientHeight;
    measure();
  }, [at, problems]);
  useEffect(() => {
    addEventListener('resize', measure);
    return () => removeEventListener('resize', measure);
  }, []);
  const first = Math.max(0, Math.floor(view.top / ROW) - SPARE);
  const shown = problems.slice(first, Math.ceil((view.top + view.height) / ROW) + SPARE);

  return (
    <section className="list" aria-label="Problems">
      <div className="pane-head" data-tauri-drag-region>
        <button type="button" className="tool-btn" onClick={onSidebar} aria-expanded={sidebarOpen} aria-controls="sidebar"
          aria-label="Sidebar" title={`Show or hide the sidebar (${shortcut('B')})`}><Icon name="sidebar" /></button>
        <button type="button" className="jump" onClick={onPalette}><Icon name="search" /><span>Search or jump</span><kbd>{shortcut('K')}</kbd></button>
      </div>
      <div className="list-tools">
        <label className="list-filter">
          <span className="sr">Filter this list</span>
          <input ref={searchRef} type="search" placeholder="Filter this list" value={filters.q} autoComplete="off" spellCheck={false}
            onChange={e => setFilters({ ...filters, q: e.target.value })} />
          <kbd aria-hidden="true">/</kbd>
        </label>
        <SortSelect f={filters} set={setFilters} />
      </div>
      <div className="list-status">
        {savedOnly && <button type="button" className="chip" onClick={onShowAll} aria-label="Leave the Saved view">Saved <span aria-hidden="true">×</span></button>}
        <Chips f={filters} set={setFilters} n={problems.length} />
      </div>
      {problems.length === 0 ? (savedOnly ? <NoSaved any={savedIds.size > 0} onClear={() => setFilters(EMPTY)} onShowAll={onShowAll} /> : <EmptyState f={filters} set={setFilters} />) : (
        <div ref={listRef} className="rows" role="listbox" tabIndex={0} aria-label="Problems" onScroll={measure}
          aria-activedescendant={current && `row-${current.id}`}>
          <div role="presentation" style={{ height: problems.length * ROW, paddingTop: first * ROW }}>
          {shown.map((p, i) => (
            <div key={p.id} id={`row-${p.id}`} className="row-item" role="option" aria-selected={p === current} aria-posinset={first + i + 1} aria-setsize={problems.length} onClick={() => onPick(p)}>
              <PlatformIcon id={p.platform} />
              <span className="sr">{platformName(p.platform)}</span>
              <span className="row-title">{p.title}</span>
              <span className="row-num">{savedIds.has(p.id) && <><Icon name="bookmark" /><span className="sr">Saved</span></>}{p.num ? `#${p.num}` : ''}</span>
              <span className="row-meta">
                {p.diff && <span className="row-diff"><span className={'dot ' + p.diff.toLowerCase()} />{p.diff}</span>}<span className="row-topic">{p.topics.join(', ')}</span>
              </span>
              <span className="row-time">{p.time}</span>
            </div>
          ))}
          </div>
        </div>
      )}
    </section>
  );
}
