import type { PlatformId, Submission } from './types.ts';

export type Auth =
  | { kind: 'token'; login: string; token: string }
  | { kind: 'app'; login: string; token: string; expiresAt?: number; refreshToken?: string };

/** One accepted solution. It is kept here whether or not GitHub is connected. */
export interface Solved {
  submission: Submission;
  at: number;
  /** Where the copy on GitHub is, once there is one. */
  url?: string;
  /** Why the last try at GitHub failed. */
  error?: string;
}

interface Schema {
  auth: Auth | null;
  /** "owner/name" for each platform. */
  repos: Partial<Record<PlatformId, string>>;
  /** Oldest first. */
  solved: Solved[];
  /** Where the user is in setup. Saving works from the start, whatever this says. */
  setup: 'where' | 'github' | 'done';
  /** Opens settings again after the extension reloads itself. */
  reopen: boolean;
}

const DEFAULTS: Schema = { auth: null, repos: {}, solved: [], setup: 'where', reopen: false };

export async function load<K extends keyof Schema>(key: K): Promise<Schema[K]> {
  return ((await chrome.storage.local.get(key)) as Partial<Schema>)[key] ?? DEFAULTS[key];
}

export async function save<K extends keyof Schema>(key: K, value: Schema[K]): Promise<void> {
  await chrome.storage.local.set({ [key]: value });
}

/** Solutions that should be on GitHub but aren't yet. Empty when GitHub isn't connected. */
export async function waiting(): Promise<Solved[]> {
  const [auth, repos, solved] = await Promise.all([load('auth'), load('repos'), load('solved')]);
  return auth ? solved.filter(s => !s.url && repos[s.submission.platform]) : [];
}
