import assert from 'node:assert/strict';
import { after, before, test } from 'node:test';
import { FakeGitHub } from '../fake-github.ts';
import { connect, json, launch, shot, synced, type Site } from './harness.ts';

const hub = new FakeGitHub({ 'README.md': 'mine' });
const secret = ['gh', 'p_', 'aZ3kP9xQ7mL2vB8nR5tY1wC6dF4gH0jS'].join('');
const site: Site = (_, path) => {
  if (path === '/graphql/') return json({ data: { submissionDetails: { code: `# ${secret}\nprint(1)`, statusCode: 10, lang: { name: 'python3' },
    question: { questionFrontendId: '7', title: 'Reverse Integer', titleSlug: 'reverse-integer', difficulty: 'Medium', topicTags: [{ name: 'Math' }] } } } });
  if (path.includes('/check/')) return json({ state: 'SUCCESS', status_code: 10 });
  return { status: 200, type: 'text/html', body: '<!doctype html><title>LeetCode</title>', cookies: ['csrftoken=c; Path=/; Secure'] };
};

let browser: Awaited<ReturnType<typeof launch>>;
before(async () => { browser = await launch(['leetcode.com'], site, hub); });
after(() => browser?.close());

test('a solution with a token in it is held back, and the user is told', async () => {
  const settings = await browser.open(`${browser.extension}/options.html`);
  await connect(settings, hub, 'leetcode');
  const problem = await browser.open('https://leetcode.com/problems/reverse-integer/');
  await problem.evaluate(() => fetch('/submissions/detail/7/check/').then(() => {}));
  await synced(problem, 'Kept off GitHub');
  await synced(problem, 'It looks like it has a GitHub token on line 1.');
  await shot(problem, 'toast-held');
  assert.deepEqual(Object.keys(hub.files), ['README.md']);

  const popup = await browser.open(`${browser.extension}/popup.html`);
  await popup.setViewportSize({ width: 340, height: 900 });
  await popup.getByText('Kept off GitHub: 1').waitFor();
  await popup.getByRole('link', { name: 'Reverse Integer' }).first().waitFor();

  // The daily import is off until the user ticks it, and there is no alarm before that.
  const alarms = () => popup.evaluate(async () => (await chrome.alarms.getAll()).length);
  const daily = popup.getByLabel('Do this every day');
  assert.equal(await daily.isChecked(), false);
  assert.equal(await alarms(), 0);
  await shot(popup, 'popup-held');
  await daily.check();
  for (let i = 0; !(await alarms()) && i < 50; i++) await popup.waitForTimeout(100);
  assert.equal(await alarms(), 1);
  await daily.uncheck();
  for (let i = 0; (await alarms()) && i < 50; i++) await popup.waitForTimeout(100);
  assert.equal(await alarms(), 0);
  await settings.locator('#github').waitFor();
});
