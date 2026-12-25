import live from '../data/live.json';
import type { PlatformId } from '../data/types';

// Where the site is served. src/data/live.json is the one place to change it, for example for a custom domain.
export const LIVE = live.url;
export const BASE = import.meta.env.BASE_URL;
// A link inside the site: to('pricing/'), to('#solutions').
export const to = (path = '') => BASE + path;

const DIR: Record<PlatformId, string> = { leetcode: 'leetcode', gfg: 'geeksforgeeks', hackerrank: 'hackerrank', codeforces: 'codeforces', codechef: 'codechef' };
export const platformPath = (id: PlatformId) => `problems/${DIR[id]}/`;
// p-gfg-two-sum is at problems/geeksforgeeks/two-sum/. scripts/build-data.mjs writes the same address into the API.
export const problemPath = (p: { id: string; platform: PlatformId }) => `${platformPath(p.platform)}${p.id.slice(p.platform.length + 3)}/`;
export const slug = (name: string) => name.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
export const topicPath = (name: string) => `topics/${slug(name)}/`;
