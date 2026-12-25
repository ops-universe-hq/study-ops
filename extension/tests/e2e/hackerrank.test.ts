import assert from 'node:assert/strict';
import { after, before, test } from 'node:test';
import type { Page } from 'playwright-core';
import { FakeGitHub } from '../fake-github.ts';
import { json, launch, shot, toast, type Site } from './harness.ts';

const hub = new FakeGitHub({ 'Linux_Shell/Text_Processing/text-processing-cut-1/README.md': 'mine' }, 'octo/hackerRank-ops');
const results = new Map<string, { code: string; status: string; polls: number }>();
const base = '/rest/contests/master/challenges';

const APP = `window.view = async (url, id) => (await (await fetch(url + '/submissions/' + id)).json()).model;
window.submit = async (url, body) => {
  const { model } = await (await fetch(url + '/submissions', { method: 'POST', body: JSON.stringify(body) })).json();
  for (;;) {
    const result = await view(url, model.id);
    if (result.score_processed === 3) return result.status;
    await new Promise(r => setTimeout(r, 50));
  }
};`;

const site: Site = (method, path, headers, body) => {
  if (path === '/app.js') return { status: 200, type: 'text/javascript', body: APP };
  if (!path.startsWith('/rest/')) {
    return { status: 200, type: 'text/html', body: '<!doctype html><title>HackerRank</title><script src="/app.js"></script>', cookies: ['_hrank_session=s; Path=/; Secure; HttpOnly'] };
  }
  const submission = /\/submissions(?:\/(\d+))?$/.exec(path);
  if (!submission) {
    return json({ model: { slug: 'text-processing-tr-3', name: "'Tr' Command #3", difficulty_name: 'Easy', languages: ['bash'], track: null } });
  }
  if (!String(headers.cookie).includes('_hrank_session=s')) return json({}, 405);
  if (method === 'POST') {
    const id = String(500 + results.size);
    results.set(id, { ...body, polls: 0 });
    return json({ model: { id } });
  }
  const r = results.get(submission[1]!)!;
  const done = ++r.polls > 2;
  return json({ model: { code: r.code, language: 'bash', status: done ? r.status : 'Processing', score_processed: done ? 3 : 1, testcase_status: done ? [1, +(r.status === 'Accepted')] : [] } });
};

let browser: Awaited<ReturnType<typeof launch>>;
before(async () => { browser = await launch(['www.hackerrank.com'], site, hub); });
after(() => browser?.close());

const problem = () => browser.open('https://www.hackerrank.com/challenges/text-processing-tr-3/problem');
const submit = (page: Page, code: string, status: string, contest = base) =>
  page.evaluate(([u, b]) => (window as any).submit(u, b), [`${contest}/text-processing-tr-3`, { code, status }] as const);

test('an accepted HackerRank solution syncs into the existing folders', async () => {
  const settings = await browser.open(`${browser.extension}/options.html`);
  await settings.fill('#token', hub.token);
  await settings.click('#token-form button');
  await settings.getByText('Connected as octo').waitFor();
  await settings.fill('#repo-hackerrank input', hub.repo);
  await settings.click('#repo-hackerrank button');
  await settings.getByText('Saved. octo/hackerRank-ops is private').waitFor();
  await shot(settings, 'settings-hackerrank');

  const page = await problem();
  assert.equal(await submit(page, 'tr -s " "', 'Accepted'), 'Accepted');
  await toast(page).getByText('Synced to octo/hackerRank-ops').waitFor();
  const folder = 'Linux_Shell/Text_Processing/text-processing-tr-3';
  assert.equal(hub.files[`${folder}/text-processing-tr-3_1.sh`], 'tr -s " "');
  assert.equal(hub.files[`${folder}/README.md`], "## ['Tr' Command #3](https://www.hackerrank.com/challenges/text-processing-tr-3/problem)\n\n" +
    '**Domain:** Linux Shell  \n**Subdomain:** Text Processing  \n**Difficulty:** Easy\n');
});

test('failed, contest and old submissions are left alone', async () => {
  const commits = hub.log.length;
  const page = await problem();
  await submit(page, 'wrong', 'Wrong Answer');
  await submit(page, 'contest', 'Accepted', '/rest/contests/hourrank-4/challenges');
  const old = await problem();
  results.set('9', { code: 'old', status: 'Accepted', polls: 9 });
  await old.evaluate(u => (window as any).view(u, 9), `${base}/text-processing-tr-3`);
  // Longer than one polling step, so a sync would have shown by now.
  await page.waitForTimeout(5000);
  assert.equal(await toast(page).count() + await toast(old).count(), 0);
  assert.equal(hub.log.length, commits);
});
