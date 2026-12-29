import assert from 'node:assert/strict';
import { test } from 'node:test';
import { findSecret } from '../src/secrets.ts';
import { heldBack, waiting, type Solved } from '../src/storage.ts';
import { addPast, retry, sync } from '../src/sync.ts';
import { FakeGitHub } from './fake-github.ts';
import { submission, useFakeGitHub, useFakeStorage } from './helpers.ts';

(globalThis as any).GITHUB_CLIENT_ID = 'client';
(globalThis as any).CONSENT = [];

// Made up, and put together here so that nothing scanning this repository takes them for real ones.
const random = 'aZ3kP9xQ7mL2vB8nR5tY1wC6dF4gH0jS';
const github = ['gh', 'p_', random].join('');

test('finds keys, tokens and passwords, and says which line without repeating them', () => {
  const secret: [string, RegExp][] = [
    [`x = 1\nt = "${github}"`, /^a GitHub token on line 2$/],
    [['-----BEGIN RSA', 'PRIVATE KEY-----'].join(' '), /private key/],
    [`key = '${['AK', 'IA', 'Q7X2M9P4K8R3T6W1'].join('')}'`, /AWS/],
    [['sk', 'proj', random].join('-'), /API key/],
    [['AI', 'za', random, 'abc'].join(''), /Google/],
    [`# ${['eyJ', random, '.eyJ', random, '.', random].join('')}`, /sign-in token/],
    [`db = connect("postgres://me:${'hunter2'}@db.host/x")`, /address with a password/],
    [`password = "Summer#2024"`, /password or key/],
    [`{ "api_key": "${random.toLowerCase()}" }`, /password or key/],
    [`export AUTH_TOKEN=${random}`, /password or key/],
    [`String clientSecret = "${random.slice(0, 16)}";`, /password or key/],
    [`const k = '${random}Kq'`, /long random key/],
  ];
  for (const [text, says] of secret) {
    assert.match(findSecret(text) ?? `nothing in ${text}`, says);
    assert.ok(!findSecret(text)!.includes(random));
  }
});

test('leaves ordinary solutions alone', () => {
  for (const text of [
    'token = tokens[i + 1]', 'for token in expression.split():', 'String password = scanner.nextLine();', 'secret = self.getSecretNumber()', 'key = "".join(sorted(word))',
    'chars = "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"', 'password: str = ""', 'if password == "password":', 'SELECT password FROM users;',
    'url = "https://leetcode.com/problems/two-sum/"', 'assert longest("aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa") == 40', 'token = "YOUR_TOKEN_123"',
  ]) assert.equal(findSecret(text), null, text);
  const start = performance.now();
  findSecret(`password = "${'a1B'.repeat(100_000)}`);
  findSecret('password='.repeat(30_000));
  assert.ok(performance.now() - start < 2000, `took ${performance.now() - start} ms`);
});

const connected = (hub: FakeGitHub) => ({ auth: { kind: 'token', login: 'octo', token: hub.token }, repos: { leetcode: hub.repo } });

test('a solution with a token in it never reaches GitHub, and stays in the browser', async () => {
  const hub = new FakeGitHub({ 'README.md': 'mine' });
  useFakeGitHub(hub);
  const data = useFakeStorage(connected(hub)) as { solved?: Solved[] };
  const code = `token = "${github}"`;
  const result = await sync(submission({ code }));
  assert.deepEqual(result, { status: 'held', message: 'It looks like it has a GitHub token on line 1.' });
  await retry();
  assert.equal(hub.log.length, 1);
  assert.equal(data.solved![0]!.submission.code, code);
  assert.equal((await waiting()).length, 0); // Not something to try again.
  assert.deepEqual((await heldBack()).map(s => s.submission.title), ['Two Sum']);
  // Submitting it again without the token sends that one, and nothing is held any more.
  assert.equal((await sync(submission({ id: '102' }))).status, 'synced');
  assert.equal((await heldBack()).length, 0);
  assert.ok(!Object.values(hub.files).some(f => f.includes(github)));
});

test('one held solution does not stop the others in an import', async () => {
  const hub = new FakeGitHub({ 'README.md': 'mine' });
  useFakeGitHub(hub);
  useFakeStorage(connected(hub));
  await addPast([1, 2, 3].map(n => ({ at: n, submission: submission({ id: String(n), number: n, slug: `p-${n}`, code: n === 2 ? `password = "Summer#2024"` : `code ${n}` }) })));
  await retry();
  assert.deepEqual(Object.keys(hub.files).filter(f => f.endsWith('.py')), ['LeetCode/0001-p-1/0001-p-1_1.py', 'LeetCode/0003-p-3/0003-p-3_1.py']);
  assert.deepEqual((await heldBack()).map(s => s.submission.id), ['2']);
  assert.equal((await waiting()).length, 0);
});
