export type PlatformId = 'leetcode' | 'gfg' | 'hackerrank' | 'codeforces' | 'codechef';
export type Difficulty = 'Easy' | 'Medium' | 'Hard';
export type Lang = 'cpp' | 'py' | 'js' | 'java';

export interface Platform { id: PlatformId; name: string; count: number; home: string; src?: string; soon?: boolean }

export interface Problem {
  id: string;
  platform: PlatformId;
  num: number | null;
  title: string;
  diff: Difficulty;
  topics: string[];
  pattern: string;
  langs: Lang[];
  time: string;
  summary: string;
  url: string;
  /** Submitted without a solution, waiting for someone to solve it. */
  wanted?: boolean;
}

export interface Feature {
  id: string;
  example: string;
  approach: string[];
  why: string;
  time: string;
  space: string;
  code: Record<Lang, string>;
  source: string;
}
