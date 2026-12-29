import assert from 'node:assert/strict';
import { after, before, test } from 'node:test';
import type { Page } from 'playwright-core';
import { FakeGitHub } from '../fake-github.ts';
import { connect, json, launch, shot, synced, toast, type Reply, type Site } from './harness.ts';

const hub = new FakeGitHub({ 'README.md': 'mine' }, 'octo/codeforces-ops');
/** The user's submissions, newest first. */
const mine: { id: number; code: string; asked: number; type: string }[] = [];
const html = (body: string): Reply => ({ status: 200, type: 'text/html', body: `<!doctype html><title>Codeforces</title><a href="/profile/octo">octo</a> | <a href="/1f/logout">Logout</a>${body}` });

const site: Site = (method, path, _headers, body) => {
  if (method === 'POST') {
    const code = new URLSearchParams(String(body)).get('source')!;
    if (code === 'refused') return html('You have submitted exactly the same code before');
    mine.unshift({ id: 900 + mine.length, code, asked: 0, type: path.includes('/contest/') ? 'CONTESTANT' : 'PRACTICE' });
    return { status: 302, headers: { location: path.includes('/contest/') ? '/contest/2242/my' : '/problemset/status?my=on' }, body: '' };
  }
  if (path.startsWith('/api/user.status')) {
    return json({ status: 'OK', result: mine.map(s => ({
      id: s.id, creationTimeSeconds: 1, programmingLanguage: 'Python 3', author: { participantType: s.type },
      verdict: s.asked++ ? (s.code === 'wrong' ? 'WRONG_ANSWER' : 'OK') : 'TESTING',
      problem: { contestId: 2242, index: 'A', name: 'Bigrams', rating: 800, tags: ['sortings', 'strings'] },
    })) });
  }
  const id = /^\/contest\/2242\/submission\/(\d+)$/.exec(path)?.[1];
  if (id) return html(`<pre id="program-source-text" class="program-source">${mine.find(s => String(s.id) === id)!.code}</pre>`);
  if (path.endsWith('/submit')) return html('<form class="submit-form" method="post"><textarea name="source"></textarea><input type="submit" value="Submit"></form>');
  return html(`<table class="status-frame-datatable">${mine.map(s => `<tr data-submission-id="${s.id}"><td><a href="/profile/octo">octo</a></td></tr>`).join('')}</table>`);
};

let browser: Awaited<ReturnType<typeof launch>>;
before(async () => { browser = await launch(['codeforces.com'], site, hub); });
after(() => browser?.close());

async function submit(code: string, from = '/problemset/submit'): Promise<Page> {
  const page = await browser.open(`https://codeforces.com${from}`);
  await page.fill('[name=source]', code);
  await page.click('[type=submit]');
  return page;
}

test('an accepted Codeforces solution syncs, even if another page is opened before the verdict', async () => {
  await connect(await browser.open(`${browser.extension}/options.html`), hub, 'codeforces');
  const page = await submit('print(1)');
  await page.waitForURL('**/problemset/status?my=on');
  await page.goto('https://codeforces.com/problemset');
  await synced(page, 'Synced to octo/codeforces-ops');
  await shot(page, 'toast-codeforces');
  const folder = 'Codeforces/2242A-bigrams';
  assert.equal(hub.files[`${folder}/2242A-bigrams_1.py`], 'print(1)');
  assert.equal(hub.files[`${folder}/README.md`], '## [Bigrams](https://codeforces.com/problemset/problem/2242/A)\n\n**Difficulty:** 800  \n**Topics:** sortings, strings\n');
});

test('wrong answers, contest answers and refused submits are left alone', async () => {
  const commits = hub.log.length;
  const pages = [await submit('wrong'), await submit('contest', '/contest/2242/submit'), await submit('refused')];
  await pages[0]!.waitForTimeout(8000); // Longer than two polling steps.
  for (const page of pages) {
    assert.equal(await toast(page).count(), 0);
    assert.equal(await page.evaluate(() => sessionStorage.length), 0);
  }
  assert.equal(hub.log.length, commits);
});
