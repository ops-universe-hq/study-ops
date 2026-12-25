import { useEffect, useSyncExternalStore } from 'react';
import { flushSync } from 'react-dom';
import { routeAt, type Route } from './routes';
import { applyMeta } from './seo';

// Pages have real addresses, and every one is also a finished HTML file (scripts/prerender.mjs). Once the app
// is running, moving between them swaps the page in place, and Back returns to where the visitor was on it.
const listeners = new Set<() => void>();
const subscribe = (f: () => void) => {
  listeners.add(f);
  addEventListener('popstate', f);
  return () => { listeners.delete(f); removeEventListener('popstate', f); };
};

const spot = (hash: string) => (hash.length > 1 ? document.getElementById(decodeURIComponent(hash.slice(1))) : null);

export function go(href: string) {
  const url = new URL(href, location.href), moved = url.pathname !== location.pathname;
  if (url.href !== location.href) {
    history.replaceState({ y: scrollY }, '');
    history.pushState(null, '', url);
  }
  flushSync(() => listeners.forEach(f => f()));
  const target = spot(url.hash);
  if (target) target.scrollIntoView(moved ? { behavior: 'instant' } : undefined);
  else scrollTo({ top: 0, behavior: 'instant' });
}

// Plain clicks on links to the site's own pages. Anything else is left to the browser.
function onClick(e: MouseEvent) {
  if (e.defaultPrevented || e.button || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
  const a = (e.target as Element | null)?.closest?.('a');
  if (!a || !a.href || a.target || a.hasAttribute('download') || a.origin !== location.origin || routeAt(a.pathname).view === 'missing') return;
  e.preventDefault();
  go(a.href);
}

export function useRoute(serverPath?: string): Route {
  const path = useSyncExternalStore(subscribe, () => location.pathname, () => serverPath ?? location.pathname);
  const route = routeAt(path);
  useEffect(() => { applyMeta(route); }, [route]);
  useEffect(() => {
    // A #p-... or #pricing address typed or pasted while the home page is open: index.html forwards it.
    const old = () => { if (/^#(p-|(downloads|pricing|contact|submit|faq)$)/.test(location.hash) && routeAt(location.pathname).view === 'home') location.reload(); };
    // After the browser's own jump to a #spot, which would lose the visitor's place in the list.
    const back = (e: PopStateEvent) => { const y = e.state?.y; if (typeof y === 'number') setTimeout(() => scrollTo({ top: y, behavior: 'instant' }), 0); };
    document.addEventListener('click', onClick);
    addEventListener('popstate', back);
    addEventListener('hashchange', old);
    return () => { document.removeEventListener('click', onClick); removeEventListener('hashchange', old); removeEventListener('popstate', back); };
  }, []);
  // On arrival at a #spot, go to it again once the page has loaded and its fonts have settled the layout.
  // On a refresh or Back, a restored position wins.
  useEffect(() => {
    const el = spot(location.hash);
    if (!el) return;
    const jump = () => el.scrollIntoView({ behavior: 'instant' });
    const nav = performance.getEntriesByType('navigation')[0] as PerformanceNavigationTiming | undefined;
    const fresh = !nav || nav.type === 'navigate';
    if (fresh) jump();
    let live = true;
    const stop = () => { live = false; };
    const moves = ['wheel', 'touchstart', 'pointerdown', 'keydown'];
    moves.forEach(m => addEventListener(m, stop, { once: true, passive: true }));
    const loaded = new Promise<void>(r => (document.readyState === 'complete' ? r() : addEventListener('load', () => r(), { once: true })));
    Promise.all([loaded, document.fonts.ready]).then(() => setTimeout(() => {
      if (live && (fresh || scrollY === 0)) jump();
      stop();
    }, 50));
    return () => { stop(); moves.forEach(m => removeEventListener(m, stop)); };
  }, []);
  return route;
}
