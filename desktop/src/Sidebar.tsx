import Logo from '@site/components/Logo';
import PlatformIcon from '@site/components/PlatformIcon';
import ThemeToggle from '@site/components/ThemeToggle';
import { LANGS, PLATFORMS, TIME } from '@site/data/site';
import type { Lang } from '@site/data/types';
import { DIFFS, PATTERNS, TOPICS, applyFilters, toggle, type Filters, type ListKey } from '@site/lib/filters';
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
  theme: ThemeMode;
  setTheme: (t: ThemeMode) => void;
  onHelp: () => void;
}

export default function Sidebar({ filters: f, setFilters, theme, setTheme, onHelp }: Props) {
  const info = useAppInfo();
  return (
    <nav className="side" id="sidebar" aria-label="Library">
      <div className="side-head" data-tauri-drag-region />
      <div className="side-brand"><Logo /><span>study-ops</span></div>
      <div className="side-scroll">
        <h2 className="side-label">Platforms</h2>
        {[{ id: 'all' as const, name: 'All platforms', soon: false }, ...PLATFORMS].map(p => (
          <button key={p.id} type="button" className="side-item" aria-pressed={f.platform === p.id} disabled={p.soon}
            onClick={() => setFilters({ ...f, platform: p.id })}>
            <PlatformIcon id={p.id} /><span>{p.name}</span>
            <em>{p.soon ? 'Soon' : applyFilters({ ...f, platform: p.id }).length}</em>
          </button>
        ))}
        {GROUPS.map(g => (
          <details key={g.key} className="side-group" open={g.open}>
            <summary className="side-label">{g.label}{f[g.key].length > 0 && <b>{f[g.key].length}</b>}</summary>
            {g.values.map(v => {
              const on = f[g.key].includes(v);
              const n = applyFilters({ ...f, [g.key]: [v] }).length;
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
        <button type="button" className="tool-btn" onClick={onHelp} title="Keyboard shortcuts" aria-label="Keyboard shortcuts"><Icon name="keyboard" /></button>
        {info && <small>{describe(info)}</small>}
      </div>
    </nav>
  );
}
