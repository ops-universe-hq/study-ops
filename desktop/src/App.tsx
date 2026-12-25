import { useEffect, useMemo, useRef, useState } from 'react';
import { flushSync } from 'react-dom';
import type { Problem } from '@site/data/types';
import { EMPTY, applyFilters, countFiltered, type Filters } from '@site/lib/filters';
import { useTheme } from '@site/lib/hooks';
import type { Context } from './commands';
import Connections from './Connections';
import { checkForNew } from './library';
import Notice, { type Message } from './Notice';
import Palette from './Palette';
import { hasMod, isMac, shortcut } from './platform';
import ProblemList from './ProblemList';
import Reader, { hasSolution } from './Reader';
import Shortcuts from './Shortcuts';
import Sidebar from './Sidebar';
import { useAssistant } from './useAssistant';
import { useSaved } from './useSaved';
import { useMedia } from './useMedia';
import { useWebsiteLinks } from './website';

type Sheet = 'palette' | 'help' | 'connections' | null;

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
  const askInput = useRef<HTMLTextAreaElement>(null);

  const [assistant, setAssistant] = useState(false);
  const ai = useAssistant(assistant || sheet === 'connections');

  const [savedOnly, setSavedOnly] = useState(false);
  const [message, setMessage] = useState<Message | null>(null);
  const [refreshing, setRefreshing] = useState(false);
  const refresh = async () => {
    if (refreshing) return;
    setRefreshing(true);
    setMessage({ text: 'Checking for new solutions and updates…' });
    setMessage(await checkForNew(setMessage));
    setRefreshing(false);
  };
  const [savedIds, setSaved] = useSaved(text => setMessage({ text }));
  const find = (f: Filters) => applyFilters(f).filter(p => !savedOnly || savedIds.has(p.id));
  // The sidebar shows one count per filter, so each is worked out once, not on every key press.
  const count = useMemo(() => {
    const known = new Map<string, number>();
    return (f: Filters) => {
      const key = JSON.stringify({ ...f, sort: 0 });
      const n = known.get(key) ?? (savedOnly ? find(f).length : countFiltered(f));
      known.set(key, n);
      return n;
    };
  }, [savedOnly, savedIds]);
  const savedCount = useMemo(() => applyFilters(EMPTY).filter(p => savedIds.has(p.id)).length, [savedIds]);
  const problems = useMemo(() => find(filters), [filters, savedOnly, savedIds]);
  const current = problems.find(p => p.id === picked?.id) ?? problems[0];

  const showReader = () => { flushSync(() => setPane('reader')); (askInput.current ?? reader.current)?.focus(); };
  const showList = () => { flushSync(() => setPane('list')); (list.current ?? search.current)?.focus(); };
  const focusSearch = () => { flushSync(() => setPane('list')); search.current?.focus(); search.current?.select(); };
  const toggleSidebar = () => setSidebar(s => !s);
  const pick = (p: Problem) => { setPicked({ id: p.id, animate: true }); setPane('reader'); };
  const open = (p: Problem) => {
    flushSync(() => {
      if (!problems.includes(p)) { setFilters(EMPTY); setSavedOnly(false); } // it is hidden by the current view
      setPicked({ id: p.id, animate: true });
    });
    showReader();
  };
  const moveTo = (i: number) => {
    const p = problems[Math.max(0, Math.min(problems.length - 1, i))];
    if (p) setPicked({ id: p.id, animate: false });
  };
  const toggleSaved = () => {
    if (!current) return;
    const { id, title } = current;
    const save = !savedIds.has(id);
    if (!save && savedOnly) {
      // It is about to leave this list, so move to its neighbour and offer a way back.
      const at = problems.indexOf(current);
      const next = problems[at + 1] ?? problems[at - 1];
      const hadFocus = !!list.current?.contains(document.activeElement);
      flushSync(() => { setPicked(next ? { id: next.id, animate: false } : null); setSaved(id, false); });
      if (!next && hadFocus) search.current?.focus(); // the list itself is gone
      setMessage({ text: `Removed “${title}” from saved.`, undo: () => { setSaved(id, true); setPicked({ id, animate: false }); } });
    } else {
      setSaved(id, save);
      setMessage(null);
    }
  };
  const toggleAssistant = () => {
    if (!current && !assistant) return;
    flushSync(() => setAssistant(a => !a));
    showReader();
  };
  // The first look for an AI takes a moment, and the box to type in appears after it.
  const canType = assistant && !!ai.licence && (ai.licence.state !== 'active' || !!ai.provider);
  useEffect(() => { if (canType && !document.activeElement?.closest('input, dialog')) askInput.current?.focus(); }, [canType]);
  // The code block is the website's own component, so the keys press its buttons.
  const pressCode = (selector: string, i = 0) => reader.current?.querySelectorAll<HTMLButtonElement>(`.code ${selector}`)[i]?.click();
  const copy = () => pressCode('.copy');

  const onKey = (e: KeyboardEvent) => {
    if (sheet || e.isComposing || e.defaultPrevented) return;
    const key = e.key.length === 1 ? e.key.toLowerCase() : e.key;
    if (hasMod(e) && !e.shiftKey && !e.altKey) {
      if (key === 'z') {
        // While typing, this belongs to the text field.
        if (!message?.undo || (e.target as HTMLElement).closest('input, textarea')) return;
        e.preventDefault();
        message.undo();
        setMessage(null);
        return;
      }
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
    if (target === askInput.current && key === 'Escape') { handle(showList); return; }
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
    else if (key === 'a' && !e.repeat) handle(toggleAssistant);
    else if (key === 'c') copy();
    else if (key === 's' && !e.repeat) handle(toggleSaved);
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
    filters, setFilters, count, savedOnly, setSavedOnly, savedCount, toggleSaved, current,
    assistant, toggleAssistant, showConnections: () => setSheet('connections'),
    isSaved: !!current && savedIds.has(current.id),
    theme, setTheme, open, copy, focusSearch, toggleSidebar,
    canCopy: !assistant && hasSolution(current), showHelp: () => setSheet('help'), refresh,
  };

  return (
    <div className="app" data-os={isMac ? 'mac' : 'windows'} data-sidebar={sidebar ? 'open' : 'closed'} data-pane={pane}>
      <Sidebar filters={filters} setFilters={setFilters} count={count} savedOnly={savedOnly} setSavedOnly={setSavedOnly} savedCount={savedCount}
        assistant={assistant} onAssistant={toggleAssistant} theme={theme} setTheme={setTheme} onHelp={() => setSheet('help')} onRefresh={refresh} refreshing={refreshing} />
      {narrow && sidebar && <div className="side-scrim" onClick={() => setSidebar(false)} />}
      <ProblemList problems={problems} current={current} filters={filters} setFilters={setFilters}
        savedIds={savedIds} savedOnly={savedOnly} onShowAll={() => setSavedOnly(false)} onPick={pick}
        onPalette={() => setSheet('palette')} onSidebar={toggleSidebar} sidebarOpen={sidebar} listRef={list} searchRef={search} />
      <Reader problem={current} animate={picked?.animate ?? false} saved={!!current && savedIds.has(current.id)} onSave={toggleSaved} onPick={open} onBack={showList} readerRef={reader}
        assistant={assistant} onAssistant={toggleAssistant} onConnect={() => setSheet('connections')} ai={ai} askRef={askInput} />
      <footer className="hints" aria-hidden="true">
        <span><kbd>↑</kbd><kbd>↓</kbd> Move</span>
        <span><kbd>↵</kbd> Read</span>
        <span><kbd>Esc</kbd> Back to list</span>
        <span><kbd>S</kbd> Save</span>
        <span><kbd>A</kbd> {assistant ? 'Solution' : 'Ask'}</span>
        {!assistant && hasSolution(current) && <><span><kbd>1</kbd>–<kbd>4</kbd> Language</span><span><kbd>C</kbd> Copy code</span></>}
        <span className="hints-end"><kbd>{shortcut('K')}</kbd> Everything else</span>
      </footer>
      <Notice message={message} onDone={() => setMessage(null)} />
      <Palette open={sheet === 'palette'} onClose={() => setSheet(s => (s === 'palette' ? null : s))} context={context} />
      <Connections open={sheet === 'connections'} onClose={() => setSheet(s => (s === 'connections' ? null : s))} ai={ai} />
      <Shortcuts open={sheet === 'help'} onClose={() => setSheet(s => (s === 'help' ? null : s))} />
    </div>
  );
}
