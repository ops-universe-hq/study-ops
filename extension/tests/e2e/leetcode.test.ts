// Runs the built Chrome extension in a real Chromium against local stand-ins for leetcode.com and api.github.com.
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { mkdtempSync, readFileSync, rmSync } from 'node:fs';
import { createServer, type Server } from 'node:https';
import type { AddressInfo } from 'node:net';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { after, before, test } from 'node:test';
import { chromium, type BrowserContext, type Page } from 'playwright-core';
import { FakeGitHub } from '../fake-github.ts';

const EXTENSION = new URL('../../dist/chrome', import.meta.url).pathname;
const CODE = 'class Solution:\n    def twoSum(self, nums, target):\n        return [0, 1]  # café';

const hub = new FakeGitHub({ 'README.md': 'mine', 'Solutions/0001-two-sum/0001-two-sum_1.cpp': 'old', 'Solutions/0001-two-sum/README.md': 'my notes' });
const submissions = new Map<string, { code: string; accepted: boolean; polls: number }>();

// Submits, then polls for the verdict the way LeetCode's own page does.
const PAGE = `<!doctype html><title>Two Sum</title><h1>Two Sum</h1><script src="/app.js"></script>`;
const APP = `window.submit = async (path, body, v2) => {
  const { id } = await (await fetch(path, { method: 'POST', body: JSON.stringify(body) })).json();
  for (;;) {
    const verdict = await (await fetch('/submissions/detail/' + id + (v2 ? '/v2' : '') + '/check/')).json();
    if (verdict.state === 'SUCCESS' && verdict.ai_state !== 'STARTED') return verdict.status_msg;
    await new Promise(r => setTimeout(r, 50));
  }
};`;

function leetcode(method: string, path: string, headers: Record<string, unknown>, body: any): { status: number; type?: string; body: string } {
  const json = (value: unknown, status = 200) => ({ status, body: JSON.stringify(value) });
  if (path === '/app.js') return { status: 200, type: 'text/javascript', body: APP };
  if (method === 'POST' && (path.endsWith('/submit/') || path.endsWith('/interpret_solution/'))) {
    const id = path.endsWith('/submit/') ? String(1000 + submissions.size) : `runcode_${submissions.size}.5_x`;
    submissions.set(id, { ...body, polls: 0 });
    return json({ id });
  }
  const check = /^\/submissions\/detail\/([^/]+)(\/v2)?\/check\/$/.exec(path);
  if (check) {
    const s = submissions.get(check[1]!)!;
    if (s.polls++ < 2) return json({ state: s.polls === 1 ? 'PENDING' : check[2] ? 'COMPILING' : 'STARTED' });
    if (check[2] && s.polls === 3) return json({ state: 'SUCCESS', status_code: 10, ai_state: 'STARTED' });
    return json({ state: 'SUCCESS', status_code: s.accepted ? 10 : 11, status_msg: s.accepted ? 'Accepted' : 'Wrong Answer' });
  }
  if (path === '/graphql/') {
    // LeetCode only shows a submission's code to its signed-in owner.
    if (headers['x-csrftoken'] !== 'csrf-1' || !String(headers.cookie).includes('LEETCODE_SESSION=s')) return json({}, 403);
    const s = submissions.get(String(body.variables.id))!;
    return json({ data: { submissionDetails: {
      code: s.code, statusCode: s.accepted ? 10 : 11, lang: { name: 'python3' },
      question: { questionFrontendId: '1', title: 'Two Sum', titleSlug: 'two-sum', difficulty: 'Easy', topicTags: [{ name: 'Array' }] },
    } } });
  }
  return { status: 200, type: 'text/html', body: PAGE };
}

let server: Server;
let context: BrowserContext;
let extension: string;
const dir = mkdtempSync(join(tmpdir(), 'study-ops-e2e-'));

before(async () => {
  execFileSync('openssl', ['req', '-x509', '-newkey', 'rsa:2048', '-nodes', '-days', '1', '-subj', '/CN=localhost',
    '-keyout', join(dir, 'key.pem'), '-out', join(dir, 'cert.pem')], { stdio: 'ignore' });
  server = createServer({ key: readFileSync(join(dir, 'key.pem')), cert: readFileSync(join(dir, 'cert.pem')) }, async (request, response) => {
    const chunks: Buffer[] = [];
    for await (const chunk of request) chunks.push(chunk as Buffer);
    const text = Buffer.concat(chunks).toString();
    const body = text ? JSON.parse(text) : undefined;
    if (request.headers.host === 'api.github.com') {
      const { status, json } = hub.handle(request.method!, request.url!, request.headers.authorization ?? null, body);
      response.writeHead(status, { 'content-type': 'application/json' }).end(JSON.stringify(json));
      return;
    }
    const reply = leetcode(request.method!, request.url!, request.headers, body);
    response.writeHead(reply.status, {
      'content-type': reply.type ?? 'application/json',
      'content-security-policy': "default-src 'self'",
      ...(reply.type === 'text/html' && { 'set-cookie': ['csrftoken=csrf-1; Path=/; Secure', 'LEETCODE_SESSION=s; Path=/; Secure; HttpOnly'] }),
    }).end(reply.body);
  });
  await new Promise<void>(resolve => server.listen(0, '127.0.0.1', resolve));
  const { port } = server.address() as AddressInfo;
  context = await chromium.launchPersistentContext(join(dir, 'profile'), {
    channel: 'chromium',
    args: [
      `--disable-extensions-except=${EXTENSION}`, `--load-extension=${EXTENSION}`, '--ignore-certificate-errors',
      // Nothing in this test can reach the real sites.
      `--host-resolver-rules=MAP leetcode.com:443 127.0.0.1:${port}, MAP api.github.com:443 127.0.0.1:${port}, MAP * ~NOTFOUND, EXCLUDE 127.0.0.1`,
    ],
  });
  const worker = context.serviceWorkers()[0] ?? (await context.waitForEvent('serviceworker'));
  extension = `chrome-extension://${new URL(worker.url()).host}`;
  context.setDefaultTimeout(8000);
});

