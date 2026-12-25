import { useEffect, useRef, useState, useSyncExternalStore } from 'react';

// False in the built HTML and while React takes that HTML over, then true. For anything that depends on the
// visitor's device, so the first render matches the HTML.
const never = () => () => {};
export const useInBrowser = () => useSyncExternalStore(never, () => true, () => false);

export type ThemeMode = 'light' | 'dark' | 'system';
const store = {
  get: (): ThemeMode => { try { return (localStorage.getItem('so-theme') as ThemeMode) || 'system'; } catch { return 'system'; } },
  set: (m: ThemeMode) => { try { localStorage.setItem('so-theme', m); } catch { /* storage unavailable */ } },
};
// Light, dark, or follow the operating system; the resolved colours go on <html data-mode>.
export function useTheme(): [ThemeMode, (m: ThemeMode) => void] {
  const [mode, setMode] = useState<ThemeMode | null>(null); // null until the saved choice is read
  useEffect(() => {
    if (!mode) return setMode(store.get());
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
  return [mode ?? 'system', setMode];
}

type UAData = { platform?: string; getHighEntropyValues?: (h: string[]) => Promise<{ architecture?: string }> };
// Which desktop build to offer first. Apple silicon vs Intel is only knowable in Chromium browsers.
export function useOS() {
  const here = useInBrowser();
  const uad = !here ? undefined : (navigator as Navigator & { userAgentData?: UAData }).userAgentData;
  const ua = here ? navigator.userAgent : '', plat = here ? uad?.platform || navigator.platform || '' : '';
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
  }, [uad]);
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
