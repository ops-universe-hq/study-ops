import type { Detector, Submission } from '../types.ts';
import { extensionFor } from './languages.ts';
import { pageReader, unescape, type Reader } from './read.ts';

const ORIGIN = 'https://codeforces.com';

/** A submission in Codeforces' public API. */
export interface Entry {
  id: number; creationTimeSeconds: number;
  problem: { contestId?: number; index: string; name: string; rating?: number; tags?: string[] };
  author: { participantType: string };
  programmingLanguage: string;
  /** Missing while it waits in the queue. */
  verdict?: string;
}
export interface Status { status: string; comment?: string; result?: Entry[] }

export const statusUrl = (handle: string, count?: number) => `${ORIGIN}/api/user.status?handle=${encodeURIComponent(handle)}${count ? `&from=1&count=${count}` : ''}`;

/** Gyms have numbers from 100000. Many are private, so their problems are left alone. */
export const isPublic = ({ problem }: Entry) => problem.contestId !== undefined && problem.contestId < 100_000;
/** Solved after the contest, or in a virtual one, which replays a contest that has ended. */
export const isPractice = ({ author }: Entry) => author.participantType === 'PRACTICE' || author.participantType === 'VIRTUAL';
/** Codeforces' own name for a problem, such as 2242A. */
export const codeOf = ({ problem }: Entry) => `${problem.contestId}${problem.index}`;

const sleep = (ms: number) => new Promise(resolve => setTimeout(resolve, ms));

/** `pollMs` is only changed by tests. */
export const codeforces = (pollMs = 3000): Detector => ({
  id: 'codeforces',
  // Codeforces loads a new page after a submit and gets the verdict over a socket, so there is no request to spot. See `follow`.
  match: () => null,

  /** `request` is the address of the user's newest submissions in the API. */
  async resolve(id, request) {
    const entry = await verdict(id, request, pollMs);
    if (entry.verdict !== 'OK') return null;
    if (!isPublic(entry)) return 'Accepted, but gym and group problems are not saved.';
    if (!isPractice(entry)) return 'Accepted in a contest, so not saved yet. Refresh in settings two weeks later to add it.';
    return read(pageReader('Codeforces', pollMs), entry);
  },
});

/** A long queue can hold a submission for minutes. */
async function verdict(id: string, request: URL, pollMs: number): Promise<Entry> {
  for (let attempt = 0; attempt < 200; attempt++) {
    if (attempt) await sleep(pollMs);
    const reply = await fetch(request, { cache: 'no-store' }).then(r => r.json() as Promise<Status>).catch(() => null);
    const entry = reply?.result?.find(e => String(e.id) === id);
    if (entry?.verdict && entry.verdict !== 'TESTING') return entry;
  }
  throw new Error('Codeforces took too long to give a verdict');
}

const SOURCE = /<pre\b[^>]*\bid="program-source-text"[^>]*>([^<]*)<\/pre>/;

/** The code is only on the submission's own page. */
export async function read(reader: Reader, entry: Entry): Promise<Submission> {
  const html = await reader.text(`${ORIGIN}/contest/${entry.problem.contestId}/submission/${entry.id}`, page => SOURCE.test(page));
  return toSubmission(entry, unescape(SOURCE.exec(html)?.[1] ?? ''));
}

export function toSubmission(entry: Entry, code: string): Submission {
  const { name, contestId, index, rating, tags } = entry.problem;
  if (!code.trim()) throw new Error('Codeforces did not return the accepted code');
  const words = name.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
  return {
    platform: 'codeforces',
    id: String(entry.id),
    number: null,
    slug: words ? `${codeOf(entry)}-${words}` : codeOf(entry),
    title: name,
    url: `${ORIGIN}/problemset/problem/${contestId}/${index}`,
    difficulty: rating ? String(rating) : '',
    topics: tags ?? [],
    extension: extensionFor('Codeforces', entry.programmingLanguage),
    code,
  };
}

/** Whose sign-in a Codeforces page shows in its corner, or null for a visitor. */
export const signedInAs = (html: string) => /<a href="\/profile\/([^"/]+)"[^>]*>[^<]*<\/a>\s*\|\s*<a href="[^"]*\/logout"/.exec(html)?.[1] ?? null;

const KEY = 'study-ops-submitted';
interface Pending { id?: string; handle?: string }

/** Notes a submit, then picks up the submission on the page Codeforces shows next: the user's own list, newest first. */
export function follow(found: (id: string, request: URL) => void) {
  document.addEventListener('submit', event => {
    const form = event.target as HTMLFormElement;
    if (form.querySelector('[name=source], [name=sourceFile]')) sessionStorage.setItem(KEY, '{}');
  }, true);
  const look = () => {
    const kept = sessionStorage.getItem(KEY);
    if (!kept) return;
    let { id, handle } = JSON.parse(kept) as Pending;
    if (!id && /\/my\/?$|^\/problemset\/status/.test(location.pathname)) {
      const row = document.querySelector<HTMLElement>('tr[data-submission-id]');
      id = row?.dataset.submissionId;
      handle = row?.querySelector('a[href^="/profile/"]')?.getAttribute('href')?.split('/')[2];
    }
    // Any other page means Codeforces refused the submit, such as the same code twice.
    if (!id || !handle) return sessionStorage.removeItem(KEY);
    // Kept until the verdict, so opening another page meanwhile doesn't lose it.
    sessionStorage.setItem(KEY, JSON.stringify({ id, handle }));
    found(id, new URL(statusUrl(decodeURIComponent(handle), 20)));
  };
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', look);
  else look();
}
export const followed = () => sessionStorage.removeItem(KEY);
