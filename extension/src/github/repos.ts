import type { Auth } from '../storage.ts';
import { github, type Repo } from './api.ts';

export interface RepoAccess {
  /** Repositories the user can write to and study-ops can reach. */
  repos: Repo[];
  /** False when the user signed in but has not chosen what the GitHub App may reach. */
  installed: boolean;
  /** Where to give study-ops access to more repositories. */
  manageUrl?: string;
}

/** GitHub lists at most 100 per page. Ten pages is plenty to choose from. */
async function pages<T>(read: (query: string) => Promise<T[]>): Promise<T[]> {
  const all: T[] = [];
  for (let page = 1; page <= 10; page++) {
    const found = await read(`per_page=100&page=${page}`);
    all.push(...found);
    if (found.length < 100) break;
  }
  return all;
}

export async function listRepos(kind: Auth['kind'], token: string): Promise<RepoAccess> {
  const writable = (repos: Repo[]) => repos.filter(r => r.permissions?.push).sort((a, b) => a.full_name.localeCompare(b.full_name));
  if (kind === 'token') {
    return { installed: true, repos: writable(await pages(query => github<Repo[]>(token, 'GET', `/user/repos?${query}`))) };
  }
  const { installations } = await github<{ installations: { id: number; html_url: string }[] }>(token, 'GET', '/user/installations?per_page=100');
  const repos = await Promise.all(installations.map(({ id }) => pages(async query =>
    (await github<{ repositories: Repo[] }>(token, 'GET', `/user/installations/${id}/repositories?${query}`)).repositories)));
  return { installed: installations.length > 0, repos: writable(repos.flat()), manageUrl: installations[0]?.html_url };
}

/** The GitHub App is given access to whatever it creates, so the new repository can be used at once. */
export const createRepo = (token: string, name: string, isPrivate: boolean) =>
  github<Repo>(token, 'POST', '/user/repos', { name, private: isPrivate, description: 'My accepted solutions, synced by study-ops' });

/** GitHub's own form, filled in. Used when the sign-in isn't allowed to create repositories. */
export const newRepoUrl = (name: string, isPrivate: boolean) =>
  `https://github.com/new?${new URLSearchParams({ name, visibility: isPrivate ? 'private' : 'public' })}`;
