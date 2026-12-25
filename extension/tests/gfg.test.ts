import assert from 'node:assert/strict';
import { test } from 'node:test';
import { gfg, toSubmission } from '../src/platforms/gfg.ts';

const page = new URL('https://www.geeksforgeeks.org/problems/adding-one2529/1');
const api = (path: string) => new URL(`https://practiceapi.geeksforgeeks.org/api/latest/${path}`);
const compile = api('problems/adding-one2529/submit/compile/');

/** Answers the submissions list with each of `lists` in turn, repeating the last. */
function useLists(...lists: { submission_id: string; exec_status: string }[][]) {
  globalThis.fetch = (async (input: string) => {
    if (input.endsWith('/submissions/user/')) return Response.json({ results: { submissions: lists.length > 1 ? lists.shift() : lists[0] } });
    if (input.includes('/problems/submissions/')) return Response.json({ user_code: `code ${input.split('/').at(-2)}`, language: 'cpp' });
    return Response.json({ results: { slug: 'adding-one2529', problem_name: 'Adding One to Array', difficulty: 'Easy', tags: { topic_tags: ['Arrays'] } } });
  }) as typeof fetch;
}
const old = { submission_id: 'old', exec_status: '1' };

test('each submit is followed, but not runs, results or contests', () => {
  const { match } = gfg();
  assert.equal(match(compile, page), 'adding-one2529#1');
  assert.equal(match(compile, page), 'adding-one2529#2');
  assert.equal(match(api('problems/adding-one2529/compile-sub-id/'), page), null);
  assert.equal(match(api('problems/submission/submit/result/'), page), null);
  assert.equal(match(compile, new URL('https://www.geeksforgeeks.org/contest/weekly-200/problems')), null);
});

test('waits for the new submission and never takes an older one', async () => {
  useLists([old], [old], [{ submission_id: 'new', exec_status: '0' }, old], [{ submission_id: 'new', exec_status: '1' }, old]);
  const detector = gfg(1);
  detector.match(api('problems/adding-one2529/metainfo/?slim=1'), page);
  assert.equal((await detector.resolve('', compile))?.code, 'code new');
});

test('a wrong answer syncs nothing', async () => {
  useLists([old], [{ submission_id: 'new', exec_status: '0' }, old]);
  const detector = gfg(1);
  detector.match(api('problems/adding-one2529/metainfo/'), page);
  assert.equal(await detector.resolve('', compile), null);
});

test('asks for a reload when it does not know what was there before', async () => {
  await assert.rejects(gfg(1).resolve('', compile), /Reload/);
});

test('reads languages given as a code or a label', () => {
  const ext = (language?: string, lang?: string) =>
    toSubmission({ submission_id: '1', lang }, { user_code: 'x', language }, { slug: 's', problem_name: 'S' }).extension;
  assert.deepEqual([ext('python3'), ext('C++ (17)'), ext('C (gcc 5.4)'), ext('C#'), ext('Java (21)'), ext(undefined, 'javascript')], ['py', 'cpp', 'c', 'cs', 'java', 'js']);
  assert.throws(() => ext('cobol'), /cobol/);
});
