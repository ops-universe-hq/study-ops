import assert from 'node:assert/strict';
import { after, before, test } from 'node:test';
import type { Page } from 'playwright-core';
import { FakeGitHub } from '../fake-github.ts';
import { json, launch, shot, toast, type Reply, type Site } from './harness.ts';

const hub = new FakeGitHub({ 'Arrays/adding-one/README.md': 'https://www.geeksforgeeks.org/problems/adding-one2529/1', 'Arrays/adding-one/adding-one_1.cpp': 'old' }, 'octo/geekforgeek-ops');
const submissions = [{ submission_id: 'a1', exec_status: '1', code: 'an older solution' }];
const API = '/api/latest/problems';

const APP = `const api = 'https://practiceapi.geeksforgeeks.org${API}/';
fetch(api + 'adding-one2529/metainfo/?slim=1', { credentials: 'include' });
window.submit = body => fetch(api + 'adding-one2529/submit/compile/', { method: 'POST', credentials: 'include', body: JSON.stringify(body) }).then(r => r.json());`;

function api(method: string, path: string, body: any): Reply {
  if (path.endsWith('/submit/compile/')) {
    const id = `b${submissions.length}`;
    const added = { submission_id: id, exec_status: '0', code: body.code };
    // Judging finishes a little later.
    setTimeout(() => { submissions.unshift(added); }, 500);
    if (body.accepted) setTimeout(() => { added.exec_status = '1'; }, 1000);
    return json({ results: { submission_id: id } });
  }
  if (path.endsWith('/submissions/user/')) return json({ results: { submissions: submissions.map(({ code, ...rest }) => rest) } });
  const id = /\/submissions\/(\w+)\/$/.exec(path)?.[1];
  if (id) return json({ user_code: submissions.find(s => s.submission_id === id)!.code, language: 'python3' });
  return json({ results: { id: 1, slug: 'adding-one2529', problem_name: 'Adding One to Array', difficulty: 'Easy', tags: { topic_tags: ['Arrays'] } } });
}

const site: Site = (method, path, headers, body): Reply => {
  if (headers.host === 'practiceapi.geeksforgeeks.org') {
    const reply = String(headers.cookie).includes('gfguserName=s') ? api(method, path, body) : json({ error: { code: 403 } }, 403);
    // The real API lets the site's own pages read it, which is also what lets the content script in.
    return { ...reply, headers: { 'access-control-allow-origin': String(headers.origin), 'access-control-allow-credentials': 'true' } };
  }
  if (path === '/app.js') return { status: 200, type: 'text/javascript', body: APP };
  return {
    status: 200, type: 'text/html', body: '<!doctype html><title>Practice</title><script src="/app.js"></script>',
    cookies: ['gfguserName=s; Path=/; Domain=geeksforgeeks.org; Secure; HttpOnly'],
    headers: { 'content-security-policy': "default-src 'self' https://practiceapi.geeksforgeeks.org" },
  };
};

let browser: Awaited<ReturnType<typeof launch>>;
before(async () => { browser = await launch(['www.geeksforgeeks.org', 'practiceapi.geeksforgeeks.org'], site, hub); });
after(() => browser?.close());

const submit = (page: Page, code: string, accepted: boolean) => page.evaluate(b => (window as any).submit(b), { code, accepted });
const open = async (path: string) => {
  const page = await browser.open(`https://www.geeksforgeeks.org${path}`);
  await page.waitForTimeout(500);
  return page;
};

test('an accepted GeeksforGeeks solution syncs into its existing folder', async () => {
  const settings = await browser.open(`${browser.extension}/options.html`);
  await settings.fill('#token', hub.token);
  await settings.click('#token-form button');
  await settings.getByText('Connected as octo').waitFor();
  await settings.fill('#repo-gfg input', hub.repo);
  await settings.click('#repo-gfg button');
  await settings.getByText('Saved. octo/geekforgeek-ops is private').waitFor();
  await shot(settings, 'settings-gfg');

  const page = await open('/problems/adding-one2529/1');
  await submit(page, 'class Solution: pass', true);
  await toast(page).getByText('Synced to octo/geekforgeek-ops').waitFor({ timeout: 15000 });
  assert.equal(hub.files['Arrays/adding-one/adding-one_2.py'], 'class Solution: pass');
  assert.equal(Object.keys(hub.files).length, 3);
  assert.equal(hub.log.length, 2);
});

test('wrong answers are left alone', async () => {
  const commits = hub.log.length;
  const page = await open('/problems/adding-one2529/1');
  await submit(page, 'wrong', false);
  // Longer than two polling steps, so a sync would have shown by now.
  await page.waitForTimeout(9500);
  assert.equal(await toast(page).count(), 0);
  assert.equal(hub.log.length, commits);
});
