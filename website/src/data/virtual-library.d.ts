// Made from solutions/ by vite-library.mjs.
declare module 'virtual:library' {
  type Problem = import('./types').Problem;
  type Entry = import('./types').Entry;
  /** Fields a problem doesn't have yet are left out. */
  export const PROBLEMS: (Omit<Problem, 'pattern' | 'time' | 'summary'> & Partial<Problem>)[];
  export const PARTS: Record<string, () => Promise<{ default: Record<string, Entry> }>>;
}
