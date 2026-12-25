import assert from 'node:assert/strict';
import { test } from 'node:test';
import { codechef, toSubmission } from '../src/platforms/codechef.ts';

const at = (path: string) => new URL(`https://www.codechef.com${path}`);
const poll = at('/api/ide/submit?solution_id=123');
const problem = { problem_code: 'FLOW001', problem_name: 'Add Two Numbers', difficulty_rating: '400', user_tags: ['Implementation'], computed_tags: ['Algorithms'] };
const languages = [{ id: '42', extension: 'cpp' }, { id: '47', extension: 'ktl' }];

test('follows practice submissions, not contests, runs or the submit itself', () => {
  const { match } = codechef();
  assert.equal(match(poll, at('/problems/FLOW001')), '123');
  assert.equal(match(poll, at('/practice/course/basics/LP1/problems/FLOW001')), '123');
  assert.equal(match(poll, at('/START120A/problems/FLOW001')), null);
  assert.equal(match(at('/api/ide/submit'), at('/problems/FLOW001')), null);
  assert.equal(match(at('/api/ide/run/all?solution_id=123'), at('/problems/FLOW001')), null);
});

/** Gives each verdict in turn. `undefined` is a submission that can't be read yet. */
function useVerdicts(...verdicts: (string | undefined)[]) {
  globalThis.fetch = (async (input: string) => {
    if (input.includes('submission-details')) {
      const result_code = verdicts.shift();
      return result_code ? Response.json({ data: { submitResult: { result_code }, other_details: { problemCode: 'FLOW001' } } }) : Response.json({}, { status: 404 });
    }
    if (input.includes('submission-code')) return Response.json({ data: { code: 'int main() {}', language: { id: 42 } } });
    return Response.json(input.includes('/languages/') ? { languages } : problem);
  }) as typeof fetch;
}

test('waits for the verdict, and a partial score does not count', async () => {
  useVerdicts(undefined, 'wait', 'accepted');
  assert.equal((await codechef(1).resolve('123', poll))?.code, 'int main() {}');
  for (const verdict of ['partial_accepted', 'wrong', 'compile']) {
    useVerdicts('wait', verdict);
    assert.equal(await codechef(1).resolve('123', poll), null);
  }
});

test('maps CodeChef data', () => {
  const map = (over: object, id: string | number = '42') => toSubmission('1', { code: 'x', language: { id } }, { ...problem, ...over }, languages);
  const s = map({});
  assert.deepEqual([s.slug, s.extension, s.difficulty, s.topics], ['FLOW001-add-two-numbers', 'cpp', '400', ['Implementation']]);
  assert.equal(map({ problem_name: 'Life, the Universe, and Everything!' }).slug, 'FLOW001-life-the-universe-and-everything');
  assert.equal(map({ problem_name: '???' }).slug, 'FLOW001');
  assert.equal(map({ difficulty_rating: '-1' }).difficulty, '');
  assert.deepEqual(map({ user_tags: null }).topics, ['Algorithms']);
  assert.equal(map({}, 47).extension, 'kt');
  assert.throws(() => map({}, 999), /999/);
});
