import { useEffect, useRef, useState } from 'react';
import { PROBLEMS } from '../data/problems';
import type { Problem } from '../data/types';

// Hash routes: #downloads, #pricing, #contact and #p-<id> are pages; any other hash is a spot on the home page.
const VIEWS = ['downloads', 'pricing', 'contact', 'submit', 'thanks', 'terms', 'privacy', 'refunds'] as const;
export type Route =
  | { view: 'home'; anchor: string }
  | { view: (typeof VIEWS)[number] }
  | { view: 'problem'; problem: Problem | null };

const isPage = (h: string) => !h || h.startsWith('p-') || (VIEWS as readonly string[]).includes(h);

export function useRoute(): Route {
  const [h, setH] = useState(() => location.hash.slice(1));
  // The browser looks for #solutions before React has drawn it, so go to the spot once the page has
  // loaded and its fonts have settled the layout. On a refresh or Back, a restored position wins.
  useEffect(() => {
    const first = location.hash.slice(1);
    const spot = isPage(first) ? null : document.getElementById(first);
    if (!spot) return;
    const go = () => spot.scrollIntoView({ behavior: 'instant' });
    const nav = performance.getEntriesByType('navigation')[0] as PerformanceNavigationTiming | undefined;
    const fresh = !nav || nav.type === 'navigate';
    if (fresh) go();
    let live = true;
    const stop = () => { live = false; };
    const moves = ['wheel', 'touchstart', 'pointerdown', 'keydown'];
    moves.forEach(m => addEventListener(m, stop, { once: true, passive: true }));
    const loaded = new Promise<void>(r => (document.readyState === 'complete' ? r() : addEventListener('load', () => r(), { once: true })));
    Promise.all([loaded, document.fonts.ready]).then(() => setTimeout(() => {
      if (live && (fresh || scrollY === 0)) go();
      stop();
    }, 50));
    return () => { stop(); moves.forEach(m => removeEventListener(m, stop)); };
  }, []);
  useEffect(() => {
    const on = () => {
      const n = location.hash.slice(1);
      setH(n);
      if (isPage(n)) window.scrollTo(0, 0);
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
// Edge and Chrome both say Chrome, and all of them say Safari, so the order matters. Phones are left out.
// Read from the device's own time zone, which older browsers call Asia/Calcutta. No location request, no network.
export const inIndia = () => ['Asia/Kolkata', 'Asia/Calcutta'].includes(Intl.DateTimeFormat().resolvedOptions().timeZone);

export const browserName = () => {
  const ua = navigator.userAgent;
  if (/Mobile|Android|iPhone|iPad/.test(ua)) return null;
  return /Firefox\//.test(ua) ? 'firefox' : /Edg\//.test(ua) ? 'edge' : /Chrome\//.test(ua) ? 'chrome' : /Safari\//.test(ua) ? 'safari' : null;
};

export function copyText(text: string, done: () => void) {
  navigator.clipboard?.writeText(text).then(done, () => {});
}

// For sections that animate: `seen` once it has first scrolled into view, `play` only while it is in view,
// so nothing runs off screen. Add the class to the section and let the styles do the rest.
export function useInView<T extends HTMLElement>() {
  const ref = useRef<T>(null);
  const [state, setState] = useState<'wait' | 'seen' | 'seen play'>('wait');
  useEffect(() => {
    if (!ref.current) return;
    if (!('IntersectionObserver' in window)) return setState('seen');
    const io = new IntersectionObserver(([e]) => setState(s => (e.isIntersecting ? 'seen play' : s === 'wait' ? 'wait' : 'seen')), { threshold: 0.15 });
    io.observe(ref.current);
    return () => io.disconnect();
  }, []);
  return [ref, state] as const;
}
