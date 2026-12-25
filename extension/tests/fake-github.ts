import { createHash } from 'node:crypto';

type Files = Record<string, string>;
export interface Commit { sha: string; message: string; tree: string; parents: string[] }

const hash = (type: string, body: string) => createHash('sha1').update(`${type} ${Buffer.byteLength(body)}\0${body}`).digest('hex');

/** The part of GitHub's REST API the extension uses, for one repository held in memory. */
export class FakeGitHub {
  readonly token = 'github_pat_test';
  readonly repo: string;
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

  handle(method: string, path: string, authorization: string | null, body: any): { status: number; json: unknown } {
    this.calls.push(`${method} ${path}`);
    const fail = (status: number, message: string) => ({ status, json: { message } });
    if (authorization !== `Bearer ${this.token}`) return fail(401, 'Bad credentials');
    if (path === '/user') return { status: 200, json: { login: 'octo' } };
    const base = `/repos/${this.repo}`;
    if (path === base) return { status: 200, json: { full_name: this.repo, default_branch: 'main', private: true, permissions: { push: true } } };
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
      const files = Object.keys(this.trees.get(this.commits.get(rest.slice('/git/trees/'.length).split('?')[0]!)!.tree)!);
      const folders = new Set(files.flatMap(f => f.split('/').slice(0, -1).map((_, i, parts) => parts.slice(0, i + 1).join('/'))));
      return { status: 200, json: { truncated: false, tree: [
        ...[...folders].map(path => ({ path, type: 'tree' })), ...files.map(path => ({ path, type: 'blob' })),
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
