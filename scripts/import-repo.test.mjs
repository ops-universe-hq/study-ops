import assert from 'node:assert/strict';
import { mkdirSync, mkdtempSync, rmSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { dirname, join } from 'node:path';
import { test } from 'node:test';
import { add } from './add-solution.mjs';
import { count, onlyNew, read } from './import-repo.mjs';

function repository(files) {
  const root = mkdtempSync(join(tmpdir(), 'import-repo-'));
  for (const [path, text] of Object.entries(files)) { mkdirSync(dirname(join(root, path)), { recursive: true }); writeFileSync(join(root, path), text); }
  return root;
}

test('reads solutions, and leaves out secrets, unknown languages and pages it cannot place', () => {
  const root = repository({
    'README.md': '# Mine',
    'LeetCode/0001-two-sum/README.md': '## [1. Two Sum](https://leetcode.com/problems/two-sum/)\n\n**Difficulty:** Easy  \n**Topics:** Array, Hash Table\n',
    'LeetCode/0001-two-sum/0001-two-sum_1.py': 'print(1)',
    'LeetCode/0001-two-sum/0001-two-sum_2.py': `password = "Summer#2024"`,
    'LeetCode/0001-two-sum/0001-two-sum_1.zig': 'x',
    'GeeksforGeeks/Arrays/a-b/README.md': '## [A &amp; B](https://www.geeksforgeeks.org/problems/a-b1234/1?page=1)\n\n**Difficulty:** Basic\n',
    'GeeksforGeeks/Arrays/a-b/a-b_1.cpp': 'int x;',
    'Elsewhere/x/README.md': '## [X](https://example.com/x)',
  });
  try {
    const { rows, skipped } = read(root);
    assert.deepEqual(rows.leetcode.map(r => [r.title, r.number, r.difficulty, r.ext]), [['Two Sum', 1, 'Easy', '.py']]);
    assert.deepEqual(rows.geeksforgeeks.map(r => [r.title, r.url, r.difficulty]), [['A & B', 'https://www.geeksforgeeks.org/problems/a-b1234/1', 'Easy']]);
    assert.equal(skipped.length, 3);
    assert.match(skipped.join('\n'), /_2\.py,it looks like it has a password or key on line 1/);
    assert.doesNotMatch(skipped.join('\n'), /Summer/);
    // Two Sum is in the library already, so different code for it is left alone.
    assert.deepEqual(onlyNew('leetcode', rows.leetcode), []);
  } finally { rmSync(root, { recursive: true }); }
});

test('reads Codeforces and HackerEarth, and holds back a site the desktop app cannot show yet', () => {
  const root = mkdtempSync(join(tmpdir(), 'import-'));
  const put = (path, text) => { mkdirSync(dirname(join(root, path)), { recursive: true }); writeFileSync(join(root, path), text); };
  try {
    put('Codeforces/2242A-bigrams/README.md', '## [Bigrams](https://codeforces.com/problemset/problem/2242/A)\n\n**Difficulty:** 800  \n**Topics:** sortings, strings\n');
    put('Codeforces/2242A-bigrams/2242A-bigrams_1.py', 'print(1)\n');
    put('HackerEarth/jumpingjack-488ce744/README.md', '## [Movement in arrays](https://www.hackerearth.com/practice/a/b/c/practice-problems/algorithm/jumpingjack-488ce744/)\n\n**Difficulty:** Hard  \n**Topics:** Backtracking\n');
    put('HackerEarth/jumpingjack-488ce744/jumpingjack-488ce744_1.py', 'print(2)\n');
    const { rows } = read(root, new Map());
    assert.deepEqual(rows.codeforces.map(r => [r.title, r.url, r.difficulty, r.topics]), [['Bigrams', 'https://codeforces.com/problemset/problem/2242/A', undefined, ['Sorting', 'Strings']]]);
    assert.deepEqual(rows.hackerearth.map(r => [r.title, r.difficulty, r.topics]), [['Movement in arrays', 'Hard', ['Backtracking']]]);
    assert.equal(add('codeforces', rows.codeforces, { dry: true })[0].folder, 'solutions/codeforces/2242a-bigrams');
    assert.equal(add('hackerearth', rows.hackerearth, { dry: true })[0].folder, 'solutions/hackerearth/movement-in-arrays');
    const held = read(root);
    assert.deepEqual([held.rows.codeforces.length, held.rows.hackerearth.length, held.skipped.length], [1, 0, 1]);
  } finally { rmSync(root, { recursive: true }); }
});

test('updates only the numbers in the README', () => {
  const before = 'the library now holds 4,283 problems, in\n| [LeetCode](https://leetcode.com/) | 2,457 | On the site |\n| [Codeforces](https://codeforces.com/) | – | Coming soon |\n';
  assert.equal(count(before, { leetcode: 2460, geeksforgeeks: 1, hackerrank: 1, codechef: 1 }), before.replace('4,283', '2,463').replace('2,457', '2,460'));
  assert.match(count(before, { leetcode: 2460, codeforces: 40 }), /\(https:\/\/codeforces\.com\/\) \| 40 \| On the site \|/);
});
