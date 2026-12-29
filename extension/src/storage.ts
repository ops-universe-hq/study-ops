import type { PlatformId, Submission } from './types.ts';

export type Auth =
  | { kind: 'token'; login: string; token: string }
  | { kind: 'app'; login: string; token: string; expiresAt?: number; refreshToken?: string };

/** One accepted solution. It is kept here whether or not GitHub is connected. */
export interface Solved {
  submission: Submission;
  /** When it was solved or saved, or 0 if the site doesn't say. */
  at: number;
  /** Brought in from the site's history. These go to GitHub many to a commit. */
  past?: boolean;
  /** Where the copy on GitHub is, once there is one. */
  url?: string;
  /** The repository that was chosen when it was sent there. */
  repo?: string;
  /** Why the last try at GitHub failed. */
  error?: string;
  /** What looks private in it. It stays in this browser. */
  held?: string;
}

/** Bringing in past solutions from one site. */
export interface Import {
  state: 'running' | 'done' | 'stopped' | 'failed';
  /** Problems the site lists as solved, once that is known. */
  total?: number;
  /** How many of those are saved here. */
  have: number;
  /** When this run began reading, and how many were saved then, to work out the time left. */
  from?: { at: number; have: number };
  /** What went wrong, or what was left out. */
  note?: string;
  /** The account on the site it reads from. */
  account?: string;
  /** A different account that turned up, until the user refreshes again to use it. */
  other?: string;
  /** How many were skipped because the GitHub repository has them. */
  there?: number;
  /** How many more problems a daily run may read. A run the user starts has no limit. */
  limit?: number;
}

/** The most problems a daily import reads from one site. */
export const DAILY_LIMIT = 50;

interface Schema {
  auth: Auth | null;
  /** "owner/name" for each platform. */
  repos: Partial<Record<PlatformId, string>>;
  /** Oldest first. */
  solved: Solved[];
  /** The last submission seen on a page and what came of it, so a missing one can be explained. */
  noticed: { platform: PlatformId; note: string; at: number } | null;
  imports: Partial<Record<PlatformId, Import>>;
  /** Whether to look for past solutions once a day, and when that last happened. Off unless the user turns it on. */
  daily: { on: boolean; last: number };
  /** The names of GeeksforGeeks problems its list leaves out, by ID, so each is looked up once. */
  gfgNames: Record<string, string>;
  /** Where the user is in setup. Saving works from the start, whatever this says. */
  setup: 'where' | 'github' | 'done';
  /** When GitHub was last asked for a newer version, and the newest one it had. */
  update: { checked: number; version: string | null };
  /** Opens settings again after the extension reloads itself. */
  reopen: boolean;
}

const DEFAULTS: Schema = { auth: null, repos: {}, solved: [], imports: {}, daily: { on: false, last: 0 }, gfgNames: {}, noticed: null, setup: 'where', reopen: false, update: { checked: 0, version: null } };

export async function load<K extends keyof Schema>(key: K): Promise<Schema[K]> {
  return ((await chrome.storage.local.get(key)) as Partial<Schema>)[key] ?? structuredClone(DEFAULTS[key]); // A copy, because callers add to what they get.
}

/** Solutions kept off GitHub because they look private. One stops being listed once the problem has a newer solution without that. */
export async function heldBack(): Promise<Solved[]> {
  const solved = await load('solved');
  const name = ({ submission: { platform, slug } }: Solved) => `${platform}:${slug}`;
  const newest = new Map(solved.map(s => [name(s), s]));
  return solved.filter(s => s.held && newest.get(name(s))!.held);
}

export async function save<K extends keyof Schema>(key: K, value: Schema[K]): Promise<void> {
  await chrome.storage.local.set({ [key]: value });
}

/** Earlier versions only kept the link. */
const sentTo = (s: Solved) => s.repo ?? /^https:\/\/github\.com\/([^/]+\/[^/]+)\//.exec(s.url ?? '')?.[1];

/** Solutions that aren't in their site's chosen repository yet, even if they are in another. Empty when GitHub isn't connected. */
export async function waiting(): Promise<Solved[]> {
  const [auth, repos, solved] = await Promise.all([load('auth'), load('repos'), load('solved')]);
  return auth ? solved.filter(s => !s.held && repos[s.submission.platform] && sentTo(s) !== repos[s.submission.platform]) : [];
}
