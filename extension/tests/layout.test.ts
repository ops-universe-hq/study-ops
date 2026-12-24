import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { test } from 'node:test';
import { blobSha, planFiles, problemFolder } from '../src/layout.ts';
import { submission } from './helpers.ts';

test('names the folder with a four-digit number and the slug', () => {
  assert.equal(problemFolder(submission()), 'Solutions/0001-two-sum');
  assert.equal(problemFolder(submission({ number: 3945, slug: 'digit-frequency-score' })), 'Solutions/3945-digit-frequency-score');
});

test('refuses names that could leave the folder', async () => {
  for (const slug of ['../x', 'a/b', '', 'A b']) assert.throws(() => problemFolder(submission({ slug })));
  assert.throws(() => problemFolder(submission({ number: NaN })));
  await assert.rejects(planFiles(submission({ extension: 'py/../x' }), []));
});

test('blob hashes match Git, including non-ASCII text', async () => {
  for (const text of ['', 'int main() {}\n', '// café 😀\r\n']) {
    assert.equal(await blobSha(text), execFileSync('git', ['hash-object', '--stdin'], { input: text, encoding: 'utf8' }).trim());
  }
});

test('a new problem gets a numbered file and a README that links to the problem', async () => {
  const plan = await planFiles(submission(), []);
  assert.ok('files' in plan);
  assert.deepEqual(plan.files.map(f => f.path), ['Solutions/0001-two-sum/0001-two-sum_1.py', 'Solutions/0001-two-sum/README.md']);
  assert.equal(plan.files[1]!.content,
    '## [1. Two Sum](https://leetcode.com/problems/two-sum/)\n\n**Difficulty:** Easy  \n**Topics:** Array, Hash Table\n');
});

test('numbering continues across languages, and an unnumbered file counts as 1', async () => {
  const names = (list: string[]) => list.map(name => ({ name, sha: 'x' }));
  const next = async (list: string[]) => {
    const plan = await planFiles(submission(), names(list));
    return 'files' in plan && plan.files.map(f => f.path.split('/').at(-1));
  };
  assert.deepEqual(await next(['0001-two-sum.cpp', 'README.md']), ['0001-two-sum_2.py']);
  assert.deepEqual(await next(['0001-two-sum.cpp', '0001-two-sum_4.java', 'README.md']), ['0001-two-sum_5.py']);
  // Other tools leave names like these. They don't count, as in publish-solution.
  assert.deepEqual(await next(['0001-two-sum_auto.py', '0001-two-sum_session.py', 'README.md']), ['0001-two-sum_1.py']);
});

test('the same code in the same language is a duplicate, in another language it is not', async () => {
  const s = submission();
  const sha = await blobSha(s.code);
  assert.deepEqual(await planFiles(s, [{ name: '0001-two-sum_3.py', sha }]), { duplicate: 'Solutions/0001-two-sum/0001-two-sum_3.py' });
  assert.ok('files' in (await planFiles(s, [{ name: '0001-two-sum_3.txt', sha }])));
});
