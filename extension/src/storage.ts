import type { PlatformId, Submission, SyncResult } from './types.ts';

export type Auth =
  | { kind: 'token'; login: string; token: string }
  | { kind: 'app'; login: string; token: string; expiresAt?: number; refreshToken?: string };

export interface Job { submission: Submission; error?: string }
export interface HistoryItem { title: string; at: number; url: string; status: Extract<SyncResult, { url: string }>['status'] }

interface Schema {
  auth: Auth | null;
  /** "owner/name" for each platform. */
  repos: Partial<Record<PlatformId, string>>;
  queue: Job[];
  history: HistoryItem[];
}

const DEFAULTS: Schema = { auth: null, repos: {}, queue: [], history: [] };

export async function load<K extends keyof Schema>(key: K): Promise<Schema[K]> {
  return ((await chrome.storage.local.get(key)) as Partial<Schema>)[key] ?? DEFAULTS[key];
}

export async function save<K extends keyof Schema>(key: K, value: Schema[K]): Promise<void> {
  await chrome.storage.local.set({ [key]: value });
}
