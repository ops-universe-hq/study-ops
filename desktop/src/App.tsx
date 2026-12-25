import { useEffect, useState } from 'react';
import Explorer from '@site/components/Explorer';
import Logo from '@site/components/Logo';
import ThemeToggle from '@site/components/ThemeToggle';
import { EMPTY, type Filters } from '@site/lib/filters';
import { useRoute, useTheme } from '@site/lib/hooks';
import ProblemPage from '@site/pages/ProblemPage';
import { describe, useAppInfo } from './native';
import { useWebsiteLinks } from './website';

export default function App() {
  const route = useRoute();
  const [theme, setTheme] = useTheme();
  const [filters, setFilters] = useState<Filters>(EMPTY);
  const info = useAppInfo();
  useWebsiteLinks();

  // Cmd+K or Ctrl+K jumps to the library search, from any page.
  useEffect(() => {
    const on = (e: KeyboardEvent) => {
      if (!(e.metaKey || e.ctrlKey) || e.key.toLowerCase() !== 'k') return;
      e.preventDefault();
      if (!document.getElementById('q')) location.hash = 'solutions';
      setTimeout(() => document.getElementById('q')?.focus(), 50);
    };
    addEventListener('keydown', on);
    return () => removeEventListener('keydown', on);
  }, []);

  return (
    <>
      <header className="titlebar" data-os={info?.os} data-tauri-drag-region>
        <a className="titlebar-home" href="#solutions"><Logo /><span>study-ops</span></a>
        <ThemeToggle theme={theme} setTheme={setTheme} />
      </header>
      {route.view === 'problem'
        ? <ProblemPage problem={route.problem} />
        : (
          <main className="band library">
            <div className="wrap">
              <h1>Solutions</h1>
              <Explorer f={filters} set={setFilters} />
            </div>
          </main>
        )}
      {info && <footer className="wrap about">{describe(info)}</footer>}
    </>
  );
}
