import { siCodechef, siCodeforces, siGeeksforgeeks, siHackerrank, siLeetcode } from 'simple-icons';
import type { PlatformId } from '../data/types';

export const PATHS: Record<PlatformId, string> = {
  leetcode: siLeetcode.path, gfg: siGeeksforgeeks.path, hackerrank: siHackerrank.path, codeforces: siCodeforces.path, codechef: siCodechef.path,
};

// Platform logos from simple-icons, drawn in the surrounding text colour so they hold up in both
// themes. "all" is a neutral grid. Decorative: the platform name is always next to it.
export default function PlatformIcon({ id }: { id: PlatformId | 'all' }) {
  return (
    <svg className="picon" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">
      {id === 'all'
        ? <><rect x="3" y="3" width="8" height="8" rx="2" /><rect x="13" y="3" width="8" height="8" rx="2" /><rect x="3" y="13" width="8" height="8" rx="2" /><rect x="13" y="13" width="8" height="8" rx="2" /></>
        : <path d={PATHS[id]} />}
    </svg>
  );
}
