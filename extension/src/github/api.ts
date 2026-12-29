import { belongsToAnother, blobSha, commitMessage, placeFor, planFiles, siteFolder, type ExistingFile, type NewFile } from '../layout.ts';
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

export const getRepo = (token: string, repo: string) => github<Repo>(token, 'GET', `/repos/${repo}`);

/** Every file in the repository, or as many as GitHub puts in one answer. */
export async function listFiles(token: string, repo: string): Promise<string[]> {
  const { default_branch: branch, full_name: name } = await getRepo(token, repo);
  const { tree } = await github<Tree>(token, 'GET', `/repos/${name}/git/trees/${encodeURIComponent(branch)}?recursive=1`);
  return tree.filter(e => e.type === 'blob').map(e => e.path);
}

/** Adds an accepted submission to the repository as one commit. Safe to repeat. */
export async function commitSubmission(token: string, repo: string, s: Submission, shared = false): Promise<Extract<SyncResult, { url: string }>> {
  const { default_branch: branch, full_name: name } = await getRepo(token, repo);
  const done = (status: 'synced' | 'duplicate', path: string) =>
    ({ status, repo: name, path, url: `https://github.com/${name}/blob/${encodeURIComponent(branch)}/${encodeURI(path)}` }) as const;

  for (let attempt = 1; ; attempt++) {
    const parent = await branchHead(token, name, branch);
    const folders = await allFolders(token, name, parent);
    let folder = placeFor(s, folders, siteFolder(s, folders, { repo: name, shared }));
    let existing = await listFolder(token, name, folder, parent);
    if (s.platform === 'gfg' && existing.some(f => f.name === 'README.md')) {
      if (belongsToAnother(s, await readmeText(token, name, folder, parent))) {
        folder = `${folder.slice(0, folder.lastIndexOf('/'))}/${s.slug}`;
        existing = await listFolder(token, name, folder, parent);
      }
    }
    const plan = await planFiles(s, folder, existing);
    if ('duplicate' in plan) return done('duplicate', plan.duplicate);

    if (await push(token, name, branch, parent, plan.files, commitMessage(s), attempt)) return done('synced', plan.files[0].path);
  }
}

type Done = Extract<SyncResult, { url: string }>;

/**
 * Adds many solutions from one platform as one commit, reading the repository's file list once instead of once each.
 * The answers are in the same order. One that can't be added gives an error without holding up the rest.
 */
export async function commitMany(token: string, repo: string, submissions: Submission[], shared = false): Promise<(Done | Error)[]> {
  const { default_branch: branch, full_name: name } = await getRepo(token, repo);
  const done = (status: 'synced' | 'duplicate', path: string): Done =>
    ({ status, repo: name, path, url: `https://github.com/${name}/blob/${encodeURIComponent(branch)}/${encodeURI(path)}` });

  for (let attempt = 1; ; attempt++) {
    const parent = await branchHead(token, name, branch);
    const { tree, truncated } = await github<Tree>(token, 'GET', `/repos/${name}/git/trees/${parent}?recursive=1`);
    if (truncated) { // Too many files for one answer, so look at one folder at a time.
      const results: (Done | Error)[] = [];
      for (const s of submissions) results.push(await commitSubmission(token, repo, s, shared).catch(skippable));
      return results;
    }
    const folders = new Set(tree.filter(e => e.type === 'tree').map(e => e.path));
    const site = siteFolder(submissions[0]!, [...folders], { repo: name, shared });
    const listing = new Map<string, ExistingFile[]>();
    const add = (path: string, sha: string) => {
      const cut = path.lastIndexOf('/');
      const folder = path.slice(0, Math.max(cut, 0));
      listing.set(folder, [...(listing.get(folder) ?? []), { name: path.slice(cut + 1), sha }]);
    };
    for (const e of tree) if (e.type === 'blob') add(e.path, e.sha);

    const files: NewFile[] = [];
    const results: (Done | Error)[] = [];
    for (const s of submissions) {
      try {
        let folder = placeFor(s, [...folders], site);
        if (s.platform === 'gfg' && listing.get(folder)?.some(f => f.name === 'README.md')) {
          const readme = files.find(f => f.path === `${folder}/README.md`)?.content ?? await readmeText(token, name, folder, parent);
          if (belongsToAnother(s, readme)) folder = `${folder.slice(0, folder.lastIndexOf('/'))}/${s.slug}`;
        }
        const plan = await planFiles(s, folder, listing.get(folder) ?? []);
        if ('duplicate' in plan) {
          results.push(done('duplicate', plan.duplicate));
          continue;
        }
        for (const file of plan.files) {
          files.push(file);
          add(file.path, await blobSha(file.content));
        }
        folder.split('/').forEach((_, i, parts) => folders.add(parts.slice(0, i + 1).join('/')));
        results.push(done('synced', plan.files[0].path));
      } catch (error) {
        results.push(skippable(error));
      }
    }
    const added = results.filter(r => 'status' in r && r.status === 'synced').length;
    if (!files.length || await push(token, name, branch, parent, files, `Add ${added} past ${added === 1 ? 'solution' : 'solutions'}`, attempt)) return results;
  }
}

/** A problem with one solution. GitHub's own errors would hit the others too, so those are thrown again. */
function skippable(error: unknown): Error {
  if (error instanceof GitHubError || error instanceof TypeError || !(error instanceof Error)) throw error;
  return error;
}

/** Commits new files on top of `parent`. Returns false if someone else pushed in between, so the commit has to be built again. */
async function push(token: string, repo: string, branch: string, parent: string, files: NewFile[], message: string, attempt: number): Promise<boolean> {
  const base = await github<{ tree: { sha: string } }>(token, 'GET', `/repos/${repo}/git/commits/${parent}`);
  const tree = await github<{ sha: string }>(token, 'POST', `/repos/${repo}/git/trees`, {
    base_tree: base.tree.sha,
    tree: files.map(f => ({ path: f.path, mode: '100644', type: 'blob', content: f.content })),
  });
  const commit = await github<{ sha: string }>(token, 'POST', `/repos/${repo}/git/commits`, { message, tree: tree.sha, parents: [parent] });
  try {
    await github(token, 'PATCH', `/repos/${repo}/git/refs/heads/${encodeURIComponent(branch)}`, { sha: commit.sha, force: false });
    return true;
  } catch (error) {
    const moved = error instanceof GitHubError && (error.status === 409 || /fast.forward/i.test(error.message));
    if (!moved || attempt === 4) throw error;
    return false;
  }
}

async function readmeText(token: string, repo: string, folder: string, ref: string): Promise<string> {
  const { content } = await github<{ content: string }>(token, 'GET', `/repos/${repo}/contents/${encodeURI(folder)}/README.md?ref=${ref}`);
  return atob(content.replace(/\s/g, ''));
}

interface Tree { tree: { path: string; type: string; sha: string }[]; truncated: boolean }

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
  const { tree } = await github<Tree>(token, 'GET', `/repos/${repo}/git/trees/${commit}?recursive=1`);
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
