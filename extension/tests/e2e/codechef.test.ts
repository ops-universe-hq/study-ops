import assert from 'node:assert/strict';
import { after, before, test } from 'node:test';
import type { Page } from 'playwright-core';
import { FakeGitHub } from '../fake-github.ts';
import { json, launch, shot, toast, type Site } from './harness.ts';

const hub = new FakeGitHub({ 'README.md': 'mine' }, 'octo/codechef-ops');
const submissions = new Map<string, { code: string; verdict: string; polls: number }>();

const APP = `window.submit = async body => {
  const { upid } = await (await fetch('/api/ide/submit', { method: 'POST', body: JSON.stringify(body) })).json();
  for (;;) {
    const { result_code } = await (await fetch('/api/ide/submit?solution_id=' + upid)).json();
    if (result_code !== 'wait') return result_code;
    await new Promise(r => setTimeout(r, 50));
  }
};`;

const site: Site = (method, path, headers, body) => {
  if (path === '/app.js') return { status: 200, type: 'text/javascript', body: APP };
  if (!path.startsWith('/api/')) {
    return { status: 200, type: 'text/html', body: '<!doctype html><title>CodeChef</title><script src="/app.js"></script>', cookies: ['SESS=s; Path=/; Secure; HttpOnly'] };
  }
  if (path.includes('/languages/')) return json({ languages: [{ id: '116', extension: 'py' }] });
  if (path.startsWith('/api/contests/')) return json({ problem_code: 'FLOW001', problem_name: 'Add Two Numbers', difficulty_rating: '400', user_tags: ['Implementation'] });
  if (!String(headers.cookie).includes('SESS=s')) return json({}, 403);
  if (method === 'POST') {
    const upid = String(9000 + submissions.size);
    submissions.set(upid, { ...body, polls: 0 });
    return json({ upid, result_code: 'wait' });
  }
  const s = submissions.get(/(\d+)$/.exec(path)![1]!)!;
  if (path.startsWith('/api/submission-code/')) return json({ data: { code: s.code, language: { id: '116' } } });
  const result_code = ++s.polls > 2 ? s.verdict : 'wait';
  if (path.startsWith('/api/submission-details/')) return json({ data: { submitResult: { result_code }, other_details: { problemCode: 'FLOW001' } } });
  return json({ result_code });
};

let browser: Awaited<ReturnType<typeof launch>>;
before(async () => { browser = await launch(['www.codechef.com'], site, hub); });
after(() => browser?.close());

const submit = (page: Page, code: string, verdict: string) => page.evaluate(b => (window as any).submit(b), { code, verdict });

test('an accepted CodeChef solution syncs', async () => {
  const settings = await browser.open(`${browser.extension}/options.html`);
  await settings.fill('#token', hub.token);
  await settings.click('#token-form button');
  await settings.getByText('Connected as octo').waitFor();
  await settings.fill('#repo-codechef input', hub.repo);
  await settings.click('#repo-codechef button');
  await settings.getByText('Saved. octo/codechef-ops is private').waitFor();
  await shot(settings, 'settings-codechef');

  const page = await browser.open('https://www.codechef.com/problems/FLOW001');
  assert.equal(await submit(page, 'print(3)', 'accepted'), 'accepted');
  await toast(page).getByText('Synced to octo/codechef-ops').waitFor();
  const folder = 'Solutions/FLOW001-add-two-numbers';
  assert.equal(hub.files[`${folder}/FLOW001-add-two-numbers_1.py`], 'print(3)');
  assert.equal(hub.files[`${folder}/README.md`], '## [Add Two Numbers](https://www.codechef.com/problems/FLOW001)\n\n**Difficulty:** 400  \n**Topics:** Implementation\n');
});

test('partial scores and contest submissions are left alone', async () => {
  const commits = hub.log.length;
  const page = await browser.open('https://www.codechef.com/problems/FLOW001');
  await submit(page, 'half', 'partial_accepted');
  const contest = await browser.open('https://www.codechef.com/START120A/problems/FLOW001');
  await submit(contest, 'contest', 'accepted');
  // Longer than one polling step, so a sync would have shown by now.
  await page.waitForTimeout(5000);
  assert.equal(await toast(page).count() + await toast(contest).count(), 0);
  assert.equal(hub.log.length, commits);
});
