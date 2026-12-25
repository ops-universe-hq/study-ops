// node --test scripts/     Each test works on a small temporary copy, never on the real library.
import assert from 'node:assert/strict';
import { spawnSync } from 'node:child_process';
import { cpSync, existsSync, mkdirSync, mkdtempSync, readFileSync, readdirSync, realpathSync, rmSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { dirname, join } from 'node:path';
import { after, beforeEach, test } from 'node:test';
import { fileURLToPath } from 'node:url';

const HERE = dirname(fileURLToPath(import.meta.url));
const made = [];
let root;
const put = (f, text) => { mkdirSync(dirname(join(root, f)), { recursive: true }); writeFileSync(join(root, f), text); };
const get = f => readFileSync(join(root, f), 'utf8');
const run = (args, input = '') => spawnSync(process.execPath, [join(root, 'scripts/add-solution.mjs'), ...args], { input, encoding: 'utf8' });
const save = (platform, ...rows) => { const r = run([platform, '--json'], JSON.stringify(rows)); assert.equal(r.status, 0, r.stderr); return JSON.parse(r.stdout); };
const files = () => readdirSync(join(root, 'solutions'), { recursive: true, withFileTypes: true }).filter(e => e.isFile()).map(e => join(e.parentPath, e.name)).sort().map(f => [f, readFileSync(f, 'utf8')]);
const row = (more = {}) => ({ title: 'New One', url: 'https://www.hackerrank.com/challenges/new-one/problem', difficulty: 'Easy', code: 'print(1)\n', origin: 'automation', ...more });

beforeEach(() => {
  root = realpathSync(mkdtempSync(join(tmpdir(), 'add-solution-')));
  made.push(root);
  cpSync(join(HERE, 'add-solution.mjs'), join(root, 'scripts/add-solution.mjs'));
  cpSync(join(HERE, '../website/scripts/build-data.mjs'), join(root, 'website/scripts/build-data.mjs'));
  cpSync(join(HERE, '../website/src/data/live.json'), join(root, 'website/src/data/live.json'));
  put('solutions/hackerrank/plus-minus/README.md', '---\ntitle: Plus Minus\nplatform: hackerrank\nurl: https://www.hackerrank.com/challenges/plus-minus/problem\nsolutions:\n  - { file: solution.py, origin: unknown }\n---\n\n## Summary\n\nMine.\n');
  put('solutions/hackerrank/plus-minus/solution.py', 'print("old")\n');
  put('solutions/hackerrank/no-link/README.md', '---\ntitle: "No Link!"\nplatform: hackerrank\n---\n');
  put('solutions/hackerrank/no-link/solution.js', 'console.log(1)\n');
  put('solutions/leetcode/0001-two-sum/README.md', '---\ntitle: Two Sum\nplatform: leetcode\nnumber: 1\nurl: https://leetcode.com/problems/two-sum/\nwanted: true\n---\n');
});
after(() => made.forEach(d => rmSync(d, { recursive: true, force: true })));

test('a new problem gets its own folder with an origin label', () => {
  const [r] = save('hackerrank', row());
  assert.deepEqual([r.folder, r.file, r.status], ['solutions/hackerrank/new-one', 'solution.py', 'new problem']);
  assert.equal(get('solutions/hackerrank/new-one/README.md'), '---\ntitle: New One\nplatform: hackerrank\ndifficulty: Easy\nurl: https://www.hackerrank.com/challenges/new-one/problem\nsolutions:\n  - { file: solution.py, origin: automation }\n---\n\n<!-- Saved without a write-up. Add Summary, Approach and Complexity sections: see CONTRIBUTING.md. -->\n');
});
test('different code goes into alternates and leaves the first solution alone', () => {
  const link = 'https://www.hackerrank.com/challenges/plus-minus/problem?isFullScreen=true';
  save('hackerrank', row({ title: 'Renamed', url: link, code: 'print("two")' }));
  const [r] = save('hackerrank', row({ title: 'Renamed', url: link, code: 'print("three")' }));
  assert.equal(r.file, 'alternates/solution_3.py');
  assert.equal(get('solutions/hackerrank/plus-minus/solution.py'), 'print("old")\n');
  assert.equal(get('solutions/hackerrank/plus-minus/alternates/solution_2.py'), 'print("two")\n');
  assert.match(get('solutions/hackerrank/plus-minus/README.md'), /title: Plus Minus[\s\S]*solution_2\.py, origin: automation[\s\S]*solution_3\.py[\s\S]*## Summary\n\nMine\./);
});
test('the same code twice changes nothing', () => {
  const before = files();
  const [r] = save('hackerrank', row({ title: 'Plus Minus', url: 'https://www.hackerrank.com/challenges/plus-minus/problem', code: 'print("old")  \r\n\r\n' }));
  assert.equal(r.status, 'already there');
  assert.deepEqual(files(), before);
});
test('a problem without a link is found by its title, and gets the link', () => {
  const [r] = save('hackerrank', row({ title: 'No link', url: 'https://www.hackerrank.com/challenges/something-else/problem' }));
  assert.equal(r.folder, 'solutions/hackerrank/no-link');
  assert.equal(r.status, 'first in this language');
  assert.match(get('solutions/hackerrank/no-link/README.md'), /url: .*something-else/);
});
test('the same title with a different link is a different problem', () => {
  const [r] = save('hackerrank', row({ title: 'Plus Minus', url: 'https://www.hackerrank.com/challenges/plus-minus-2/problem' }));
  assert.equal(r.folder, 'solutions/hackerrank/plus-minus-2');
});
test('links that differ only in their last part are different problems', () => {
  save('hackerrank', row({ title: 'First', url: 'https://www.hackerrank.com/contest/1/a' }));
  const [r] = save('hackerrank', row({ title: 'Second', url: 'https://www.hackerrank.com/contest/1/b' }));
  assert.equal(r.folder, 'solutions/hackerrank/second');
});
test('solving a wanted problem removes the wanted mark', () => {
  const [r] = save('leetcode', row({ title: 'Two Sum', number: 1, url: 'https://leetcode.com/problems/two-sum/description/' }));
  assert.equal(r.folder, 'solutions/leetcode/0001-two-sum');
  assert.doesNotMatch(get('solutions/leetcode/0001-two-sum/README.md'), /wanted/);
});
test('a numbered problem gets a numbered folder', () => {
  const [r] = save('leetcode', row({ title: 'Pow(x, n)', number: 50, url: 'https://leetcode.com/problems/powx-n/' }));
  assert.equal(r.folder, 'solutions/leetcode/0050-powx-n');
  assert.match(get('solutions/leetcode/0050-powx-n/README.md'), /title: "Pow\(x, n\)"/);
});
test('two answers to one new problem in the same batch share a folder', () => {
  const r = save('hackerrank', row(), row({ code: 'print(2)' }), row());
  assert.deepEqual(r.map(x => [x.folder.split('/').pop(), x.file, x.status]), [['new-one', 'solution.py', 'new problem'], ['new-one', 'alternates/solution_2.py', 'another version'], ['new-one', 'solution.py', 'already there']]);
});
test('a failed check puts every file back', () => {
  put('solutions/hackerrank/broken/README.md', '---\ntitle: Broken\nplatform: wrong\nwanted: true\n---\n');
  const before = files(), r = run(['hackerrank', '--json'], JSON.stringify([row(), row({ title: 'Plus Minus', url: 'https://www.hackerrank.com/challenges/plus-minus/problem' })]));
  assert.equal(r.status, 1);
  assert.match(r.stderr, /Nothing was saved[\s\S]*platform must be hackerrank/);
  assert.deepEqual(files(), before);
  assert.ok(!existsSync(join(root, 'solutions/hackerrank/new-one')) && !existsSync(join(root, 'solutions/hackerrank/plus-minus/alternates')));
});
test('a platform the site does not know is refused', () => {
  const r = run(['madeup', '--json'], JSON.stringify([row()]));
  assert.equal(r.status, 1);
  assert.match(r.stderr, /add its platform to website\/scripts\/build-data\.mjs/);
  assert.ok(!existsSync(join(root, 'solutions/madeup')));
});
test('one bad row means none are saved', () => {
  const before = files();
  for (const bad of [{ code: ' ' }, { title: '' }, { url: 'http://x.y' }, { difficulty: 'Expert' }, { ext: '.rb' }, { title: '../..' }]) {
    const r = run(['hackerrank', '--json'], JSON.stringify([row(), row(bad)]));
    assert.equal(r.status, 1, JSON.stringify(bad));
    assert.deepEqual(files(), before);
  }
});
test('by hand: one file, labelled manual, and a dry run saves nothing', () => {
  put('mine.js', 'console.log(2)\n');
  const args = ['hackerrank', '--title', 'By Hand', '--url', 'https://www.hackerrank.com/challenges/by-hand/problem', '--difficulty', 'Medium', join(root, 'mine.js')];
  const before = files();
  assert.match(run([...args, '--dry-run']).stdout, /\[dry run\] new problem: solutions\/hackerrank\/by-hand\/solution\.js/);
  assert.deepEqual(files(), before);
  assert.equal(run(args).status, 0);
  assert.match(get('solutions/hackerrank/by-hand/README.md'), /solution\.js, origin: manual/);
});
test('--known lists what is there', () => {
  assert.deepEqual(JSON.parse(run(['leetcode', '--known']).stdout), [{ folder: '0001-two-sum', title: 'Two Sum', url: 'https://leetcode.com/problems/two-sum/', number: 1, wanted: true }]);
});
