import { commitSubmission, GitHubError } from './github/api.ts';
import { currentToken } from './github/auth.ts';
import { load, save, waiting } from './storage.ts';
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

/** Keeps a solution in this browser, then commits it if GitHub is connected, along with anything still waiting. */
export const sync = (submission: Submission) => inOrder(async () => {
  const others = (await load('solved')).filter(s => !sameSolution(s.submission, submission));
  await save('solved', [...others, { submission, at: Date.now() }]);
  return (await drain()).get(key(submission)) ?? { status: 'saved', message: 'Saved in study-ops' } as const;
});

export const retry = () => inOrder(async () => { await drain(); });

/** Earlier versions kept unsynced solutions in a list called "queue". */
export const migrate = () => inOrder(async () => {
  const { queue } = (await chrome.storage.local.get('queue')) as { queue?: { submission: Submission }[] };
  if (!queue) return;
  const solved = await load('solved');
  const moved = queue.filter(job => !solved.some(s => sameSolution(s.submission, job.submission)));
  await save('solved', [...moved.map(({ submission }) => ({ submission, at: Date.now() })), ...solved]);
  await chrome.storage.local.remove('queue');
});

async function drain(): Promise<Map<string, SyncResult>> {
  const results = new Map<string, SyncResult>();
  let blocked: SyncResult | undefined;
  for (const { submission } of await waiting()) {
    let result = blocked;
    if (!result) {
      try {
        const token = await currentToken(GITHUB_CLIENT_ID);
        const repo = (await load('repos'))[submission.platform];
        if (!token || !repo) continue; // Disconnected in the meantime.
        result = await commitSubmission(token, repo, submission);
      } catch (error) {
        result = { status: 'failed', message: `Saved in study-ops, but not on GitHub yet: ${explain(error)}` };
        // These would refuse every other solution too, so don't keep asking.
        if (error instanceof GitHubError && (error.status === 401 || isRateLimit(error))) blocked = result;
      }
    }
    const done = result;
    results.set(key(submission), done);
    await save('solved', (await load('solved')).map(s => key(s.submission) !== key(submission) ? s
      : { submission: s.submission, at: s.at, ...('url' in done ? { url: done.url } : { error: 'message' in done ? done.message : '' }) }));
  }
  await chrome.action.setBadgeText({ text: String((await waiting()).length || '') });
  return results;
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
