import { useEffect, type RefObject } from 'react';
import { Chips, EmptyState, SortSelect } from '@site/components/Filters';
import PlatformIcon from '@site/components/PlatformIcon';
import { platformName } from '@site/data/site';
import type { Problem } from '@site/data/types';
import type { Filters } from '@site/lib/filters';
import Icon from './Icon';
import { shortcut } from './platform';

interface Props {
  problems: Problem[];
  current: Problem | undefined;
  filters: Filters;
  setFilters: (f: Filters) => void;
  onPick: (p: Problem) => void;
  onPalette: () => void;
  onSidebar: () => void;
  sidebarOpen: boolean;
  listRef: RefObject<HTMLDivElement>;
  searchRef: RefObject<HTMLInputElement>;
}

export default function ProblemList({ problems, current, filters, setFilters, onPick, onPalette, onSidebar, sidebarOpen, listRef, searchRef }: Props) {
  useEffect(() => {
    if (current) document.getElementById(`row-${current.id}`)?.scrollIntoView({ block: 'nearest' });
  }, [current]);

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
      <Chips f={filters} set={setFilters} n={problems.length} />
      {problems.length === 0 ? <EmptyState f={filters} set={setFilters} /> : (
        <div ref={listRef} className="rows" role="listbox" tabIndex={0} aria-label="Problems"
          aria-activedescendant={current && `row-${current.id}`}>
          {problems.map(p => (
            <div key={p.id} id={`row-${p.id}`} className="row-item" role="option" aria-selected={p === current} onClick={() => onPick(p)}>
              <PlatformIcon id={p.platform} />
              <span className="sr">{platformName(p.platform)}</span>
              <span className="row-title">{p.title}</span>
              <span className="row-num">{p.num ? `#${p.num}` : ''}</span>
              <span className="row-meta">
                <span className={'dot ' + p.diff.toLowerCase()} />{p.diff}<span className="row-topic">{p.topics.join(', ')}</span>
              </span>
              <span className="row-time">{p.time}</span>
            </div>
          ))}
        </div>
      )}
    </section>
  );
}
