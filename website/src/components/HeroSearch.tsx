import { useCallback, useEffect, useState } from 'react';
import { EMPTY, type Filters } from '../lib/filters';
import { revealResults } from '../lib/reveal';
import SearchResults, { showSolutions, useSearchHits } from './SearchResults';

const EXAMPLES = ['Two Sum', 'sliding window', 'binary search on answer', 'linked list', 'Trapping Rain Water'];
const QUICK: { label: string; key: 'topics' | 'patterns'; value: string }[] = [
  { label: 'DP', key: 'topics', value: 'Dynamic programming' },
  { label: 'Graphs', key: 'topics', value: 'Graph' },
  { label: 'Arrays', key: 'topics', value: 'Arrays' },
  { label: 'Two pointers', key: 'patterns', value: 'Two pointers' },
  { label: 'Trees', key: 'topics', value: 'Trees' },
];

// The big search box on the home page: live results as you type, and quick filters underneath.
export default function HeroSearch({ f, set }: { f: Filters; set: (f: Filters) => void }) {
  const [open, setOpen] = useState(false);
  const [picked, setPicked] = useState<number | null>(null); // null until the visitor moves through the list
  const [ex, setEx] = useState(0);
  const close = useCallback(() => setOpen(false), []);
  const { hits, count } = useSearchHits(f.q, { filters: f, setFilters: set, close });
  const show = open && f.q.trim() !== '';
  // With no match, the submit row is ready to go; otherwise Enter opens the full list.
  const active = picked ?? (count ? -1 : 0);

  useEffect(() => {
    if (f.q || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
    const t = setInterval(() => setEx(n => (n + 1) % EXAMPLES.length), 2800);
    return () => clearInterval(t);
  }, [f.q]);

  const onKey = (e: React.KeyboardEvent) => {
    if (e.nativeEvent.isComposing || !f.q.trim()) return;
    if (e.key === 'Escape' && show) { e.preventDefault(); close(); }
    else if (e.key === 'ArrowDown' || e.key === 'ArrowUp') {
      e.preventDefault();
      if (!show) { setOpen(true); return; }
      const step = e.key === 'ArrowDown' ? 1 : -1;
      setPicked(active < 0 ? (step > 0 ? 0 : hits.length - 1) : (active + step + hits.length) % hits.length);
    } else if (e.key === 'Enter') {
      e.preventDefault();
      if (show && hits[active]) hits[active].go();
      else { close(); set({ ...EMPTY, sort: f.sort, q: f.q }); showSolutions(); }
    }
  };
  const quick = (q: (typeof QUICK)[number]) => {
    // Always applies and goes to the results, also when it is already on; the sidebar takes it off.
    set({ ...EMPTY, platform: f.platform, sort: f.sort, [q.key]: [q.value] });
    revealResults(q.key, q.value);
  };

  return (
    <div className="hero-search">
      <div className="hs-box" onBlur={e => { if (!e.currentTarget.contains(e.relatedTarget)) close(); }}>
        <svg className="hs-icon" viewBox="0 0 20 20" aria-hidden="true"><circle cx="9" cy="9" r="5.5" /><path d="m13.5 13.5 4 4" /></svg>
        <label className="sr" htmlFor="hero-q">Search problems by name, number or pattern</label>
        <input id="hero-q" type="search" autoComplete="off" value={f.q}
          onChange={e => { set({ ...f, q: e.target.value }); setPicked(null); setOpen(true); }}
          onFocus={() => setOpen(true)} onClick={() => setOpen(true)} onKeyDown={onKey}
          role="combobox" aria-expanded={show} aria-controls="hero-hits" aria-autocomplete="list" aria-activedescendant={show && hits[active] ? `hero-hits-${active}` : undefined} />
        {!f.q && <span className="hs-hint" aria-hidden="true">Try <span key={ex}>“{EXAMPLES[ex]}”</span></span>}
        {show && (
          <div className="hs-drop">
            {!count && <p className="hs-none">Nothing matches “{f.q.trim()}” yet. Know the problem? Submit it.</p>}
            <SearchResults id="hero-hits" hits={hits} active={active} setActive={setPicked} />
            <p className="gsearch-help"><span>↑ ↓ to move</span><span>Enter to open</span><span>Esc to close</span></p>
          </div>
        )}
        <span className="sr" role="status">{show ? (count ? `${count} ${count === 1 ? 'result' : 'results'}` : 'No matches. You can submit this problem.') : ''}</span>
      </div>
      <div className="hs-quick" role="group" aria-label="Popular patterns">
        <span>Popular:</span>
        {QUICK.map(q => <button type="button" key={q.label} aria-pressed={f[q.key].includes(q.value)} onClick={() => quick(q)}>{q.label}</button>)}
      </div>
    </div>
  );
}
