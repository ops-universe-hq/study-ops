import type { ThemeMode } from '../lib/hooks';

export const THEMES: { id: ThemeMode; label: string; icon: JSX.Element }[] = [
  { id: 'light', label: 'Light', icon: <svg viewBox="0 0 20 20" aria-hidden="true"><circle cx="10" cy="10" r="4" /><path d="M10 1.5v2.5M10 16v2.5M1.5 10H4M16 10h2.5M4 4l1.8 1.8M14.2 14.2 16 16M4 16l1.8-1.8M14.2 5.8 16 4" /></svg> },
  { id: 'dark', label: 'Dark', icon: <svg viewBox="0 0 20 20" aria-hidden="true"><path d="M16.5 12.5A7 7 0 0 1 7.5 3.5a7 7 0 1 0 9 9Z" /></svg> },
  { id: 'system', label: 'System', icon: <svg viewBox="0 0 20 20" aria-hidden="true"><rect x="2.5" y="3.5" width="15" height="10" rx="1.5" /><path d="M7 17h6M10 13.5V17" /></svg> },
];

export default function ThemeToggle({ theme, setTheme }: { theme: ThemeMode; setTheme: (m: ThemeMode) => void }) {
  return (
    <div className="theme" role="radiogroup" aria-label="Colour theme" style={{ '--i': THEMES.findIndex(t => t.id === theme) } as React.CSSProperties}>
      {THEMES.map(t => (
        <button key={t.id} type="button" role="radio" aria-checked={theme === t.id} title={`${t.label} theme`} onClick={() => setTheme(t.id)}>
          {t.icon}<span className="sr">{t.label}</span>
        </button>
      ))}
    </div>
  );
}
