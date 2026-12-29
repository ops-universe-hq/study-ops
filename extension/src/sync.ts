import { commitMany, commitSubmission, GitHubError } from './github/api.ts';
import { currentToken } from './github/auth.ts';
import { Held } from './secrets.ts';
import { load, save, waiting, type Solved } from './storage.ts';
import type { Submission, SyncResult } from './types.ts';

declare const GITHUB_CLIENT_ID: string;

const key = (s: Submission) => `${s.platform}:${s.id}`;

// Everything that changes the saved solutions runs one at a time, in order.
let tail: Promise<unknown> = Promise.resolve();
function inOrder<T>(work: () => Promise<T>): Promise<T> {
  const run = tail.then(work);
  tail = run.catch(() => {});
  return run;
}

const sameSolution = (a: Submission, b: Submission) =>
  key(a) === key(b) || (a.platform === b.platform && a.slug === b.slug && a.extension === b.extension && a.code === b.code);

/** Keeps a solution in this browser, then commits it if GitHub is connected. Anything else still waiting follows on its own. */
export const sync = async (submission: Submission): Promise<SyncResult> => {
  const { result, more } = await inOrder(async () => {
    const others = (await load('solved')).filter(s => !sameSolution(s.submission, submission));
    await save('solved', [...others, { submission, at: Date.now() }]);
    const mine = (await waiting()).filter(s => key(s.submission) === key(submission));
    const { results, blocked } = await commit(mine);
    return { result: results.get(key(submission)), more: !blocked && (await waiting()).some(s => key(s.submission) !== key(submission)) };
  });
  if (more) void retry();
  return result ?? { status: 'saved', message: 'Saved in study-ops' };
};

/** Keeps solutions from a site's history. One that is already here only gets its newer ID. */
export const addPast = (found: { submission: Submission; at: number }[]) => inOrder(async () => {
  if (!found.length) return;
  const solved = await load('solved');
  for (const { submission, at } of found) {
    const same = solved.find(s => sameSolution(s.submission, submission));
    if (same) same.submission = submission;
    else solved.push({ submission, at, past: true });
  }
  await save('solved', solved.sort((a, b) => a.at - b.at));
});

let draining: Promise<void> | undefined;
/** Sends everything that is waiting. A solution saved in the meantime gets its turn in between. */
export const retry = (): Promise<void> => (draining ??= drain());

/** Earlier versions kept unsynced solutions in a list called "queue". */
export const migrate = () => inOrder(async () => {
  const { queue } = (await chrome.storage.local.get('queue')) as { queue?: { submission: Submission }[] };
  if (!queue) return;
  const solved = await load('solved');
  const moved = queue.filter(job => !solved.some(s => sameSolution(s.submission, job.submission)));
  await save('solved', [...moved.map(({ submission }) => ({ submission, at: Date.now() })), ...solved]);
  await chrome.storage.local.remove('queue');
});

/** How many past solutions go into one commit. */
export const PER_COMMIT = 100;

async function drain() {
  const tried = new Set<string>();
  for (let more = true; more; ) {
    more = await inOrder(async () => {
      const left = (await waiting()).filter(s => !tried.has(key(s.submission)));
      const next = left.find(s => !s.past && !s.url); // The rest are from a site's history, or moving to another repository.
      const batch = next ? [next] : left.filter(s => s.submission.platform === left[0]!.submission.platform).slice(0, PER_COMMIT);
      for (const s of batch) tried.add(key(s.submission));
      const { blocked } = await commit(batch);
      // GitHub would refuse the rest too, so say why and don't keep asking.
      if (blocked) await record(new Map(left.map(s => [key(s.submission), blocked])));
      if (blocked || left.length === batch.length) {
        draining = undefined;
        return false;
      }
      return true;
    }).catch(error => {
      draining = undefined;
      throw error;
    });
  }
}

/** Commits solutions from one platform and notes how it went. `blocked` is set when GitHub would refuse everything else as well. */
async function commit(batch: Solved[]): Promise<{ results: Map<string, SyncResult>; blocked?: SyncResult }> {
  const results = new Map<string, SyncResult>();
  let blocked: SyncResult | undefined;
  if (batch.length) {
    const submissions = batch.map(s => s.submission);
    try {
      const token = await currentToken(GITHUB_CLIENT_ID);
      const repos = await load('repos');
      const repo = repos[submissions[0]!.platform];
      if (!token || !repo) return { results }; // Disconnected in the meantime.
      const shared = Object.values(repos).filter(r => r === repo).length > 1;
      const done = submissions.length > 1 ? await commitMany(token, repo, submissions, shared) : [await commitSubmission(token, repo, submissions[0]!, shared)];
      submissions.forEach((s, i) => {
        const one = done[i]!;
        results.set(key(s), one instanceof Error ? failure(one) : one);
      });
    } catch (error) {
      const failed = failure(error);
      for (const s of submissions) results.set(key(s), failed);
      if (error instanceof GitHubError && (error.status === 401 || isRateLimit(error))) blocked = failed;
    }
    await record(results);
  }
  await chrome.action.setBadgeText({ text: String((await waiting()).length || '') });
  return { results, blocked };
}

const failure = (error: unknown): SyncResult => error instanceof Held ? { status: 'held', message: error.message } : ({ status: 'failed', message: `Saved in study-ops, but not on GitHub yet: ${explain(error)}` });

async function record(results: Map<string, SyncResult>) {
  const repos = await load('repos');
  await save('solved', (await load('solved')).map(({ url, repo, error, held, ...s }) => {
    const done = results.get(key(s.submission));
    if (!done) return { ...s, ...(url && { url }), ...(repo && { repo }), ...(error && { error }), ...(held && { held }) };
    if (done.status === 'held') return { ...s, ...(url && { url }), ...(repo && { repo }), held: done.message };
    return { ...s, ...('url' in done ? { url: done.url, repo: repos[s.submission.platform] } : { error: done.message }) };
  }));
}

const isRateLimit = (error: GitHubError) => error.status === 429 || /rate limit/i.test(error.message);

export function explain(error: unknown): string {
  if (error instanceof GitHubError) {
    if (error.status === 401) return 'GitHub sign-in is no longer valid. Connect again in settings.';
    if (isRateLimit(error)) return 'GitHub is limiting requests. Try again in a few minutes.';
    if (error.status === 403) return 'GitHub refused the change. The token needs Contents: read and write on this repository.';
    if (error.status === 404) return 'The repository was not found, or the token has no access to it.';
    return `GitHub said: ${error.message}`;
  }
  // fetch reports every network problem as a TypeError.
  if (error instanceof TypeError) return 'GitHub could not be reached.';
  return error instanceof Error ? error.message : String(error);
}
