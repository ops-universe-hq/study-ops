import assert from 'node:assert/strict';
import { cpSync, mkdtempSync, readFileSync, rmSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { after, before, test } from 'node:test';
import { FakeGitHub } from '../fake-github.ts';
import { EXTENSION, json, launch, shot, toast, type Site } from './harness.ts';

const copy = mkdtempSync(join(tmpdir(), 'study-ops-newer-'));
const file = join(copy, 'manifest.json');
const setVersion = (version: string) => writeFileSync(file, JSON.stringify({ ...JSON.parse(readFileSync(file, 'utf8')), version }));
const release = (tag_name: string) => ({ tag_name, draft: false, prerelease: false });

const leetcode: Site = (_method, path, _headers, body) => {
  if (path === '/submissions/detail/1/check/') return json({ state: 'SUCCESS', status_code: 10, status_msg: 'Accepted' });
  if (path !== '/graphql/') return { status: 200, type: 'text/html', body: '<!doctype html><title>Two Sum</title><h1>Two Sum</h1>', cookies: ['csrftoken=c; Path=/; Secure'] };
  if (body.query.includes('studyOpsUser')) return json({ data: { userStatus: { username: 'octo' } } });
  if (body.variables.filters) return json({ data: { userProgressQuestionList: { totalNum: 0, questions: [] } } });
  return json({ data: { submissionDetails: {
    code: 'pass', statusCode: 10, lang: { name: 'python3' },
    question: { questionFrontendId: '1', title: 'Two Sum', titleSlug: 'two-sum', difficulty: 'Easy', topicTags: [{ name: 'Array' }] },
  } } });
};

const hub = new FakeGitHub();
let browser: Awaited<ReturnType<typeof launch>>;
before(async () => {
  cpSync(EXTENSION, copy, { recursive: true });
  setVersion('1.0.0');
  hub.releases = [release('desktop-v9.0.0'), release('extension-v1.0.0')];
  browser = await launch(['leetcode.com'], leetcode, hub, copy);
});
after(async () => {
  await browser?.close();
  rmSync(copy, { recursive: true, force: true });
});

test('a newer version is announced, then one button switches to it', async () => {
  // Chrome only starts an unpacked extension again when Developer mode is on, as it is for anyone who loaded one.
  const extensions = await browser.open('chrome://extensions');
  await extensions.evaluate(() => (globalThis as any).chrome.developerPrivate.updateProfileConfiguration({ inDeveloperMode: true }));
  const popup = await browser.open(`${browser.extension}/popup.html`);
  await popup.setViewportSize({ width: 340, height: 600 });
  const badge = () => popup.evaluate(() => (globalThis as any).chrome.action.getBadgeText({}));
  await popup.click('#update-check');
  await popup.getByText('You have the latest').waitFor();
  assert.ok(!(await popup.locator('#update').isVisible()));
  assert.equal(await badge(), '');

  hub.releases.push(release('extension-v1.0.1'));
  await popup.click('#update-check');
  await popup.getByText('Version 1.0.1 is out').waitFor();
  await popup.waitForFunction(() => { const { top, bottom } = document.getElementById('update')!.getBoundingClientRect(); return top >= 0 && bottom <= innerHeight; });
  assert.match((await popup.getAttribute('#update-get', 'href'))!, /\/downloads\/$/);
  for (let i = 0; i < 50 && !(await badge()); i++) await new Promise(r => setTimeout(r, 100));
  assert.equal(await badge(), 'New');
  await shot(popup, 'update-popup');

  const problem = await browser.open('https://leetcode.com/problems/two-sum/');
  await problem.evaluate(() => fetch('/submissions/detail/1/check/').then(r => r.text()));
  await toast(problem).getByText('study-ops 1.0.1 is out').waitFor({ timeout: 90_000 });
  await shot(problem, 'update-toast');

  // The user unzips the new version over the same folder.
  setVersion('1.0.1');
  await popup.reload();
  await popup.getByText('Version 1.0.1 is ready').waitFor();
  await popup.evaluate(() => scrollTo(0, 0));
  await shot(popup, 'update-ready');
  for (const page of browser.pages()) if (page.url().endsWith('/options.html')) await page.close();
  const closed = popup.waitForEvent('close');
  await popup.click('#update-reload');
  await closed;
  let settings;
  for (let i = 0; !settings && i < 300; i++) {
    settings = browser.pages().find(p => p.url().endsWith('/options.html'));
    if (!settings) await new Promise(r => setTimeout(r, 100));
  }
  assert.ok(settings, 'settings opens again by itself');
  await settings.getByText('Version 1.0.1', { exact: true }).waitFor();
  assert.ok(!(await settings.locator('#update').isVisible()));
  assert.equal(await settings.evaluate(async () => (await (globalThis as any).chrome.storage.local.get('solved')).solved.length), 1, 'solutions stay');
  await shot(settings, 'update-done');
});
