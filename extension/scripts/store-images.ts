// Draws the store images from the built extension: real extension screens, with example data and stand-ins for LeetCode and GitHub.
import { mkdirSync, readFileSync } from 'node:fs';
import type { Page } from 'playwright-core';
import { FakeGitHub } from '../tests/fake-github.ts';
import { json, launch, toast, type Site } from '../tests/e2e/harness.ts';

const root = new URL('..', import.meta.url).pathname;
const out = `${root}store/images`;
mkdirSync(out, { recursive: true });
const ICON = readFileSync(`${root}public/icons/icon.svg`, 'utf8');
const CODE = `def longest_run(days):
    best = run = 0
    for solved in days:
        run = run + 1 if solved else 0
        best = max(best, run)
    return best`;

const hub = new FakeGitHub({ 'README.md': '# My solutions' }, 'your-name/leetcode-ops');
const PROBLEM = `<!doctype html><meta charset="utf-8"><title>Longest Run</title><link rel="stylesheet" href="/page.css">
<main><h1>Longest Run</h1><p>You are given a list of days, each marked solved or not. Return the length of the longest run of solved days.</p>
<h2>Example</h2><pre>days = [1, 1, 0, 1, 1, 1]\nanswer = 3</pre></main><aside><b>Accepted</b><pre>${CODE}</pre></aside>`;
const PROBLEM_CSS = `body{margin:0;display:grid;grid-template-columns:1fr 1.15fr;height:100vh;font:15px/1.6 system-ui;color:#151833;background:#fff}
main{padding:28px}h1{font-size:22px;margin:0 0 12px}h2{font-size:15px}pre{font:14px/1.7 ui-monospace,monospace;margin:0}main pre{background:#f1f2f8;padding:12px;border-radius:8px}
aside{background:#f7f7fb;border-left:1px solid #cfd3e6;padding:28px}b{display:block;color:#047857;font-size:18px;margin-bottom:16px}`;
const site: Site = (method, path) => {
  if (path === '/page.css') return { status: 200, type: 'text/css', body: PROBLEM_CSS };
  if (method === 'POST' && path.endsWith('/submit/')) return json({ id: '1' });
  if (path.includes('/check/')) return json({ state: 'SUCCESS', status_code: 10, status_msg: 'Accepted' });
  if (path === '/graphql/') return json({ data: { submissionDetails: { code: CODE, statusCode: 10, lang: { name: 'python3' },
    question: { questionFrontendId: '1', title: 'Longest Run', titleSlug: 'longest-run', difficulty: 'Easy', topicTags: [{ name: 'Array' }] } } } });
  return { status: 200, type: 'text/html', body: PROBLEM, cookies: ['csrftoken=c; Path=/; Secure'] };
};

const REPOS = { leetcode: hub.repo, codechef: 'your-name/codechef-ops' };
const example = (platform: string, title: string, hoursAgo: number) => ({
  submission: { platform, id: title, number: null, slug: title.toLowerCase().replaceAll(' ', '-'), title, url: 'https://example.com/', difficulty: 'Easy', topics: [], extension: 'py', code: '' },
  at: Date.now() - hoursAgo * 3_600_000, ...(platform in REPOS && { url: 'https://example.com/', repo: REPOS[platform as keyof typeof REPOS] }),
});
const SOLVED = [example('codechef', 'Ticket Queue', 50), example('gfg', 'Pair With a Target', 30), example('hackerrank', 'Balanced Brackets', 26),
  example('leetcode', 'Island Count', 8), example('leetcode', 'Merge Two Lists', 3)];
const AUTH = { kind: 'token', login: 'your-name', token: hub.token };

