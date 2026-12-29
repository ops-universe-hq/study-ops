import assert from 'node:assert/strict';
import { after, before, test } from 'node:test';
import type { Page } from 'playwright-core';
import { FakeGitHub } from '../fake-github.ts';
import { connect, json, launch, shot, synced, toast, type Site } from './harness.ts';

const hub = new FakeGitHub({ 'README.md': 'mine' }, 'octo/hackerearth-ops');
const submissions = new Map<string, { code: string; result: string; polls: number }>();

// As HackerEarth's page does: submit, ask until there is a result, then note that it is in.
const APP = `window.submit = async body => {
  const { submission_id, url } = await (await fetch('/submit/AJAX/', { method: 'POST', body: JSON.stringify(body) })).json();
  for (;;) {
    const { aggregated_data } = await (await fetch(url)).json();
    if (aggregated_data.result) {
      await fetch('/AJAX/tracelog/submission/' + submission_id + '/state/120/', { method: 'POST' });
      return aggregated_data.result;
    }
    await new Promise(r => setTimeout(r, 50));
  }
};`;
const practice = '/practice/basic-programming/recursion/recursion-and-backtracking/practice-problems/algorithm/jumpingjack-488ce744/';

const site: Site = (method, path, headers, body) => {
  if (path === '/app.js') return { status: 200, type: 'text/javascript', body: APP };
  if (path === '/submit/AJAX/') {
    const id = String(100 + submissions.size);
    submissions.set(id, { ...body, polls: 0 });
    return json({ submission_id: id, url: `/response/submission-json/${id}/AJAX/` });
  }
  const s = submissions.get(/\/(\d+)\//.exec(path)?.[1] ?? '');
  if (path.startsWith('/response/')) return json({ aggregated_data: ++s!.polls > 2 ? { result: s!.result, lang: 'Python 3' } : {}, context: {} });
  if (path.startsWith('/api/')) return json({ title: 'Movement in arrays', redirect_url: practice, problem_data: { level: 'H', tags: 'Approved,Recursion' } });
  if (method === 'POST') return json({});
  if (path.startsWith('/submission/')) {
    const box = String(headers.cookie).includes('session=s') ? `<pre>${s!.code}</pre>` : '<div class="locked-editorial">LOCKED</div>';
    return { status: 200, type: 'text/html', body: `<div class="submission-container">${box}</div> <!-- submission-container -->` };
  }
  return { status: 200, type: 'text/html', body: '<!doctype html><title>HackerEarth</title><script src="/app.js"></script>', cookies: ['session=s; Path=/; Secure; HttpOnly'] };
};

let browser: Awaited<ReturnType<typeof launch>>;
before(async () => { browser = await launch(['www.hackerearth.com'], site, hub); });
after(() => browser?.close());

const submit = (page: Page, code: string, result: string) => page.evaluate(b => (window as any).submit(b), { code, result });

test('an accepted HackerEarth solution syncs', async () => {
  await connect(await browser.open(`${browser.extension}/options.html`), hub, 'hackerearth');
  const page = await browser.open(`https://www.hackerearth.com${practice}`);
  assert.equal(await submit(page, 'print(3)', 'AC'), 'AC');
  await synced(page, 'Synced to octo/hackerearth-ops');
  await shot(page, 'toast-hackerearth');
  const folder = 'HackerEarth/jumpingjack-488ce744';
  assert.equal(hub.files[`${folder}/jumpingjack-488ce744_1.py`], 'print(3)');
  assert.equal(hub.files[`${folder}/README.md`], `## [Movement in arrays](https://www.hackerearth.com${practice})\n\n**Difficulty:** Hard  \n**Topics:** Recursion\n`);
});

test('partial scores and challenge submissions are left alone', async () => {
  const commits = hub.log.length;
  const page = await browser.open(`https://www.hackerearth.com${practice}`);
  await submit(page, 'half', 'PA');
  const challenge = await browser.open('https://www.hackerearth.com/challenges/hiring/x/algorithm/jumpingjack-488ce744/');
  await submit(challenge, 'contest', 'AC');
  await page.waitForTimeout(4000);
  assert.equal(await toast(page).count() + await toast(challenge).count(), 0);
  assert.equal(hub.log.length, commits);
});
