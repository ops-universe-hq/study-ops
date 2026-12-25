import { belongsToAnother, commitMessage, needsFolders, planFiles, problemFolder, type ExistingFile } from '../layout.ts';
import type { Submission, SyncResult } from '../types.ts';

export class GitHubError extends Error {
  readonly status: number;
  constructor(status: number, message: string) {
    super(message);
    this.status = status;
  }
}

export async function github<T>(token: string, method: string, path: string, body?: unknown): Promise<T> {
  const response = await fetch(`https://api.github.com${path}`, {
    method,
    // GitHub lets browsers cache reads for a minute, which would hide a commit made moments ago.
    cache: 'no-store',
    headers: { accept: 'application/vnd.github+json', authorization: `Bearer ${token}`, 'x-github-api-version': '2022-11-28' },
    ...(body !== undefined && { body: JSON.stringify(body) }),
  });
  if (response.ok) return (await response.json()) as T;
  const { message = response.statusText } = (await response.json().catch(() => ({}))) as { message?: string };
  throw new GitHubError(response.status, message);
}

export interface Repo { full_name: string; default_branch: string; private: boolean; permissions?: { push: boolean } }

export const REPO_NAME = /^[A-Za-z0-9-]+\/[A-Za-z0-9._-]+$/;
export const getRepo = (token: string, repo: string) => github<Repo>(token, 'GET', `/repos/${repo}`);

/** Adds an accepted submission to the repository as one commit. Safe to repeat. */
export async function commitSubmission(token: string, repo: string, s: Submission): Promise<Extract<SyncResult, { url: string }>> {
  const { default_branch: branch, full_name: name } = await getRepo(token, repo);
  const done = (status: 'synced' | 'duplicate', path: string) =>
    ({ status, repo: name, path, url: `https://github.com/${name}/blob/${encodeURIComponent(branch)}/${encodeURI(path)}` }) as const;

  for (let attempt = 1; ; attempt++) {
    const parent = await branchHead(token, name, branch);
    let folder = problemFolder(s, needsFolders(s) ? await allFolders(token, name, parent) : []);
    let existing = await listFolder(token, name, folder, parent);
    if (s.platform === 'gfg' && existing.some(f => f.name === 'README.md')) {
      const { content } = await github<{ content: string }>(token, 'GET', `/repos/${name}/contents/${encodeURI(folder)}/README.md?ref=${parent}`);
      if (belongsToAnother(s, atob(content.replace(/\s/g, '')))) {
        folder = `${folder.slice(0, folder.lastIndexOf('/'))}/${s.slug}`;
        existing = await listFolder(token, name, folder, parent);
      }
    }
    const plan = await planFiles(s, folder, existing);
    if ('duplicate' in plan) return done('duplicate', plan.duplicate);

    const base = await github<{ tree: { sha: string } }>(token, 'GET', `/repos/${name}/git/commits/${parent}`);
    const tree = await github<{ sha: string }>(token, 'POST', `/repos/${name}/git/trees`, {
      base_tree: base.tree.sha,
      tree: plan.files.map(f => ({ path: f.path, mode: '100644', type: 'blob', content: f.content })),
    });
    const commit = await github<{ sha: string }>(token, 'POST', `/repos/${name}/git/commits`, {
      message: commitMessage(s), tree: tree.sha, parents: [parent],
    });
    try {
      await github(token, 'PATCH', `/repos/${name}/git/refs/heads/${encodeURIComponent(branch)}`, { sha: commit.sha, force: false });
      return done('synced', plan.files[0].path);
    } catch (error) {
      // Someone else pushed in between. Look at the branch again and rebuild the commit on top of it.
      const moved = error instanceof GitHubError && (error.status === 409 || /fast.forward/i.test(error.message));
      if (!moved || attempt === 4) throw error;
    }
  }
}

async function branchHead(token: string, repo: string, branch: string): Promise<string> {
  const path = `/repos/${repo}/git/ref/heads/${encodeURIComponent(branch)}`;
  try {
    return (await github<{ object: { sha: string } }>(token, 'GET', path)).object.sha;
  } catch (error) {
    // 409 means the repository has no commits. The Git endpoints need one, so make the first with a README.
    if (!(error instanceof GitHubError) || error.status !== 409) throw error;
    const first = await github<{ commit: { sha: string } }>(token, 'PUT', `/repos/${repo}/contents/README.md`, {
      message: 'Start solutions archive',
      content: btoa('# Solutions\n\nMy accepted solutions, synced by study-ops.\n'),
    });
    return first.commit.sha;
  }
}

async function allFolders(token: string, repo: string, commit: string): Promise<string[]> {
  const { tree } = await github<{ tree: { path: string; type: string }[] }>(token, 'GET', `/repos/${repo}/git/trees/${commit}?recursive=1`);
  return tree.filter(entry => entry.type === 'tree').map(entry => entry.path);
}

async function listFolder(token: string, repo: string, folder: string, ref: string): Promise<ExistingFile[]> {
  try {
    return await github<ExistingFile[]>(token, 'GET', `/repos/${repo}/contents/${encodeURI(folder)}?ref=${ref}`);
  } catch (error) {
    if (error instanceof GitHubError && error.status === 404) return [];
    throw error;
  }
}