const browser = await launch(['leetcode.com'], site, hub, `${root}dist/chrome`);
try {
  const settings = await browser.open(`${browser.extension}/options.html`);
  const store = (values: object) => settings.evaluate(v => chrome.storage.local.set(v), values);
  const canvas = await browser.open('about:blank');

  /** Puts a screenshot of the extension beside a headline, at the size the stores ask for. */
  async function card(name: string, title: string, text: string, picture: Buffer, width: number) {
    await canvas.setViewportSize({ width: 1280, height: 800 });
    await canvas.setContent(`<style>*{box-sizing:border-box}body{margin:0;width:1280px;height:800px;display:grid;grid-template-columns:400px 1fr;align-items:center;gap:40px;padding:0 48px;
      background:linear-gradient(135deg,#ecebff,#f7f7fb 55%,#dff5f8);font:20px/1.5 system-ui;color:#151833}svg{width:56px;height:56px;margin-bottom:24px}h1{font-size:40px;line-height:1.15;margin:0 0 16px;letter-spacing:-.02em}
      p{margin:0;color:#4a5070}img{max-width:${width}px;max-height:720px;justify-self:center;border-radius:14px;border:1px solid #cfd3e6;box-shadow:0 24px 60px rgba(40,40,100,.18)}</style>
      <div>${ICON}<h1>${title}</h1><p>${text}</p></div><img src="data:image/png;base64,${picture.toString('base64')}">`);
    await canvas.screenshot({ path: `${out}/${name}.png` });
  }
  const screen = async (page: Page, width: number, height: number) => { await page.setViewportSize({ width, height }); return page.screenshot(); };
  const fit = async (page: Page, width: number) => { await page.setViewportSize({ width, height: 200 }); return screen(page, width, await page.evaluate(() => Math.ceil(document.querySelector('main')!.getBoundingClientRect().height))); };

  await settings.locator('#where').waitFor();
  await card('screenshot-2-choose', 'Keep it private, or on GitHub too', 'Solutions stay in your browser with no account. Connecting GitHub is up to you.', await fit(settings, 700), 700);

  await store({ setup: 'github', auth: AUTH, repos: REPOS });
  await settings.reload();
  await settings.locator('#repos select').first().waitFor();
  await settings.getByText('Loading your repositories').waitFor({ state: 'hidden' });
  await card('screenshot-3-repositories', 'Your GitHub, your repositories', 'Pick or create one for each site. Files already there are never changed.', await fit(settings, 700), 700);

  const all = (total: number) => ({ state: 'done', total, have: total });
  await store({ setup: 'done', solved: SOLVED, imports: { leetcode: all(2), hackerrank: all(1), gfg: all(1), codechef: all(1) } });
  await settings.reload();
  await settings.locator('#sites a').first().waitFor();
  await card('screenshot-4-progress', 'See how much you’ve solved', 'A count for every site, and a download of all your solutions.', await fit(settings, 700), 700);

  const popup = await browser.open(`${browser.extension}/popup.html`);
  await popup.locator('#history li').first().waitFor();
  await card('screenshot-5-popup', 'Your latest solutions, one click away', 'Open the popup to see what was saved and where it went.', await fit(popup, 340), 440);

  const problem = await browser.open('https://leetcode.com/problems/longest-run/');
  await problem.setViewportSize({ width: 740, height: 500 });
  await problem.evaluate(async () => {
    const { id } = await (await fetch('/problems/longest-run/submit/', { method: 'POST', body: '{}' })).json();
    await fetch(`/submissions/detail/${id}/check/`);
  });
  await toast(problem).getByText('Synced to').waitFor({ timeout: 90_000 });
  await card('screenshot-1-saved', 'Get accepted. It’s saved.', 'Submit as usual. Each accepted solution is saved by itself.', await problem.screenshot(), 740);

  /** Logos and promotional tiles. `icon` is the size of the artwork. */
  async function tile(name: string, width: number, height: number, icon: number, title = 0) {
    await canvas.setViewportSize({ width, height });
    await canvas.setContent(`<style>body{margin:0;width:${width}px;height:${height}px;display:flex;align-items:center;justify-content:center;gap:${title * 0.6}px;font-family:system-ui;color:#151833;
      ${title ? 'background:linear-gradient(135deg,#ecebff,#f7f7fb 55%,#dff5f8)' : ''}}svg{width:${icon}px;height:${icon}px;flex:none}h1{font-size:${title}px;line-height:1.1;margin:0;letter-spacing:-.02em}p{font-size:${title * 0.5}px;margin:${title * 0.25}px 0 0;color:#4a5070}</style>
      ${ICON}${title ? '<div><h1>study-ops sync</h1><p>Saves your accepted solutions</p></div>' : ''}`);
    await canvas.screenshot({ path: `${out}/${name}.png`, omitBackground: !title });
  }
  await tile('icon-chrome-128', 128, 128, 96); // Chrome wants 16 px of clear space around the artwork.
  await tile('promo-small-440x280', 440, 280, 84, 36);
  await tile('promo-large-1400x560', 1400, 560, 220, 96);
} finally {
  await browser.close();
}
console.log(`Images are in ${out}`);
