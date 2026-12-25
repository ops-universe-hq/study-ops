import { useCallback, useEffect, useRef, useState } from 'react';
import { createPortal } from 'react-dom';
import { useInBrowser } from '../lib/hooks';
import type { Filters } from '../lib/filters';
import SearchResults, { useSearchHits } from './SearchResults';

// Header search: opens a quick-search panel (also on Ctrl+K or Cmd+K) across problems, topics and pages.
export default function GlobalSearch({ filters, setFilters }: { filters: Filters; setFilters: (f: Filters) => void }) {
  const [open, setOpen] = useState(false);
  const [q, setQ] = useState('');
  const [i, setI] = useState(0);
  const input = useRef<HTMLInputElement>(null);
  const isMac = useInBrowser() && /Mac|iPhone|iPad/.test(navigator.userAgent);

  useEffect(() => {
    const key = (e: KeyboardEvent) => {
      if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === 'k') { e.preventDefault(); setOpen(o => !o); }
      if (e.key === 'Escape') setOpen(false);
    };
    addEventListener('keydown', key);
    return () => removeEventListener('keydown', key);
  }, []);
  useEffect(() => { if (open) { setQ(''); setI(0); setTimeout(() => input.current?.focus(), 0); } }, [open]);

  const close = useCallback(() => setOpen(false), []);
  const { hits } = useSearchHits(q, { filters, setFilters, close, pages: true });

  const onKey = (e: React.KeyboardEvent) => {
    if (e.key === 'ArrowDown') { e.preventDefault(); setI(x => Math.min(x + 1, hits.length - 1)); }
    if (e.key === 'ArrowUp') { e.preventDefault(); setI(x => Math.max(x - 1, 0)); }
    if (e.key === 'Enter' && hits[i]) hits[i].go();
  };

  return (
    <>
      <button type="button" className="gsearch-btn" onClick={() => setOpen(true)} aria-haspopup="dialog" aria-label="Search">
        <svg viewBox="0 0 20 20" aria-hidden="true"><circle cx="9" cy="9" r="5.5" /><path d="m13.5 13.5 4 4" /></svg>
        <span>Search</span><kbd aria-hidden="true">{isMac ? '⌘K' : 'Ctrl K'}</kbd>
      </button>
      {/* In a portal: the header's blur would otherwise trap this full-screen layer inside the header. */}
      {open && createPortal(
        <div className="gsearch-back" onMouseDown={e => { if (e.target === e.currentTarget) setOpen(false); }}>
          <div className="gsearch" role="dialog" aria-modal="true" aria-label="Search study-ops">
            <input ref={input} id="global-q" type="search" value={q} placeholder="Search problems, topics and pages"
              onChange={e => { setQ(e.target.value); setI(0); }} onKeyDown={onKey}
              role="combobox" aria-expanded="true" aria-controls="gsearch-list" aria-activedescendant={hits[i] ? `gsearch-list-${i}` : undefined} />
            <SearchResults id="gsearch-list" hits={hits} active={i} setActive={setI} />
            <p className="gsearch-help"><span>↑ ↓ to move</span><span>Enter to open</span><span>Esc to close</span></p>
          </div>
        </div>,
        document.body,
      )}
    </>
  );
}
