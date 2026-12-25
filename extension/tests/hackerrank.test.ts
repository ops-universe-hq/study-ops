import assert from 'node:assert/strict';
import { test } from 'node:test';
import { hackerrank, isAccepted, toSubmission } from '../src/platforms/hackerrank.ts';

const page = new URL('https://www.hackerrank.com/challenges/even-tree/problem');
const api = (path: string) => new URL(`https://www.hackerrank.com/rest/contests/${path}`);

test('follows a result only after a submit', () => {
  const { match } = hackerrank();
  assert.equal(match(api('master/challenges/even-tree/submissions/5'), page), null, 'an old submission being viewed');
  assert.equal(match(api('master/challenges/even-tree/submissions/?offset=0&limit=10'), page), null, 'the submissions list');
  assert.equal(match(api('master/challenges/even-tree/submissions/5'), page), null, 'the list is not a submit');
  assert.equal(match(api('master/challenges/even-tree/submissions'), page), null);
  assert.equal(match(api('master/challenges/other/submissions/7'), page), null, 'a different problem');
  assert.equal(match(api('master/challenges/even-tree/submissions/6'), page), '6');
  assert.equal(match(api('master/challenges/even-tree/submissions/6'), page), '6', 'polling again');
  assert.equal(match(api('master/challenges/even-tree/submissions/5'), page), null);
});

test('ignores contests and test runs', () => {
  const { match } = hackerrank();
  match(api('hourrank-4/challenges/x/submissions'), page);
  assert.equal(match(api('hourrank-4/challenges/x/submissions/6'), page), null);
  match(api('master/challenges/x/compile_tests'), page);
  assert.equal(match(api('master/challenges/x/compile_tests/6'), page), null);
});

test('accepts only a full pass', () => {
  assert.equal(isAccepted({ status: 'Accepted', testcase_status: [1, 1] }), true);
  assert.equal(isAccepted({ status: 'Accepted', testcase_status: [1, 0] }), false);
  assert.equal(isAccepted({ status: 'Wrong Answer' }), false);
  assert.equal(isAccepted({}), false);
});

test('maps HackerRank data, with a home for problems that have no track', () => {
  const map = (over: object, language = 'cpp14') => toSubmission('6', { code: 'x', language }, { slug: 's', name: 'S', ...over });
  assert.deepEqual(map({ track: { track_name: 'C++', name: 'STL' } }).category, ['C++', 'STL']);
  assert.equal(map({}).extension, 'cpp');
  assert.deepEqual(map({ slug: 'text-processing-tr-3', track: null, languages: ['bash'] }, 'bash').category, ['Linux Shell', 'Text Processing']);
  assert.deepEqual(map({ slug: 'bash-tutorials---x', track: null, languages: ['bash'] }, 'bash').category, ['Linux Shell', 'Bash']);
  assert.deepEqual(map({ track: null, languages: ['c', 'cpp'] }).category, ['Other', 'General']);
  assert.throws(() => map({}, 'cobol'), /cobol/);
  assert.throws(() => toSubmission('6', { language: 'c' }, { slug: 's', name: 'S' }), /accepted code/);
});
