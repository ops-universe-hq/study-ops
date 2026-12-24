import { commitSubmission, GitHubError } from './github/api.ts';
import { currentToken } from './github/auth.ts';
import { load, save, type Job } from './storage.ts';
import type { Submission, SyncResult } from './types.ts';

declare const GITHUB_CLIENT_ID: string;

const key = (s: Submission) => `${s.platform}:${s.id}`;

// Everything that touches the queue runs one at a time, in order.
let tail: Promise<unknown> = Promise.resolve();
function inOrder<T>(work: () => Promise<T>): Promise<T> {
  const run = tail.then(work);
  tail = run.catch(() => {});
  return run;
}

/** Stores a submission, then commits it along with anything still waiting. */
export const sync = (submission: Submission) => inOrder(async () => {
  const queue = await load('queue');
  if (!queue.some(job => key(job.submission) === key(submission))) await save('queue', [...queue, { submission }]);
  return (await drain()).get(key(submission))!;
});

export const retry = () => inOrder(async () => { await drain(); });

async function drain(): Promise<Map<string, SyncResult>> {
  const results = new Map<string, SyncResult>();
  for (const { submission } of await load('queue')) {
    const result = await attempt(submission);
    results.set(key(submission), result);
    const rest = (await load('queue')).filter(job => key(job.submission) !== key(submission));
    if ('url' in result) {
      const item = { title: submission.title, at: Date.now(), url: result.url, status: result.status };
      await save('history', [item, ...(await load('history'))].slice(0, 20));
      await save('queue', rest);
    } else {
      const failed: Job = { submission, error: result.message };
      await save('queue', [...rest, failed]);
    }
  }
  await chrome.action.setBadgeText({ text: String((await load('queue')).length || '') });
  return results;
}

async function attempt(submission: Submission): Promise<SyncResult> {
  try {
    const token = await currentToken(GITHUB_CLIENT_ID);
    if (!token) return { status: 'setup-needed', message: 'Saved. Connect GitHub in the study-ops settings to sync it.' };
    const repo = (await load('repos'))[submission.platform];
    if (!repo) return { status: 'setup-needed', message: 'Saved. Choose a repository in the study-ops settings to sync it.' };
    return await commitSubmission(token, repo, submission);
  } catch (error) {
    return { status: 'failed', message: `Saved, but not synced yet: ${explain(error)}` };
  }
}

export function explain(error: unknown): string {
  if (error instanceof GitHubError) {
    if (error.status === 401) return 'GitHub sign-in is no longer valid. Connect again in settings.';
    if (error.status === 403 && /rate limit/i.test(error.message)) return 'GitHub is limiting requests. Try again in a few minutes.';
    if (error.status === 403) return 'GitHub refused the change. The token needs Contents: read and write on this repository.';
    if (error.status === 404) return 'The repository was not found, or the token has no access to it.';
    return `GitHub said: ${error.message}`;
  }
  // fetch reports every network problem as a TypeError.
  if (error instanceof TypeError) return 'GitHub could not be reached.';
  return error instanceof Error ? error.message : String(error);
}
