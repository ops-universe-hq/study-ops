import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { after, before, test } from 'node:test';
import type { Page } from 'playwright-core';
import { FakeGitHub } from '../fake-github.ts';
import { connect, json, launch, shot, synced, toast, type Site } from './harness.ts';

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

const leetcode: Site = (method, path, headers, body) => {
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
    if (body.query.includes('studyOpsUser')) return json({ data: { userStatus: { username: 'octo' } } });
    if (body.variables.filters) return json({ data: { userProgressQuestionList: { totalNum: 0, questions: [] } } });
    // LeetCode only shows a submission's code to its signed-in owner.
    if (headers['x-csrftoken'] !== 'csrf-1' || !String(headers.cookie).includes('LEETCODE_SESSION=s')) return json({}, 403);
    const s = submissions.get(String(body.variables.id))!;
    return json({ data: { submissionDetails: {
      code: s.code, statusCode: s.accepted ? 10 : 11, lang: { name: 'python3' },
      question: { questionFrontendId: '1', title: 'Two Sum', titleSlug: 'two-sum', difficulty: 'Easy', topicTags: [{ name: 'Array' }] },
    } } });
  }
  return { status: 200, type: 'text/html', body: PAGE, cookies: ['csrftoken=csrf-1; Path=/; Secure', 'LEETCODE_SESSION=s; Path=/; Secure; HttpOnly'] };
};

let browser: Awaited<ReturnType<typeof launch>>;
before(async () => { browser = await launch(['leetcode.com'], leetcode, hub); });
after(() => browser?.close());

const open = (url: string) => browser.open(url);
const submit = (page: Page, body: { code: string; accepted: boolean }, path = '/problems/two-sum/submit/', v2 = false) =>
  page.evaluate(([p, b, v]) => (window as any).submit(p, b, v), [path, body, v2] as const);

test('solutions are saved without GitHub, and sync once it is connected', async () => {
  const problem = await open('https://leetcode.com/problems/two-sum/');
  assert.equal(await submit(problem, { code: CODE, accepted: true }), 'Accepted');
  await synced(problem, 'Saved in study-ops');
  await shot(problem, 'toast-local');
  assert.equal(hub.log.length, 1);

  const local = await open(`${browser.extension}/popup.html`);
  await local.getByText('1 problem saved: LeetCode 1.').waitFor();
  assert.equal(await local.locator('#waiting').isVisible(), false);
  await local.setViewportSize({ width: 340, height: 300 });
  await shot(local, 'popup-local');
  await local.close();

  const settings = await open(`${browser.extension}/options.html`);
  // The default is this browser only, which is two steps.
  assert.equal(await settings.locator('#steps li:visible').count(), 2);
  await settings.getByRole('button', { name: 'Continue' }).click();
  await settings.getByText('1 problem saved: LeetCode 1.').waitFor();
  await settings.getByText('Not connected.').waitFor();
  await shot(settings, 'settings-local');
  const download = settings.waitForEvent('download');
  await settings.click('#download');
  assert.equal(JSON.parse(readFileSync(await (await download).path(), 'utf8'))[0].submission.code, CODE);
  await settings.reload();
  await settings.locator('#done').waitFor();
  assert.equal(await settings.locator('#steps').isVisible(), false);
  await settings.getByRole('button', { name: 'Connect GitHub' }).click();
  await settings.click('#manual summary');
  await settings.fill('#token', 'wrong');
  await settings.click('#token-form button');
  await settings.getByText('GitHub sign-in is no longer valid').waitFor();
  await connect(settings, hub, 'leetcode');
  await shot(settings, 'settings');

  const popup = await open(`${browser.extension}/popup.html`);
  await popup.getByText('On GitHub').waitFor({ timeout: 90_000 });
  await popup.setViewportSize({ width: 340, height: 300 });
  await shot(popup, 'popup');
  assert.equal(hub.files['Solutions/0001-two-sum/0001-two-sum_2.py'], CODE);
  assert.equal(hub.files['Solutions/0001-two-sum/README.md'], 'my notes');
  assert.equal(hub.log[0]!.message, 'Add accepted solution for Two Sum');
});

test('an accepted submission syncs by itself, and the same code again does not', async () => {
  const problem = await open('https://leetcode.com/problems/two-sum/');
  const commits = hub.log.length;
  await submit(problem, { code: `${CODE}\n# v2`, accepted: true });
  await synced(problem, 'Synced to octo/leetcode-ops');
  const card = toast(problem);
  for (const text of ['Solved and saved', '1. Two Sum', 'LeetCode', 'Python']) await card.getByText(text, { exact: true }).waitFor();
  assert.match(await card.getByRole('link', { name: 'View' }).getAttribute('href') ?? '', /^https:\/\/github\.com\/octo\/leetcode-ops\/blob\//);
  await shot(problem, 'toast');
  assert.equal(hub.files['Solutions/0001-two-sum/0001-two-sum_3.py'], `${CODE}\n# v2`);
  await submit(problem, { code: CODE, accepted: true });
  await synced(problem, 'Already in octo/leetcode-ops');
  assert.equal(hub.log.length, commits + 1);
  await card.getByRole('button', { name: 'Close' }).click();
  assert.equal(await card.count(), 0);
});

test('syncs submissions judged through the newer address', async () => {
  const problem = await open('https://leetcode.com/problems/two-sum/');
  await submit(problem, { code: `${CODE}\n# judged by v2`, accepted: true }, undefined, true);
  await synced(problem, 'Synced to octo/leetcode-ops');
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
