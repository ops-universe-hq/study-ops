export type PlatformId = 'leetcode' | 'hackerrank' | 'gfg' | 'codeforces' | 'codechef' | 'hackerearth';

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
  /** Waits for the verdict at the address the page used. Returns null, or the verdict in words, when the submission was not accepted. */
  resolve(id: string, request: URL): Promise<Submission | string | null>;
}

export type SyncResult =
  | { status: 'synced'; repo: string; path: string; url: string }
  | { status: 'duplicate'; repo: string; path: string; url: string }
  /** Kept in this browser. GitHub isn't connected for this platform, and doesn't have to be. */
  | { status: 'saved'; message: string }
  /** Kept in this browser and never sent, because it seems to contain something private. */
  | { status: 'held'; message: string }
  /** Kept in this browser, and waiting for another try at GitHub. */
  | { status: 'failed'; message: string };

/** The background's answer to `sync`. `update` is a newer version of the extension, if there is one. */
export type SyncReply = SyncResult & { update?: string | undefined };

/** `import` brings in past solutions from one site, or every site if none is named. `stop` ends that. */
export type Message = { type: 'sync'; submission: Submission } | { type: 'retry' } | { type: 'noticed'; platform: PlatformId; note: string } | { type: 'import' | 'stop'; platform?: PlatformId | undefined };

/** The background asks a coding site's own tab to make a request, so it is made with the user's sign-in there. */
export type PageRequest = { type: 'ping' } | { type: 'fetch'; url: string; body?: string };
export interface PageReply { status: number; text: string }
