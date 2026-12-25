import { useEffect, useMemo, useRef, useState } from 'react';
import { flushSync } from 'react-dom';
import type { Problem } from '@site/data/types';
import { EMPTY, applyFilters, type Filters } from '@site/lib/filters';
import { useTheme } from '@site/lib/hooks';
import type { Context } from './commands';
import Palette from './Palette';
import { hasMod, isMac, shortcut } from './platform';
import ProblemList from './ProblemList';
import Reader, { hasSolution } from './Reader';
import Shortcuts from './Shortcuts';
import Sidebar from './Sidebar';
import { useMedia } from './useMedia';
import { useWebsiteLinks } from './website';

type Sheet = 'palette' | 'help' | null;

export default function App() {
  const [theme, setTheme] = useTheme();
  const [filters, setFilters] = useState<Filters>(EMPTY);
  const [picked, setPicked] = useState<{ id: string; animate: boolean } | null>(null);
  const [pane, setPane] = useState<'list' | 'reader'>('list'); // which one shows when only one fits
  const [sheet, setSheet] = useState<Sheet>(null);
  const narrow = useMedia('(max-width: 1000px)'); // same width as desktop.css: the sidebar floats over the list
  const [sidebar, setSidebar] = useState(!narrow);
  useEffect(() => setSidebar(!narrow), [narrow]);
  useWebsiteLinks();

  const list = useRef<HTMLDivElement>(null);
  const search = useRef<HTMLInputElement>(null);
  const reader = useRef<HTMLElement>(null);

  const problems = useMemo(() => applyFilters(filters), [filters]);
  const current = problems.find(p => p.id === picked?.id) ?? problems[0];

  const showReader = () => { flushSync(() => setPane('reader')); reader.current?.focus(); };
  const showList = () => { flushSync(() => setPane('list')); (list.current ?? search.current)?.focus(); };
  const focusSearch = () => { flushSync(() => setPane('list')); search.current?.focus(); search.current?.select(); };
  const toggleSidebar = () => setSidebar(s => !s);
  const pick = (p: Problem) => { setPicked({ id: p.id, animate: true }); setPane('reader'); };
  const open = (p: Problem) => {
    flushSync(() => {
      if (!problems.includes(p)) setFilters(EMPTY); // it is hidden by the current filters
      setPicked({ id: p.id, animate: true });
    });
    showReader();
  };
  const moveTo = (i: number) => {
    const p = problems[Math.max(0, Math.min(problems.length - 1, i))];
    if (p) setPicked({ id: p.id, animate: false });
  };
  // The code block is the website's own component, so the keys press its buttons.
  const pressCode = (selector: string, i = 0) => reader.current?.querySelectorAll<HTMLButtonElement>(`.code ${selector}`)[i]?.click();
  const copy = () => pressCode('.copy');

  const onKey = (e: KeyboardEvent) => {
    if (sheet || e.isComposing || e.defaultPrevented) return;
    const key = e.key.length === 1 ? e.key.toLowerCase() : e.key;
    if (hasMod(e) && !e.shiftKey && !e.altKey) {
      const run = { k: () => setSheet('palette'), b: toggleSidebar, f: focusSearch }[key];
      if (run) { e.preventDefault(); run(); }
      return;
    }
    if (e.metaKey || e.ctrlKey || e.altKey) return;

    const target = e.target as HTMLElement;
    const at = current ? problems.indexOf(current) : 0;
    const handle = (run: () => void) => { e.preventDefault(); run(); };

    if (target === search.current) {
      if (key === 'ArrowDown') handle(() => moveTo(at + 1));
      else if (key === 'ArrowUp') handle(() => moveTo(at - 1));
      else if (key === 'Enter' && current) handle(showReader);
      else if (key === 'Escape') handle(() => (filters.q ? setFilters({ ...filters, q: '' }) : showList()));
      return;
    }
    if (target.closest('input, textarea, select')) return;

    const inReader = !!reader.current?.contains(target);
    const onControl = !!target.closest('button, a, summary');
    if (key === 'Escape') {
      if (narrow && sidebar) handle(() => setSidebar(false));
      else handle(showList);
    }
    else if (key === 'j') handle(() => moveTo(at + 1));
    else if (key === 'k') handle(() => moveTo(at - 1));
    else if (key === '/') handle(focusSearch);
    else if (key === '?') handle(() => setSheet('help'));
    else if (key === 'c') copy();
    else if (/^[1-4]$/.test(key)) pressCode('[role="tab"]', Number(key) - 1);
    else if (inReader) return; // arrows, Home and End scroll the reader
    else if (key === 'ArrowDown') handle(() => moveTo(at + 1));
    else if (key === 'ArrowUp') handle(() => moveTo(at - 1));
    else if (key === 'Home') handle(() => moveTo(0));
    else if (key === 'End') handle(() => moveTo(problems.length - 1));
    else if (key === 'Enter' && !onControl && current) handle(showReader);
  };
  const latest = useRef(onKey);
  latest.current = onKey;
  useEffect(() => {
    const on = (e: KeyboardEvent) => latest.current(e);
    addEventListener('keydown', on);
    list.current?.focus({ preventScroll: true });
    return () => removeEventListener('keydown', on);
  }, []);

  const context: Context = {
    filters, setFilters, current, theme, setTheme, open, copy, focusSearch, toggleSidebar,
    canCopy: hasSolution(current), showHelp: () => setSheet('help'),
  };

  return (
    <div className="app" data-os={isMac ? 'mac' : 'windows'} data-sidebar={sidebar ? 'open' : 'closed'} data-pane={pane}>
      <Sidebar filters={filters} setFilters={setFilters} theme={theme} setTheme={setTheme} onHelp={() => setSheet('help')} />
      {narrow && sidebar && <div className="side-scrim" onClick={() => setSidebar(false)} />}
      <ProblemList problems={problems} current={current} filters={filters} setFilters={setFilters} onPick={pick}
        onPalette={() => setSheet('palette')} onSidebar={toggleSidebar} sidebarOpen={sidebar} listRef={list} searchRef={search} />
      <Reader problem={current} animate={picked?.animate ?? false} onPick={open} onBack={showList} readerRef={reader} />
      <footer className="hints" aria-hidden="true">
        <span><kbd>↑</kbd><kbd>↓</kbd> Move</span>
        <span><kbd>↵</kbd> Read</span>
        <span><kbd>Esc</kbd> Back to list</span>
        {hasSolution(current) && <><span><kbd>1</kbd>–<kbd>4</kbd> Language</span><span><kbd>C</kbd> Copy code</span></>}
        <span className="hints-end"><kbd>{shortcut('K')}</kbd> Everything else</span>
      </footer>
      <Palette open={sheet === 'palette'} onClose={() => setSheet(s => (s === 'palette' ? null : s))} context={context} />
      <Shortcuts open={sheet === 'help'} onClose={() => setSheet(s => (s === 'help' ? null : s))} />
    </div>
  );
}
