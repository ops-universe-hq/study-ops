import assert from 'node:assert/strict';
import { test } from 'node:test';
import { isAccepted, leetcode, toSubmission } from '../src/platforms/leetcode.ts';

const match = (request: string, page = 'https://leetcode.com/problems/two-sum/') => leetcode.match(new URL(request), new URL(page));

test('recognises the verdict request of a real submission only', () => {
  assert.equal(match('https://leetcode.com/submissions/detail/1234567/check/'), '1234567');
  assert.equal(match('https://leetcode.com/submissions/detail/1234567/v2/check/'), '1234567');
  assert.equal(match('https://leetcode.com/submissions/detail/a1b2-c3/v2/check/'), 'a1b2-c3');
  assert.equal(match('https://leetcode.com/submissions/detail/runcode_1700000000.1_abc/check/'), null);
  assert.equal(match('https://leetcode.com/problems/two-sum/submissions/1234567/'), null);
  assert.equal(match('https://example.com/submissions/detail/1234567/check/'), null);
});

test('ignores submissions made on a contest page', () => {
  assert.equal(match('https://leetcode.com/submissions/detail/1/check/', 'https://leetcode.com/contest/weekly-contest-500/problems/x/'), null);
});

test('waits for every judging step, and accepts only an accepted verdict', () => {
  for (const state of ['PENDING', 'STARTED', 'PREPARING', 'COMPILING', 'RUNNING_TESTS']) assert.equal(isAccepted({ state }), null);
  assert.equal(isAccepted({ state: 'SUCCESS', status_code: 10, ai_state: 'STARTED' }), null);
  assert.equal(isAccepted({ state: 'SUCCESS', status_code: 10, ai_state: 'SUCCESS' }), true);
  assert.equal(isAccepted({ state: 'SUCCESS', status_code: 10, compare_result: '111' }), true);
  assert.equal(isAccepted({ state: 'SUCCESS', status_code: 10, compare_result: '110' }), false);
  assert.equal(isAccepted({ state: 'SUCCESS', status_code: 11 }), false);
  assert.equal(isAccepted({ state: 'FAILURE' }), false);
  assert.equal(isAccepted({}), false);
});

test('maps LeetCode data, and refuses a language it does not know', () => {
  const question = { questionFrontendId: '1', title: 'Two Sum', titleSlug: 'two-sum', difficulty: 'Easy', topicTags: [{ name: 'Array' }] };
  const s = toSubmission('9', { code: 'x', statusCode: 10, lang: { name: 'python3' }, question });
  assert.deepEqual([s.number, s.extension, s.topics, s.url], [1, 'py', ['Array'], 'https://leetcode.com/problems/two-sum/']);
  assert.throws(() => toSubmission('9', { code: 'x', statusCode: 10, lang: { name: 'cobol' }, question }), /cobol/);
});
