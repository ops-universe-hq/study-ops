import { useEffect, useState } from 'react';
import { PROBLEMS } from '../data/problems';
import type { Problem } from '../data/types';

// Hash routes: #downloads, #pricing, #contact and #p-<id> are pages; any other hash is a spot on the home page.
const VIEWS = ['downloads', 'pricing', 'contact', 'submit'] as const;
export type Route =
  | { view: 'home'; anchor: string }
  | { view: (typeof VIEWS)[number] }
  | { view: 'problem'; problem: Problem | null };

export function useRoute(): Route {
  const [h, setH] = useState(() => location.hash.slice(1));
  useEffect(() => {
    const on = () => {
      const n = location.hash.slice(1);
      setH(n);
      if (!n || n.startsWith('p-') || (VIEWS as readonly string[]).includes(n)) window.scrollTo(0, 0);
      else setTimeout(() => document.getElementById(n)?.scrollIntoView(), 0);
    };
    addEventListener('hashchange', on);
    return () => removeEventListener('hashchange', on);
  }, []);
  if (h.startsWith('p-')) return { view: 'problem', problem: PROBLEMS.find(p => p.id === h) ?? null };
  if ((VIEWS as readonly string[]).includes(h)) return { view: h as (typeof VIEWS)[number] };
  if (h === 'faq') return { view: 'pricing' }; // the questions sit on the pricing page
  return { view: 'home', anchor: h };
}

export type ThemeMode = 'light' | 'dark' | 'system';
const store = {
  get: (): ThemeMode => { try { return (localStorage.getItem('so-theme') as ThemeMode) || 'system'; } catch { return 'system'; } },
  set: (m: ThemeMode) => { try { localStorage.setItem('so-theme', m); } catch { /* storage unavailable */ } },
};
// Light, dark, or follow the operating system; the resolved colours go on <html data-mode>.
export function useTheme(): [ThemeMode, (m: ThemeMode) => void] {
  const [mode, setMode] = useState<ThemeMode>(store.get);
  useEffect(() => {
    const mq = matchMedia('(prefers-color-scheme: dark)');
    const apply = () => {
      const dark = mode === 'dark' || (mode === 'system' && mq.matches);
      document.documentElement.dataset.mode = dark ? 'dark' : 'light';
    };
    apply();
    store.set(mode);
    mq.addEventListener('change', apply);
    return () => mq.removeEventListener('change', apply);
  }, [mode]);
  return [mode, setMode];
}

type UAData = { platform?: string; getHighEntropyValues?: (h: string[]) => Promise<{ architecture?: string }> };
// Which desktop build to offer first. Apple silicon vs Intel is only knowable in Chromium browsers.
export function useOS() {
  const uad = (navigator as Navigator & { userAgentData?: UAData }).userAgentData;
  const ua = navigator.userAgent, plat = uad?.platform || navigator.platform || '';
  const os = /mac/i.test(plat) || (/Mac OS X/.test(ua) && !/iPhone|iPad/.test(ua)) ? 'mac'
    : /win/i.test(plat) || /Windows/.test(ua) ? 'windows'
    : /iPhone|iPad|Android/.test(ua) ? 'mobile'
    : /linux/i.test(plat) ? 'linux' : 'other';
  const [arch, setArch] = useState<'arm' | 'intel' | null>(null);
  useEffect(() => {
    uad?.getHighEntropyValues?.(['architecture']).then(
      v => setArch(v.architecture === 'arm' ? 'arm' : v.architecture === 'x86' ? 'intel' : null),
      () => {},
    );
  }, []);
  return { os, arch };
}
export const browserName = () => (/Firefox\//.test(navigator.userAgent) ? 'firefox' : /Chrome\//.test(navigator.userAgent) ? 'chrome' : null);

export function copyText(text: string, done: () => void) {
  navigator.clipboard?.writeText(text).then(done, () => {});
}