after(async () => {
  await context?.close();
  server?.close();
  rmSync(dir, { recursive: true, force: true });
});

const open = async (url: string) => {
  const page = await context.newPage();
  await page.goto(url);
  return page;
};
const submit = (page: Page, body: { code: string; accepted: boolean }, path = '/problems/two-sum/submit/', v2 = false) =>
  page.evaluate(([p, b, v]) => (window as any).submit(p, b, v), [path, body, v2] as const);
const toast = (page: Page) => page.locator('study-ops-toast div');

test('solve before setup, connect, choose a repository, and the solution syncs', async () => {
  const problem = await open('https://leetcode.com/problems/two-sum/');
  assert.equal(await submit(problem, { code: CODE, accepted: true }), 'Accepted');
  await toast(problem).getByText('Saved. Connect GitHub').waitFor();
  assert.equal(hub.log.length, 1);

  const settings = await open(`${extension}/options.html`);
  await settings.fill('#token', 'wrong');
  await settings.click('#token-form button');
  await settings.getByText('GitHub sign-in is no longer valid').waitFor();
  await settings.fill('#token', hub.token);
  await settings.click('#token-form button');
  await settings.getByText('Connected as octo').waitFor();
  await settings.fill('#repo', 'https://github.com/octo/leetcode-ops');
  await settings.click('#repo-form button');
  await settings.getByText('Saved. Accepted LeetCode solutions will go to octo/leetcode-ops').waitFor();
  if (process.env.SHOTS) await settings.screenshot({ path: `${process.env.SHOTS}/settings.png` });

  const popup = await open(`${extension}/popup.html`);
  await popup.getByText('Two Sum').waitFor();
  if (process.env.SHOTS) await popup.setViewportSize({ width: 340, height: 300 }).then(() => popup.screenshot({ path: `${process.env.SHOTS}/popup.png` }));
  assert.equal(hub.files['Solutions/0001-two-sum/0001-two-sum_2.py'], CODE);
  assert.equal(hub.files['Solutions/0001-two-sum/README.md'], 'my notes');
  assert.equal(hub.log[0]!.message, 'Add accepted solution for Two Sum');
});

test('an accepted submission syncs by itself, and the same code again does not', async () => {
  const problem = await open('https://leetcode.com/problems/two-sum/');
  const commits = hub.log.length;
  await submit(problem, { code: `${CODE}\n# v2`, accepted: true });
  await toast(problem).getByText('Synced to octo/leetcode-ops').waitFor();
  if (process.env.SHOTS) await problem.screenshot({ path: `${process.env.SHOTS}/toast.png` });
  assert.equal(hub.files['Solutions/0001-two-sum/0001-two-sum_3.py'], `${CODE}\n# v2`);
  await submit(problem, { code: CODE, accepted: true });
  await toast(problem).getByText('Already in octo/leetcode-ops').waitFor();
  assert.equal(hub.log.length, commits + 1);
});

test('syncs submissions judged through the newer address', async () => {
  const problem = await open('https://leetcode.com/problems/two-sum/');
  await submit(problem, { code: `${CODE}\n# judged by v2`, accepted: true }, undefined, true);
  await toast(problem).getByText('Synced to octo/leetcode-ops').waitFor();
  assert.equal(hub.files['Solutions/0001-two-sum/0001-two-sum_4.py'], `${CODE}\n# judged by v2`);
});

test('wrong answers, test runs and contest submissions are left alone', async () => {
  const commits = hub.log.length;
  const problem = await open('https://leetcode.com/problems/two-sum/');
  assert.equal(await submit(problem, { code: 'wrong', accepted: false }), 'Wrong Answer');
  await submit(problem, { code: 'run', accepted: true }, '/problems/two-sum/interpret_solution/');
  const contest = await open('https://leetcode.com/contest/weekly-contest-500/problems/two-sum/');
  await submit(contest, { code: 'contest', accepted: true });
  // The sync above finishes well within this time.
  await problem.waitForTimeout(3000);
  assert.equal(await toast(problem).count() + await toast(contest).count(), 0);
  assert.equal(hub.log.length, commits);
});
