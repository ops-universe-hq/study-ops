import { PROBLEMS } from '../data/problems';
import { PLATFORMS } from '../data/site';
import { TOPIC_PAGES, type Topic } from '../data/topics';
import type { Platform, Problem } from '../data/types';
import { BASE, platformPath, problemPath, topicPath } from './url';

const VIEWS = ['downloads', 'pricing', 'contact', 'submit'] as const;
export type Route =
  | { view: 'home' }
  | { view: (typeof VIEWS)[number] }
  | { view: 'platform'; platform: Platform }
  | { view: 'topic'; topic: Topic }
  | { view: 'problem'; problem: Problem }
  | { view: 'missing' };

const pages = new Map<string, Route>([
  ['', { view: 'home' }],
  ...VIEWS.map(view => [`${view}/`, { view }] as [string, Route]),
  ...PLATFORMS.filter(p => p.count).map(platform => [platformPath(platform.id), { view: 'platform', platform }] as [string, Route]),
  ...TOPIC_PAGES.map(topic => [topicPath(topic.slug), { view: 'topic', topic }] as [string, Route]),
  ...PROBLEMS.map(problem => [problemPath(problem), { view: 'problem', problem }] as [string, Route]),
]);
/** Every address on the site, without the base. */
export const PATHS = [...pages.keys()];

const MISSING: Route = { view: 'missing' };
export function routeAt(pathname: string): Route {
  const path = (pathname + '/').startsWith(BASE) ? pathname.slice(BASE.length).replace(/(^|\/)index\.html$/, '$1') : null;
  return (path !== null && pages.get(path && path.replace(/\/*$/, '/'))) || MISSING;
}
