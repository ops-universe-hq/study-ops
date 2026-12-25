import { useEffect, useState } from 'react';
import GlobalSearch from './GlobalSearch';
import Logo from './Logo';
import ThemeToggle from './ThemeToggle';
import { REPO } from '../data/site';
import { to } from '../lib/url';
import type { Filters } from '../lib/filters';
import type { ThemeMode } from '../lib/hooks';

interface Props {
  view: string;
  theme: ThemeMode;
  setTheme: (m: ThemeMode) => void;
  filters: Filters;
  setFilters: (f: Filters) => void;
}

const LINKS = [
  { href: to('#solutions'), label: 'Solutions', view: 'home' },
  { href: to('downloads/'), label: 'Downloads', view: 'downloads' },
  { href: to('pricing/'), label: 'Pricing', view: 'pricing' },
  { href: to('contact/'), label: 'Contact', view: 'contact' },
];

// A floating, translucent header that stays pinned, tightens once the page scrolls,
// and folds the links into a menu on small screens.
export default function Header({ view, theme, setTheme, filters, setFilters }: Props) {
  const [scrolled, setScrolled] = useState(false);
  const [menu, setMenu] = useState(false);
  useEffect(() => {
    const on = () => setScrolled(window.scrollY > 8);
    on();
    addEventListener('scroll', on, { passive: true });
    return () => removeEventListener('scroll', on);
  }, []);
  useEffect(() => { setMenu(false); }, [view]);
  useEffect(() => {
    const esc = (e: KeyboardEvent) => { if (e.key === 'Escape') setMenu(false); };
    addEventListener('keydown', esc);
    return () => removeEventListener('keydown', esc);
  }, []);
  const links = LINKS.map(l => (
    <a key={l.href} href={l.href} aria-current={view === l.view && l.view !== 'home' ? 'page' : undefined} onClick={() => setMenu(false)}>{l.label}</a>
  ));
  return (
    <header className={'site-header' + (scrolled ? ' scrolled' : '')}>
      <div className="bar">
        <a className="logo" href={to()} aria-label="study-ops home"><Logo /><span>study-ops</span></a>
        <nav className="nav-links" aria-label="Main">{links}</nav>
        <div className="actions">
          <GlobalSearch filters={filters} setFilters={setFilters} />
          <ThemeToggle theme={theme} setTheme={setTheme} />
          <a className="icon-btn gh" href={REPO} aria-label="study-ops on GitHub" title="study-ops on GitHub">
            <svg viewBox="0 0 16 16" aria-hidden="true"><path d="M8 0C3.58 0 0 3.58 0 8c0 3.54 2.29 6.53 5.47 7.59.4.07.55-.17.55-.38v-1.33c-2.23.48-2.7-1.07-2.7-1.07-.36-.92-.89-1.17-.89-1.17-.73-.5.06-.49.06-.49.8.06 1.23.83 1.23.83.72 1.22 1.87.87 2.33.66.07-.52.28-.87.5-1.07-1.78-.2-3.65-.89-3.65-3.95 0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82a7.6 7.6 0 0 1 4 0c1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.27.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 1.48v2.2c0 .21.15.46.55.38A8 8 0 0 0 16 8c0-4.42-3.58-8-8-8Z" /></svg>
          </a>
          <button type="button" className="menu-btn" aria-expanded={menu} aria-controls="mobile-menu" aria-label={menu ? 'Close menu' : 'Open menu'} onClick={() => setMenu(!menu)}>
            <svg viewBox="0 0 20 20" aria-hidden="true">{menu ? <path d="M5 5l10 10M15 5 5 15" /> : <path d="M3 6h14M3 10h14M3 14h14" />}</svg>
          </button>
        </div>
      </div>
      {menu && <nav id="mobile-menu" className="mobile-menu" aria-label="Main">{links}</nav>}
    </header>
  );
}
