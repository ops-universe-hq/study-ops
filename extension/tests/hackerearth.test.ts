import assert from 'node:assert/strict';
import { test } from 'node:test';
import type { Submission } from '../src/types.ts';
import { codeFrom, hackerearth } from '../src/platforms/hackerearth.ts';

const at = (path: string) => new URL(`https://www.hackerearth.com${path}`);
const verdictIn = at('/AJAX/tracelog/submission/123/state/120/');
const practice = '/practice/basic-programming/recursion/recursion-and-backtracking/practice-problems/algorithm/jumpingjack-488ce744/';
const page = (code: string) => `<pre>menu</pre><div id="x" class="submission-container a">${code}</div> <!-- submission-container --><textarea>other</textarea>`;

test('follows practice submissions, not challenges or test runs', () => {
  const { match } = hackerearth();
  assert.equal(match(verdictIn, at(practice)), '123');
  assert.equal(match(verdictIn, at('/problem/algorithm/toggle-string/')), '123');
  assert.equal(match(verdictIn, at('/challenges/hiring/x/algorithm/jumpingjack-488ce744/')), null);
  assert.equal(match(at('/submit/AJAX/'), at(practice)), null);
  assert.equal(match(at('/dryrun-json/123/AJAX/'), at(practice)), null);
});

function use(result: string | null, html = page('<textarea class="c">a &lt; b\r\n</textarea>')) {
  const asked: [string, unknown][] = [];
  globalThis.fetch = (async (url: string, init: RequestInit) => {
    asked.push([new URL(url).pathname, new Headers(init.headers).get('x-requested-with')]);
    if (url.includes('submission-json')) return Response.json({ aggregated_data: { result, lang: 'Python 3' } });
    if (url.includes('/api/')) return Response.json({ title: 'Movement in arrays', redirect_url: practice, problem_data: { level: 'H', tags: 'Approved,Backtracking,Hard,Recruit,Recursion' } });
    return new Response(html);
  }) as typeof fetch;
  return asked;
}
const resolve = () => {
  const site = hackerearth(1);
  site.match(verdictIn, at(practice));
  return site.resolve('123', verdictIn);
};

test('saves an accepted answer with what the problem says about itself', async () => {
  const asked = use('AC');
  assert.deepEqual(await resolve(), {
    platform: 'hackerearth', id: '123', number: null, slug: 'jumpingjack-488ce744', title: 'Movement in arrays', url: `https://www.hackerearth.com${practice}`,
    difficulty: 'Hard', topics: ['Backtracking', 'Recursion'], extension: 'py', code: 'a < b\n',
  } satisfies Submission);
  assert.deepEqual(asked, [['/response/submission-json/123/AJAX/', 'XMLHttpRequest'], ['/api/community/problems/algorithm/jumpingjack-488ce744/', null], ['/submission/123/', null]]);
});

test('a partly right or wrong answer is not saved', async () => {
  for (const result of ['PA', 'WA', 'CE']) {
    use(result);
    assert.equal(await resolve(), null);
  }
  use(null);
  await assert.rejects(resolve(), /did not return the verdict/);
});

test('reads the code box, and refuses a page it does not recognise', () => {
  assert.equal(codeFrom(page('<pre class="x"><span class="k">if</span> a &gt; b:</pre>')), 'if a > b:');
  assert.throws(() => codeFrom(page('<div class="locked-editorial">LOCKED</div>')), /hiding the code/);
  for (const other of ['', '<pre> </pre>', '<pre>one</pre><pre>two</pre>', '<pre><ol><li>x</li></ol></pre>']) assert.throws(() => codeFrom(page(other)), /did not return the accepted code/);
});
