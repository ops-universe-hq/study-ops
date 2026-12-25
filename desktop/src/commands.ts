import { LANGS, PLATFORMS, TIME, platformName } from '@site/data/site';
import type { Problem } from '@site/data/types';
import { DIFFS, EMPTY, PATTERNS, TOPICS, toggle, type Filters, type ListKey } from '@site/lib/filters';
import type { ThemeMode } from '@site/lib/hooks';
import { findProblems, nameMatches } from '@site/lib/search';
import { to } from '@site/lib/url';
import { shortcut } from './platform';
import { filterName } from './Sidebar';
import { go } from './website';

export interface Command { id: string; label: string; note?: string; keys?: string; on?: boolean; run: () => void }
export interface Group { name: string; items: Command[] }

export interface Context {
  filters: Filters;
  setFilters: (f: Filters) => void;
  count: (f: Filters) => number;
  savedOnly: boolean;
  setSavedOnly: (on: boolean) => void;
  savedCount: number;
  isSaved: boolean;
  toggleSaved: () => void;
  assistant: boolean;
  toggleAssistant: () => void;
  showConnections: () => void;
  current: Problem | undefined;
  canCopy: boolean;
  theme: ThemeMode;
  setTheme: (t: ThemeMode) => void;
  open: (p: Problem) => void;
  copy: () => void;
  focusSearch: () => void;
  toggleSidebar: () => void;
  showHelp: () => void;
  refresh: () => void;
}

const FILTERS: [ListKey, string, string[]][] = [
  ['diff', 'Difficulty', DIFFS], ['topics', 'Topic', TOPICS], ['patterns', 'Pattern', PATTERNS],
  ['langs', 'Language', Object.keys(LANGS)], ['time', 'Time', TIME],
];
const MAX_PROBLEMS = 7;
const MAX_FILTERS = 6;

function actions(c: Context): Command[] {
  const themes: [ThemeMode, string][] = [['light', 'Use light theme'], ['dark', 'Use dark theme'], ['system', 'Match system theme']];
  const list: (Command | false | undefined)[] = [
    c.current && { id: 'assistant', label: c.assistant ? 'Show the solution' : 'Ask the assistant about this problem', keys: 'A', run: c.toggleAssistant },
    c.current && { id: 'save', label: c.isSaved ? 'Remove this problem from saved' : 'Save this problem', keys: 'S', run: c.toggleSaved },
    c.savedOnly
      ? { id: 'saved', label: 'Show all problems', run: () => c.setSavedOnly(false) }
      : { id: 'saved', label: 'Show saved problems', note: `${c.savedCount} saved`, run: () => c.setSavedOnly(true) },
    c.canCopy && { id: 'copy', label: 'Copy solution code', keys: 'C', run: c.copy },
    { id: 'search', label: 'Filter the list', keys: '/', run: c.focusSearch },
    (c.filters !== EMPTY || c.savedOnly) && { id: 'clear', label: 'Clear all filters', run: () => { c.setFilters(EMPTY); c.setSavedOnly(false); } },
    { id: 'sidebar', label: 'Show or hide the sidebar', keys: shortcut('B'), run: c.toggleSidebar },
    ...themes.map(([mode, label]) => ({ id: `theme-${mode}`, label, on: c.theme === mode, run: () => c.setTheme(mode) })),
    !!c.current?.url && { id: 'web', label: `Open this problem on ${platformName(c.current.platform)}`, note: 'Browser', run: () => location.assign(c.current!.url!) },
    { id: 'connections', label: 'Manage AI connections', run: c.showConnections },
    { id: 'refresh', label: 'Check for new solutions and updates', note: 'Online', run: c.refresh },
    { id: 'submit', label: 'Submit a problem', note: 'Browser', run: () => go(to('submit/')) },
    { id: 'help', label: 'Keyboard shortcuts', keys: '?', run: c.showHelp },
  ];
  return list.filter((x): x is Command => !!x);
}

function filters(c: Context): Command[] {
  const f = c.filters;
  const count = (next: Filters) => `${c.count(next)} problems`;
  return [
    ...PLATFORMS.filter(p => !p.soon).map(p => {
      const on = f.platform === p.id;
      return { id: `platform-${p.id}`, label: `Platform: ${p.name}`, on, note: count({ ...f, platform: p.id }), run: () => c.setFilters({ ...f, platform: on ? 'all' : p.id }) };
    }),
    ...FILTERS.flatMap(([key, name, values]) => values.map(v => ({
      id: `${key}-${v}`, label: `${name}: ${filterName(key, v)}`, on: f[key].includes(v),
      note: count({ ...f, [key]: [v] }), run: () => c.setFilters(toggle(f, key, v)),
    }))),
  ];
}

export function search(query: string, c: Context): Group[] {
  const q = query.trim();
  const problem = (p: Problem): Command =>
    ({ id: p.id, label: p.title, note: [`${platformName(p.platform)}${p.num ? ` #${p.num}` : ''}`, p.diff].filter(Boolean).join(' · '), run: () => c.open(p) });
  if (!q) return [{ name: 'Actions', items: actions(c) }];

  const { exact, close } = findProblems(q);
  const found = exact.length ? exact : close;
  const problems = found.slice(0, MAX_PROBLEMS).map(problem);
  if (exact.length > MAX_PROBLEMS)
    problems.push({ id: 'all-results', label: `Show all ${exact.length} in the list`, run: () => { c.setFilters({ ...EMPTY, q }); c.setSavedOnly(false); } });
  return [
    { name: exact.length || !close.length ? 'Problems' : 'Close matches', items: problems },
    { name: 'Actions', items: actions(c).filter(a => nameMatches(a.label, q)) },
    { name: 'Filters', items: filters(c).filter(a => nameMatches(a.label, q)).slice(0, MAX_FILTERS) },
  ].filter(g => g.items.length);
}
