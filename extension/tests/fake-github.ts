import { createHash } from 'node:crypto';

type Files = Record<string, string>;
export interface Commit { sha: string; message: string; tree: string; parents: string[] }

const hash = (type: string, body: string) => createHash('sha1').update(`${type} ${Buffer.byteLength(body)}\0${body}`).digest('hex');

/** The part of GitHub's REST API the extension uses, for one repository held in memory. */
export class FakeGitHub {
  readonly token = 'github_pat_test';
  /** False until the repository is created through the API. */
  exists = true;
  /** What the user has done on github.com. */
  approved = false;
  installed = false;
  canCreate = true;
  isPrivate = true;
  repo: string;
  /** What study-ops itself has released. Anyone may ask for this, without a token. */
  releases: unknown[] = [];
  readonly calls: string[] = [];
  /** Runs just before the branch moves, to act as someone else pushing. */
  beforeUpdate?: () => void;
  canWrite = true;
  private trees = new Map<string, Files>();
  private commits = new Map<string, Commit>();
  head: string | null = null;

  constructor(files?: Files, repo = 'octo/leetcode-ops') {
    this.repo = repo;
    if (files) this.push(files, 'Initial commit');
  }

  get files(): Files { return this.head ? this.trees.get(this.commits.get(this.head)!.tree)! : {}; }

  get log(): Commit[] {
    const out: Commit[] = [];
    for (let sha = this.head; sha; sha = out.at(-1)!.parents[0] ?? null) out.push(this.commits.get(sha)!);
    return out;
  }

  push(files: Files, message: string) {
    this.head = this.commit(message, this.tree({ ...this.files, ...files }), this.head ? [this.head] : []).sha;
  }

  private tree(files: Files) {
    const sha = hash('tree', JSON.stringify(files));
    this.trees.set(sha, files);
    return sha;
  }

  private commit(message: string, tree: string, parents: string[]) {
    const commit = { sha: hash('commit', JSON.stringify([message, tree, parents, this.commits.size])), message, tree, parents };
    this.commits.set(commit.sha, commit);
    return commit;
  }

  /** github.com's side of signing in. */
  signIn(path: string): unknown {
    if (path === '/login/device/code') return { device_code: 'device', user_code: 'WDJB-MJHT', verification_uri: 'https://github.com/login/device', expires_in: 900, interval: 1 };
    return this.approved ? { access_token: this.token, expires_in: 28800, refresh_token: 'refresh' } : { error: 'authorization_pending' };
  }

  handle(method: string, path: string, authorization: string | null, body: any): { status: number; json: unknown } {
    if (path.startsWith('/repos/ops-universe-hq/study-ops/releases')) {
      if (authorization) throw new Error('The update check must not send the token');
      return { status: 200, json: this.releases };
    }
    this.calls.push(`${method} ${path}`);
    const fail = (status: number, message: string) => ({ status, json: { message } });
    if (authorization !== `Bearer ${this.token}`) return fail(401, 'Bad credentials');
    if (path === '/user') return { status: 200, json: { login: 'octo' } };
    const repo = () => ({ full_name: this.repo, default_branch: 'main', private: this.isPrivate, permissions: { push: true } });
    const readOnly = { full_name: 'someone/read-only', default_branch: 'main', private: false, permissions: { push: false } };
    const listed = this.exists ? [readOnly, repo()] : [readOnly];
    if (method === 'GET' && path.startsWith('/user/repos?')) return { status: 200, json: listed };
    if (path.startsWith('/user/installations?')) {
      return { status: 200, json: { installations: this.installed ? [{ id: 7, html_url: 'https://github.com/settings/installations/7' }] : [] } };
    }
    if (path.startsWith('/user/installations/7/repositories?')) return { status: 200, json: { repositories: listed } };
    if (method === 'POST' && path === '/user/repos') {
      if (!this.canCreate) return fail(403, 'Resource not accessible by personal access token');
      if (this.exists && this.repo === `octo/${body.name}`) return fail(422, 'Repository creation failed.');
      Object.assign(this, { repo: `octo/${body.name}`, exists: true, isPrivate: body.private });
      return { status: 201, json: repo() };
    }
    if (!this.exists) return fail(404, 'Not Found');
    const base = `/repos/${this.repo}`;
    if (path === base) return { status: 200, json: repo() };
    if (!path.startsWith(`${base}/`)) return fail(404, 'Not Found');
    if (method !== 'GET' && !this.canWrite) return fail(403, 'Resource not accessible by personal access token');
    const rest = path.slice(base.length);

    if (method === 'PUT' && rest === '/contents/README.md') {
      this.push({ 'README.md': Buffer.from(body.content, 'base64').toString() }, body.message);
      return { status: 201, json: { commit: { sha: this.head } } };
    }
    if (!this.head) return fail(409, 'Git Repository is empty.');
    if (method === 'GET' && rest === '/git/ref/heads/main') return { status: 200, json: { object: { sha: this.head } } };
    if (method === 'GET' && rest.startsWith('/git/trees/') && rest.endsWith('?recursive=1')) {
      const files = Object.entries(this.trees.get(this.commits.get(rest.slice('/git/trees/'.length).split('?')[0]!.replace(/^main$/, this.head))!.tree)!);
      const folders = new Set(files.map(([f]) => f).flatMap(f => f.split('/').slice(0, -1).map((_, i, parts) => parts.slice(0, i + 1).join('/'))));
      return { status: 200, json: { truncated: false, tree: [
        ...[...folders].map(path => ({ path, type: 'tree' })), ...files.map(([path, content]) => ({ path, type: 'blob', sha: hash('blob', content) })),
      ] } };
    }
    if (method === 'GET' && rest.startsWith('/git/commits/')) {
      return { status: 200, json: { tree: { sha: this.commits.get(rest.split('/').at(-1)!)!.tree } } };
    }
    if (method === 'GET' && rest.startsWith('/contents/')) {
      const url = new URL(rest, 'https://api.github.com');
      const folder = decodeURIComponent(url.pathname.slice('/contents/'.length));
      const files = this.trees.get(this.commits.get(url.searchParams.get('ref')!)!.tree)!;
      if (folder in files) return { status: 200, json: { content: Buffer.from(files[folder]!).toString('base64') } };
      const found = Object.entries(files).filter(([p]) => p.slice(0, p.lastIndexOf('/')) === folder);
      if (!found.length) return fail(404, 'Not Found');
      return { status: 200, json: found.map(([p, content]) => ({ name: p.slice(folder.length + 1), sha: hash('blob', content) })) };
    }
    if (method === 'POST' && rest === '/git/trees') {
      const added = Object.fromEntries(body.tree.map((f: any) => [f.path, f.content]));
      return { status: 201, json: { sha: this.tree({ ...this.trees.get(body.base_tree)!, ...added }) } };
    }
    if (method === 'POST' && rest === '/git/commits') return { status: 201, json: this.commit(body.message, body.tree, body.parents) };
    if (method === 'PATCH' && rest === '/git/refs/heads/main') {
      const race = this.beforeUpdate;
      this.beforeUpdate = undefined;
      race?.();
      if (this.commits.get(body.sha)!.parents[0] !== this.head) return fail(422, 'Update is not a fast forward');
      this.head = body.sha;
      return { status: 200, json: { object: { sha: body.sha } } };
    }
    return fail(404, 'Not Found');
  }
}
