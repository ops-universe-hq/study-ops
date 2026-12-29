import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { test } from 'node:test';
import { blobSha, placeFor, planFiles as plan, problemFolder, readme, siteFolder, withoutId } from '../src/layout.ts';
import type { ExistingFile } from '../src/layout.ts';
import type { Submission } from '../src/types.ts';
import { submission } from './helpers.ts';

const planFiles = (s: Submission, existing: ExistingFile[]) => plan(s, problemFolder(s), existing);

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

const shell = submission({ platform: 'hackerrank', number: null, slug: 'bash-tutorials---lets-echo', title: "Let's Echo", category: ['Linux Shell', 'Text Processing'] });

test('HackerRank problems go in the folder the repository already uses', () => {
  const folders = ['CPP', 'CPP/STL', 'Linux_Shell', 'Linux_Shell/Text_Processing', 'Algorithms', 'Algorithms/Search', 'Algorithms/Search/gena', 'Automation', 'Automation/even-tree'];
  const at = (slug: string, category: [string, string]) => problemFolder({ ...shell, slug, category }, folders);
  assert.equal(at('new', ['Linux Shell', 'Text Processing']), 'Linux_Shell/Text_Processing/new');
  assert.equal(at('new', ['C++', 'STL']), 'CPP/STL/new');
  // A problem already filed somewhere stays there, whatever HackerRank calls its domain now.
  assert.equal(at('gena', ['Algorithms', 'Recursion']), 'Algorithms/Search/gena');
  // Folders that aren't Track/Domain/problem are left alone.
  assert.equal(at('even-tree', ['Algorithms', 'Graph Theory']), 'Algorithms/Graph Theory/even-tree');
  assert.equal(at('new', ['C++', 'Other Concepts']), 'CPP/Other Concepts/new');
  assert.equal(problemFolder({ ...shell, category: ['C++', 'A/../B'] }), 'CPP/AB/bash-tutorials---lets-echo');
  assert.throws(() => at('new', ['..', 'x']));
});

test('a HackerRank README names the domain and subdomain', () => {
  assert.equal(readme(shell), "## [Let's Echo](https://leetcode.com/problems/two-sum/)\n\n**Domain:** Linux Shell  \n**Subdomain:** Text Processing  \n**Difficulty:** Easy  \n**Topics:** Array, Hash Table\n");
});

test('GeeksforGeeks slugs lose their ID, and only their ID', () => {
  const cases = { 'adding-one2529': 'adding-one', 'who-will-win-1587115621': 'who-will-win', 'shortest-range-in-bst--141631': 'shortest-range-in-bst',
    'inverted-right-angletriangle-1605691171--104349': 'inverted-right-angletriangle', 'for-loop-2': 'for-loop-2', 'avl-tree-insertion': 'avl-tree-insertion', '1234': '1234' };
  for (const [slug, name] of Object.entries(cases)) assert.equal(withoutId(slug), name);
});

test('GeeksforGeeks problems go under a topic the repository already has', () => {
  const folders = ['Arrays', 'Arrays/adding-one', 'Linked_List', 'Hash', 'Hash/key-pair5616', 'Automation', 'Automation/odd-or-even3618', 'Mathematics', 'Mathematics/odd-or-even'];
  const at = (slug: string, topics: string[]) => problemFolder(submission({ platform: 'gfg', number: null, slug, topics }), folders);
  assert.equal(at('new-one4321', ['Linked List', 'two-pointer-algorithm']), 'Linked_List/new-one');
  assert.equal(at('new-one4321', ['Searching', 'Hash']), 'Hash/new-one');
  assert.equal(at('new-one4321', ['Bit Magic']), 'Bit_Magic/new-one');
  assert.equal(at('new-one4321', []), 'Other/new-one');
  assert.equal(at('adding-one2529', ['Mathematics']), 'Arrays/adding-one');
  assert.equal(at('key-pair5616', ['Arrays']), 'Hash/key-pair5616');
  // A folder under one of the problem's own topics beats a closer name elsewhere.
  assert.equal(at('odd-or-even3618', ['Mathematics']), 'Mathematics/odd-or-even');
  assert.equal(at('adding-one-2', ['Arrays']), 'Arrays/adding-one');
});

test('CodeChef problems are named by code and title', () => {
  const at = (slug: string) => problemFolder(submission({ platform: 'codechef', number: null, slug }));
  assert.equal(at('FLOW001-add-two-numbers'), 'Solutions/FLOW001-add-two-numbers');
  assert.equal(at('TEST'), 'Solutions/TEST');
  for (const slug of ['../X', 'X/y', 'X-', '']) assert.throws(() => at(slug));
});

test('Codeforces and HackerEarth problems sit directly in their site folder', () => {
  const at = (platform: 'codeforces' | 'hackerearth', slug: string) => problemFolder(submission({ platform, number: null, slug }));
  assert.equal(at('codeforces', '2242A-bigrams'), '2242A-bigrams');
  assert.equal(at('codeforces', '1234F2'), '1234F2');
  assert.equal(at('hackerearth', 'jumpingjack-488ce744'), 'jumpingjack-488ce744');
  for (const slug of ['A-x', '4A/x', '../4A', '']) assert.throws(() => at('codeforces', slug));
});

test('each site gets its own folder, except in an archive kept for that site alone', () => {
  const at = (over: Partial<Submission>, folders: string[], repo: string, shared = false) => {
    const s = submission(over);
    return placeFor(s, folders, siteFolder(s, folders, { repo, shared }));
  };
  const chef = { platform: 'codechef', number: null, slug: 'TEST' } as const;
  const gfg = { platform: 'gfg', number: null, slug: 'adding-one2529', topics: ['Arrays'] } as const;
  const old = ['Solutions', 'Solutions/0001-two-sum', 'Solutions/TEST'];
  assert.equal(at({}, [], 'octo/solutions'), 'LeetCode/0001-two-sum');
  assert.equal(at(chef, old, 'octo/solutions', true), 'CodeChef/TEST');
  assert.equal(at({}, old, 'octo/solutions'), 'LeetCode/0001-two-sum');
  assert.equal(at({ ...gfg, topics: ['Arrays'] }, ['LeetCode', 'LeetCode/adding-one', 'GeeksforGeeks', 'GeeksforGeeks/Hash', 'GeeksforGeeks/Hash/adding-one'], 'octo/x', true), 'GeeksforGeeks/Hash/adding-one');
  assert.equal(at({ ...shell }, [], 'octo/x', true), 'HackerRank/Linux Shell/Text Processing/bash-tutorials---lets-echo');
  // An archive named after its site carries on as it was, until another site joins it.
  assert.equal(at({}, old, 'octo/leetcode-ops'), 'Solutions/0001-two-sum');
  assert.equal(at({}, old, 'octo/leetcode-ops', true), 'LeetCode/0001-two-sum');
  assert.equal(at({}, [...old, 'leetcode'], 'octo/leetcode-ops'), 'leetcode/0001-two-sum');
});
