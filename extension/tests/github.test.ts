import assert from 'node:assert/strict';
import { test } from 'node:test';
import { commitSubmission } from '../src/github/api.ts';
import { currentToken, finishDeviceFlow } from '../src/github/auth.ts';
import { solvedSummary } from '../src/platforms/index.ts';
import { waiting, type Solved } from '../src/storage.ts';
import { migrate, retry, sync } from '../src/sync.ts';
import { FakeGitHub } from './fake-github.ts';
import { submission, useFakeGitHub, useFakeStorage } from './helpers.ts';

(globalThis as any).GITHUB_CLIENT_ID = 'client';
const ready = (hub: FakeGitHub) => ({ auth: { kind: 'token', login: 'octo', token: hub.token }, repos: { leetcode: hub.repo } });

test('adds the code and README in one commit and keeps every other file', async () => {
  const hub = new FakeGitHub({ 'README.md': 'mine', 'Solutions/0007-reverse-integer/README.md': 'old' });
  useFakeGitHub(hub);
  const result = await commitSubmission(hub.token, hub.repo, submission());
  assert.equal(result.status, 'synced');
  assert.equal(result.url, 'https://github.com/octo/leetcode-ops/blob/main/Solutions/0001-two-sum/0001-two-sum_1.py');
  assert.deepEqual(hub.log.map(c => c.message), ['Add accepted solution for Two Sum', 'Initial commit']);
  assert.equal(hub.files['README.md'], 'mine');
  assert.equal(Object.keys(hub.files).length, 4);
});

test('submitting the same code again adds nothing', async () => {
  const hub = new FakeGitHub({ 'README.md': 'mine' });
  useFakeGitHub(hub);
  await commitSubmission(hub.token, hub.repo, submission());
  assert.equal((await commitSubmission(hub.token, hub.repo, submission({ id: '102' }))).status, 'duplicate');
  assert.equal(hub.log.length, 2);
});

test('a push that lands in between is kept, and the solution goes on top', async () => {
  const hub = new FakeGitHub({ 'README.md': 'mine' });
  useFakeGitHub(hub);
  hub.beforeUpdate = () => hub.push({ 'Solutions/0001-two-sum/0001-two-sum_1.cpp': 'theirs' }, 'Their commit');
  const result = await commitSubmission(hub.token, hub.repo, submission());
  assert.equal(result.path, 'Solutions/0001-two-sum/0001-two-sum_2.py');
  assert.equal(hub.files['Solutions/0001-two-sum/0001-two-sum_1.cpp'], 'theirs');
  assert.deepEqual(hub.log.map(c => c.message), ['Add accepted solution for Two Sum', 'Their commit', 'Initial commit']);
});

test('a HackerRank solution joins the existing folders, spaces included', async () => {
  const hub = new FakeGitHub({ 'Algorithms/Graph Theory/even-tree/README.md': 'mine', 'Algorithms/Graph Theory/even-tree/even-tree_1.py': 'old' });
  useFakeGitHub(hub);
  const s = submission({ platform: 'hackerrank', number: null, slug: 'even-tree', title: 'Even Tree', category: ['Algorithms', 'Graph Theory'] });
  const result = await commitSubmission(hub.token, hub.repo, s);
  assert.equal(result.url, 'https://github.com/octo/leetcode-ops/blob/main/Algorithms/Graph%20Theory/even-tree/even-tree_2.py');
  assert.equal(hub.files['Algorithms/Graph Theory/even-tree/even-tree_2.py'], s.code);
  assert.equal((await commitSubmission(hub.token, hub.repo, s)).status, 'duplicate');
});

test('GeeksforGeeks problems that share a name get separate folders', async () => {
  const link = (slug: string) => `[x](https://www.geeksforgeeks.org/problems/${slug}/1?page=2)`;
  const hub = new FakeGitHub({ 'Arrays/pair-sum/README.md': link('pair-sum1111'), 'Arrays/adding-one/README.md': `caf\u00e9 ${link('adding-one2529')}` });
  useFakeGitHub(hub);
  const at = async (slug: string) => (await commitSubmission(hub.token, hub.repo, submission({ platform: 'gfg', number: null, slug, topics: ['Arrays'] }))).path;
  assert.equal(await at('adding-one2529'), 'Arrays/adding-one/adding-one_1.py');
  assert.equal(await at('pair-sum2222'), 'Arrays/pair-sum2222/pair-sum2222_1.py');
  assert.equal(await at('pair-sum1111'), 'Arrays/pair-sum/pair-sum_1.py');
  assert.equal(await at('pair-sum-2'), 'Arrays/pair-sum-2/pair-sum-2_1.py');
});

test('starts an empty repository', async () => {
  const hub = new FakeGitHub();
  useFakeGitHub(hub);
  await commitSubmission(hub.token, hub.repo, submission());
  assert.deepEqual(Object.keys(hub.files), ['README.md', 'Solutions/0001-two-sum/0001-two-sum_1.py', 'Solutions/0001-two-sum/README.md']);
});

