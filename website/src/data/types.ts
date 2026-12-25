export type PlatformId = 'leetcode' | 'gfg' | 'hackerrank' | 'codeforces' | 'codechef';
export type Difficulty = 'Easy' | 'Medium' | 'Hard';
/** Named after the file extension used in solutions/. */
export type Lang = 'cpp' | 'py' | 'js' | 'java';
/** Where a solution's code came from. */
export type Origin = 'manual' | 'automation' | 'contributor' | 'generated' | 'unknown';

export interface Platform { id: PlatformId; name: string; count: number; home: string; src?: string; soon?: boolean }

export interface Problem {
  id: string;
  platform: PlatformId;
  num: number | null;
  title: string;
  diff: Difficulty;
  topics: string[];
  /** Empty until someone fills it in, like `time` and `summary`. */
  pattern: string;
  langs: Lang[];
  time: string;
  space?: string;
  summary: string;
  url: string;
  /** Other names people search for. */
  synonyms?: string[];
  /** Submitted without a solution, waiting for someone to solve it. */
  wanted?: boolean;
  /** Which chunk of the library holds its write-up and code. */
  part?: string;
}

export interface Solution { lang: Lang; code: string; author: string; origin: Origin }
/** What a problem page loads when it opens: the text below the summary, and the code. */
export interface Entry { text: string; solutions: Solution[] }

/** A problem with a step-by-step walkthrough. */
export interface Feature { id: string; example: string }
