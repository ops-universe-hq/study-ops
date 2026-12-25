import Logo from '@site/components/Logo';
import PlatformIcon from '@site/components/PlatformIcon';
import ThemeToggle from '@site/components/ThemeToggle';
import { LANGS, PLATFORMS, TIME } from '@site/data/site';
import type { Lang } from '@site/data/types';
import { DIFFS, PATTERNS, TOPICS, toggle, type Filters, type ListKey } from '@site/lib/filters';
import type { ThemeMode } from '@site/lib/hooks';
import Icon from './Icon';
import { describe, useAppInfo } from './native';

const GROUPS: { key: ListKey; label: string; values: string[]; open?: boolean }[] = [
  { key: 'diff', label: 'Difficulty', values: DIFFS, open: true },
  { key: 'topics', label: 'Topic', values: TOPICS, open: true },
  { key: 'patterns', label: 'Pattern', values: PATTERNS },
  { key: 'langs', label: 'Language', values: Object.keys(LANGS) },
  { key: 'time', label: 'Time complexity', values: TIME },
];
export const filterName = (key: ListKey, value: string) => (key === 'langs' ? LANGS[value as Lang] : value);

interface Props {
  filters: Filters;
  setFilters: (f: Filters) => void;
  /** How many problems these filters would show in the current view. */
  count: (f: Filters) => number;
  savedOnly: boolean;
  setSavedOnly: (on: boolean) => void;
  savedCount: number;
  assistant: boolean;
  onAssistant: () => void;
  theme: ThemeMode;
  setTheme: (t: ThemeMode) => void;
  onHelp: () => void;
  onRefresh: () => void;
  refreshing: boolean;
}

export default function Sidebar({ filters: f, setFilters, count, savedOnly, setSavedOnly, savedCount, assistant, onAssistant, theme, setTheme, onHelp, onRefresh, refreshing }: Props) {
  const info = useAppInfo();
  return (
    <nav className="side" id="sidebar" aria-label="Library">
      <div className="side-head" data-tauri-drag-region />
      <div className="side-brand"><Logo /><span>study-ops</span></div>
      <div className="side-scroll">
        <button type="button" className="side-item" aria-pressed={savedOnly} onClick={() => setSavedOnly(!savedOnly)}>
          <Icon name="bookmark" /><span>Saved</span><em>{savedCount}</em>
        </button>
        <button type="button" className="side-item" aria-pressed={assistant} onClick={onAssistant}>
          <Icon name="spark" /><span>Assistant</span>
        </button>
        <h2 className="side-label">Platforms</h2>
        {[{ id: 'all' as const, name: 'All platforms', soon: false }, ...PLATFORMS].map(p => (
          <button key={p.id} type="button" className="side-item" aria-pressed={f.platform === p.id} disabled={p.soon}
            onClick={() => setFilters({ ...f, platform: p.id })}>
            <PlatformIcon id={p.id} /><span>{p.name}</span>
            <em>{p.soon ? 'Soon' : count({ ...f, platform: p.id })}</em>
          </button>
        ))}
        {GROUPS.map(g => (
          <details key={g.key} className="side-group" open={g.open}>
            <summary className="side-label">{g.label}{f[g.key].length > 0 && <b>{f[g.key].length}</b>}</summary>
            {g.values.map(v => {
              const on = f[g.key].includes(v);
              const n = count({ ...f, [g.key]: [v] });
              return (
                <button key={v} type="button" className={'side-item' + (!n && !on ? ' none' : '')} aria-pressed={on}
                  onClick={() => setFilters(toggle(f, g.key, v))}>
                  <span className="side-check">{on && <Icon name="check" />}</span><span>{filterName(g.key, v)}</span><em>{n}</em>
                </button>
              );
            })}
          </details>
        ))}
      </div>
      <div className="side-foot">
        <ThemeToggle theme={theme} setTheme={setTheme} />
        <button type="button" className="tool-btn side-refresh" onClick={onRefresh} aria-disabled={refreshing} title="Check for new solutions and updates" aria-label="Check for new solutions and updates"><Icon name="refresh" /></button>
        <button type="button" className="tool-btn" onClick={onHelp} title="Keyboard shortcuts" aria-label="Keyboard shortcuts"><Icon name="keyboard" /></button>
        {info && <small>{describe(info)}</small>}
      </div>
    </nav>
  );
}