test('solutions are kept without GitHub, and sync if it is connected later', async () => {
  const hub = new FakeGitHub({ 'README.md': 'mine' });
  useFakeGitHub(hub);
  const data = useFakeStorage() as { solved?: Solved[] };
  assert.deepEqual(await sync(submission()), { status: 'saved', message: 'Saved in study-ops' });
  await sync(submission({ platform: 'codechef', slug: 'FLOW001' }));
  assert.equal(data.solved!.length, 2);
  assert.equal((await waiting()).length, 0);
  assert.equal(hub.log.length, 1);
  Object.assign(data, ready(hub));
  await retry();
  assert.ok(hub.files['Solutions/0001-two-sum/0001-two-sum_1.py']);
  // CodeChef has no repository, so it stays in the browser without counting as unfinished.
  assert.deepEqual(data.solved!.map(s => [!!s.url, s.error]), [[true, undefined], [false, undefined]]);
  assert.equal(data.solved![0]!.submission.code, submission().code);
  assert.equal((await waiting()).length, 0);
});

test('the same solution is kept once, and problems are counted once', async () => {
  const data = useFakeStorage() as { solved?: Solved[] };
  await sync(submission());
  await sync(submission({ id: '102' }));
  assert.equal(data.solved!.length, 1);
  await sync(submission({ id: '103', code: 'another way' }));
  assert.equal(data.solved!.length, 2);
  assert.equal(solvedSummary(data.solved!), '1 problem solved: LeetCode 1.');
});

test('solutions waiting from an earlier version are kept', async () => {
  const data = useFakeStorage({ queue: [{ submission: submission(), error: 'x' }] }) as { queue?: unknown; solved?: Solved[] };
  await migrate();
  await migrate();
  assert.equal(data.queue, undefined);
  assert.deepEqual(data.solved!.map(s => s.submission), [submission()]);
});

test('a refused commit waits with a reason, and is not stored twice', async () => {
  const hub = new FakeGitHub({ 'README.md': 'mine' });
  hub.canWrite = false;
  useFakeGitHub(hub);
  const data = useFakeStorage(ready(hub)) as { solved?: Solved[] };
  const result = await sync(submission());
  assert.equal(result.status, 'failed');
  assert.match('message' in result ? result.message : '', /Contents: read and write/);
  await sync(submission());
  assert.equal(data.solved!.length, 1);
  assert.equal((await waiting()).length, 1);
  hub.canWrite = true;
  await retry();
  assert.equal(data.solved![0]!.error, undefined);
  assert.equal((await waiting()).length, 0);
});

test('stops asking GitHub once the sign-in is refused, and keeps everything', async () => {
  let calls = 0;
  globalThis.fetch = (async () => { calls++; return Response.json({ message: 'Bad credentials' }, { status: 401 }); }) as typeof fetch;
  const data = useFakeStorage({ ...ready(new FakeGitHub()), solved: ['1', '2', '3'].map(id => ({ submission: submission({ id, code: id }), at: 1 })) }) as { solved?: Solved[] };
  await retry();
  assert.equal(calls, 1);
  assert.equal(data.solved!.filter(s => /no longer valid/.test(s.error ?? '')).length, 3);
});

test('two submissions at once become two commits', async () => {
  const hub = new FakeGitHub({ 'README.md': 'mine' });
  useFakeGitHub(hub);
  useFakeStorage(ready(hub));
  const results = await Promise.all([sync(submission()), sync(submission({ id: '102', code: 'class Solution: ...' }))]);
  assert.deepEqual(results.map(r => 'path' in r && r.path.split('/').at(-1)), ['0001-two-sum_1.py', '0001-two-sum_2.py']);
  assert.equal(hub.log.length, 3);
});

test('device flow keeps polling until the user approves', async () => {
  const replies = [{ error: 'authorization_pending' }, { error: 'slow_down', interval: 0 },
    { access_token: 'ghu_1', refresh_token: 'ghr_1', expires_in: 28800 }];
  globalThis.fetch = (async (url: string) => Response.json(url.endsWith('/user') ? { login: 'octo' } : replies.shift())) as typeof fetch;
  const data = useFakeStorage();
  await finishDeviceFlow('client', { device_code: 'd', user_code: 'U', verification_uri: '', expires_in: 900, interval: 0 });
  assert.equal((data.auth as any).token, 'ghu_1');
  assert.equal((data.auth as any).refreshToken, 'ghr_1');
});

test('an expiring app token is renewed once, even when asked for twice', async () => {
  let renewals = 0;
  globalThis.fetch = (async () => Response.json({ access_token: `ghu_${++renewals}`, refresh_token: 'ghr_2', expires_in: 28800 })) as typeof fetch;
  useFakeStorage({ auth: { kind: 'app', login: 'octo', token: 'old', refreshToken: 'ghr_1', expiresAt: Date.now() } });
  assert.deepEqual(await Promise.all([currentToken('client'), currentToken('client')]), ['ghu_1', 'ghu_1']);
});
