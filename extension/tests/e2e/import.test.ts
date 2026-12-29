import assert from 'node:assert/strict';
import { after, before, test } from 'node:test';
import { FakeGitHub } from '../fake-github.ts';
import { connect, json, launch, shot, synced, type Site } from './harness.ts';

const TOTAL = 60;
const hub = new FakeGitHub({ 'README.md': 'mine' });
const slugs = Array.from({ length: TOTAL }, (_, i) => `problem-${i + 1}`);
let signedIn = true;
let read = 0;

// LeetCode's lists of solved problems and accepted submissions, for someone who solved 60 before installing.
const site: Site = (_, path, headers, body) => {
  if (path === '/graphql/') {
    const v = body.variables ?? {};
    if (body.query.includes('studyOpsUser')) return json({ data: { userStatus: { username: signedIn ? 'octo-codes' : '' } } });
    if (v.filters) {
      const questions = slugs.slice(v.filters.skip, v.filters.skip + 50).map(titleSlug => ({ titleSlug }));
      return json({ data: { userProgressQuestionList: signedIn ? { totalNum: slugs.length, questions } : null } });
    }
    if (headers['x-csrftoken'] !== 'c') return json({}, 403);
    if (v.slug) return json({ data: { questionSubmissionList: { submissions: [{ id: String(slugs.indexOf(v.slug) + 1), timestamp: '1700000000' }] } } });
    read++;
    const n = Number(v.id);
    return json({ data: { submissionDetails: { code: `code ${n}`, statusCode: 10, lang: { name: 'python3' },
      question: { questionFrontendId: String(n), title: `Problem ${n}`, titleSlug: `problem-${n}`, difficulty: 'Easy', topicTags: [] } } } });
  }
  if (path.includes('/check/')) return json({ state: 'SUCCESS', status_code: 10 });
  return { status: 200, type: 'text/html', body: '<!doctype html><title>LeetCode</title>', cookies: ['csrftoken=c; Path=/; Secure'] };
};

let browser: Awaited<ReturnType<typeof launch>>;
before(async () => { browser = await launch(['leetcode.com'], site, hub); });
after(() => browser?.close());

test('finishing setup brings in past solutions, and Refresh adds only what is new', async () => {
  const settings = await browser.open(`${browser.extension}/options.html`);
  await connect(settings, hub, 'leetcode');
  await settings.getByRole('button', { name: 'Continue', exact: true }).click();
  await settings.locator('[data-platform=leetcode]').getByText('60 of 60 (100%)').waitFor({ timeout: 90_000 });
  assert.equal(read, TOTAL);
  await settings.getByText('60 problems saved: LeetCode 60.').waitFor();
  await settings.getByText('Account: octo-codes. All saved').waitFor();
  for (let i = 0; Object.keys(hub.files).length < 1 + 2 * TOTAL && i < 300; i++) await settings.waitForTimeout(100);
  assert.equal(hub.files['LeetCode/0060-problem-60/0060-problem-60_1.py'], 'code 60');
  assert.ok(hub.log.length < 10, `${hub.log.length} commits`);
  // The tab it opened for LeetCode is gone again.
  assert.equal(browser.pages().filter(p => p.url().startsWith('https://leetcode.com')).length, 0);

  slugs.push('problem-61');
  const popup = await browser.open(`${browser.extension}/popup.html`);
  const row = (id: string) => popup.locator(`.site[data-platform=${id}]`);
  await popup.getByRole('button', { name: 'Refresh all' }).click();
  await row('leetcode').getByText('61 of 61 (100%)').waitFor({ timeout: 90_000 });
  assert.equal(read, TOTAL + 1);
  await popup.getByRole('button', { name: 'Refresh all' }).waitFor({ timeout: 90_000 }); // Every site has finished.
  await popup.setViewportSize({ width: 340, height: 720 });
  await shot(popup, 'popup-import');

  // Stopping one site partway keeps what it read, and refreshing that site reads only the rest.
  const more = 200;
  slugs.push(...Array.from({ length: more }, (_, i) => `problem-${62 + i}`));
  await popup.getByRole('button', { name: 'Refresh LeetCode' }).click();
  await popup.waitForFunction(() => document.querySelector<HTMLProgressElement>('[data-platform=leetcode] progress')!.value > 65);
  await popup.getByRole('button', { name: 'Stop LeetCode' }).click();
  await row('leetcode').getByText('Stopped. Refresh to carry on.').waitFor();
  await popup.waitForTimeout(500);
  const before = read;
  await popup.waitForTimeout(1000);
  assert.equal(read, before);
  assert.ok(read < TOTAL + 1 + more, `${read} read`);
  await popup.getByRole('button', { name: 'Refresh LeetCode' }).click();
  await row('leetcode').getByText('261 of 261 (100%)').waitFor({ timeout: 90_000 });
  assert.equal(read, TOTAL + 1 + more);

  // How it looks partway, and the buttons for one site and for all.
  const imports = { leetcode: { state: 'running', total: 1032, have: 412, from: { at: Date.now() - 900_000, have: 26 } }, hackerrank: { state: 'running', have: 0 },
    gfg: { state: 'done', total: 78, have: 78 }, codechef: { state: 'failed', have: 0, note: 'Sign in to CodeChef, then refresh.' } };
  await popup.evaluate(imports => chrome.storage.local.set({ imports }), imports);
  await popup.getByText('490 of 1,110 (44%)').waitFor();
  assert.equal(await popup.locator('progress').count(), 5);
  await popup.waitForTimeout(400); // The bars slide into place.
  await shot(popup, 'popup-running');
  await shot(settings, 'settings-running');
  await popup.getByRole('button', { name: 'Stop LeetCode' }).click();
  await popup.getByRole('button', { name: 'Refresh LeetCode' }).waitFor();
  await popup.getByRole('button', { name: 'Stop HackerRank' }).waitFor();
  await popup.getByRole('button', { name: 'Stop all' }).click();
  await popup.getByRole('button', { name: 'Refresh all' }).waitFor();

  signedIn = false;
  await popup.getByRole('button', { name: 'Refresh LeetCode' }).click();
  await popup.getByText('Sign in to LeetCode in this browser profile, then refresh.').waitFor();
});

test('a page that was open before the extension started is covered too', async () => {
  const extensions = await browser.open('chrome://extensions');
  await extensions.evaluate(() => (globalThis as any).chrome.developerPrivate.updateProfileConfiguration({ inDeveloperMode: true }));
  const problem = await browser.open('https://leetcode.com/problems/problem-7/');
  await extensions.evaluate(id => (globalThis as any).chrome.developerPrivate.reload(id, { failQuietly: true }), new URL(browser.extension).host);
  await problem.waitForTimeout(3000);
  await problem.evaluate(() => fetch('/submissions/detail/7/check/').then(() => {}));
  await synced(problem, 'Already in octo/leetcode-ops');
});
