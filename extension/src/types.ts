export type PlatformId = 'leetcode' | 'hackerrank' | 'gfg' | 'codeforces' | 'codechef';

/** An accepted submission, in the shape every platform detector produces. */
export interface Submission {
  platform: PlatformId;
  /** The platform's own submission ID. */
  id: string;
  /** The problem number, on platforms that have one. */
  number: number | null;
  slug: string;
  title: string;
  url: string;
  difficulty: string;
  topics: string[];
  /** Track and domain, on platforms whose folders are grouped that way. */
  category?: [track: string, domain: string];
  /** File extension without the dot, such as "py". */
  extension: string;
  code: string;
}

export interface Detector {
  id: PlatformId;
  /** The submission ID, if this request is the page asking for a verdict that should be synced. */
  match(request: URL, page: URL): string | null;
  /** Waits for the verdict at the address the page used. Returns null when the submission was not accepted. */
  resolve(id: string, request: URL): Promise<Submission | null>;
}

export type SyncResult =
  | { status: 'synced'; repo: string; path: string; url: string }
  | { status: 'duplicate'; repo: string; path: string; url: string }
  /** Kept in this browser. GitHub isn't connected for this platform, and doesn't have to be. */
  | { status: 'saved'; message: string }
  /** Kept in this browser, and waiting for another try at GitHub. */
  | { status: 'failed'; message: string };

export type Message = { type: 'sync'; submission: Submission } | { type: 'retry' };
