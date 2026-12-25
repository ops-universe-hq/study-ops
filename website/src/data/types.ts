export type PlatformId = 'leetcode' | 'gfg' | 'hackerrank' | 'codeforces' | 'codechef';
export type Difficulty = 'Easy' | 'Medium' | 'Hard';
/** Where a solution came from. */
export type Origin = 'manual' | 'automation' | 'contributor' | 'generated' | 'unknown';
export interface Solution { lang: Lang; code: string; origin?: Origin }
export type Lang = 'cpp' | 'py' | 'js' | 'java' | 'sql' | 'sh';

export interface Platform { id: PlatformId; name: string; count: number; home: string; src?: string; soon?: boolean }

export interface Problem {
  id: string;
  platform: PlatformId;
  num: number | null;
  title: string;
  /** Missing when neither the platform nor a contributor gave one. */
  diff?: Difficulty;
  topics: string[];
  /** Empty when not known, like time and summary. */
  pattern: string;
  langs: Lang[];
  time: string;
  summary: string;
  url?: string;
  /** Folder name inside solutions/<platform>/. */
  folder: string;
  /** Has a summary or an approach in our own words. Only these pages are offered to search engines. */
  explained: boolean;
  /** Submitted without a solution, waiting for someone to solve it. */
  wanted?: boolean;
}

/** What public/code/<id>.json holds. */
export interface ProblemFile { solutions: Solution[]; approach?: string; complexity?: string; space?: string }

export interface Feature {
  id: string;
  example: string;
  approach: string[];
  why: string;
  time: string;
  space: string;
  code: Partial<Record<Lang, string>>;
}
