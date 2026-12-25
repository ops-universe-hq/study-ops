import { StrictMode } from 'react';
import { renderToString } from 'react-dom/server';
import App from './App';
import type { ProblemFile } from './data/types';
import { PATHS, routeAt } from './lib/routes';
import { metaFor } from './lib/seo';
import { seed } from './lib/solution';
import { LIVE, to } from './lib/url';

// Used by scripts/prerender.mjs to build every page to HTML.
export { LIVE, PATHS };
export function render(path: string, read: (id: string) => ProblemFile) {
  const route = routeAt(to(path));
  const own = route.view === 'problem' ? { id: route.problem.id, file: read(route.problem.id) } : undefined;
  if (own) seed(own.id, own.file);
  return { own, meta: metaFor(route), html: renderToString(<StrictMode><App path={to(path)} /></StrictMode>) };
}
