import assert from 'node:assert/strict';
import { test } from 'node:test';
import type { Submission } from '../src/types.ts';
import { codeforces, signedInAs, statusUrl } from '../src/platforms/codeforces.ts';
import { extensionFor } from '../src/platforms/languages.ts';

const entry = (over: object = {}) => ({
  id: 7, creationTimeSeconds: 1, programmingLanguage: 'PyPy 3-64', verdict: 'OK', author: { participantType: 'PRACTICE' },
  problem: { contestId: 2242, index: 'A', name: 'Bigrams', rating: 800, tags: ['sortings', 'strings'] }, ...over,
});
const page = '<pre id="program-source-text" class="prettyprint lang-py">if a &lt; b &amp;&amp; c:\r\n    print(&quot;x&quot;, &#39;&#1078;&#39;)</pre>';

/** Answers the API with each entry in turn. Undefined is a submission it doesn't list yet. */
function use(entries: (object | undefined)[], pages = [page]) {
  globalThis.fetch = (async (input: string | URL) => String(input).includes('/api/')
    ? Response.json({ status: 'OK', result: [entries.length > 1 ? entries.shift() : entries[0]].filter(Boolean) })
    : new Response(pages.length > 1 ? pages.shift() : pages[0])) as typeof fetch;
}
const resolve = () => codeforces(1).resolve('7', new URL(statusUrl('octo', 20)));

test('waits for the verdict, then reads the code from its page', async () => {
  use([undefined, entry({ verdict: undefined }), entry({ verdict: 'TESTING' }), entry()], ['<p>Try again</p>', page]);
  assert.deepEqual(await resolve(), {
    platform: 'codeforces', id: '7', number: null, slug: '2242A-bigrams', title: 'Bigrams', url: 'https://codeforces.com/problemset/problem/2242/A',
    difficulty: '800', topics: ['sortings', 'strings'], extension: 'py', code: 'if a < b && c:\n    print("x", \'ж\')',
  } satisfies Submission);
});

test('leaves out wrong answers, running contests and gyms', async () => {
  use([entry({ verdict: 'WRONG_ANSWER' })]);
  assert.equal(await resolve(), null);
  use([entry({ author: { participantType: 'CONTESTANT' } })]);
  assert.match(String(await resolve()), /in a contest/);
  use([entry({ problem: { contestId: 100500, index: 'A', name: 'X' } })]);
  assert.match(String(await resolve()), /gym/);
  use([entry({ author: { participantType: 'VIRTUAL' } })]);
  assert.equal((await resolve() as Submission).id, '7');
});

test('a page without the code is an error, not a solution', async () => {
  use([entry()], ['<title>Codeforces</title>']);
  await assert.rejects(resolve(), /Codeforces did not return/);
});

test('reads whose sign-in a page shows', () => {
  assert.equal(signedInAs('<a href="/profile/other">other</a> <a href="/profile/octo.cat">octo.cat</a>\n   | \n <a href="/12ab/logout">Logout</a>'), 'octo.cat');
  assert.equal(signedInAs('<a href="/profile/other">other</a> <a href="/enter?back=%2F">Enter</a> | <a href="/register">Register</a>'), null);
});

test('knows the languages both sites offer', () => {
  const names = {
    'Python 3': 'py', 'PyPy 3-64': 'py', 'C++17 (GCC 7-32)': 'cpp', 'GNU C++20 (64)': 'cpp', 'MS C++ 2017': 'cpp', CPP14: 'cpp', 'GNU C11': 'c', C: 'c', 'C (gcc 10.3)': 'c',
    'Java 21 64bit': 'java', 'JavaScript V8': 'js', 'JavaScript(Node.js)': 'js', 'Node.js 15.8.0 (64bit)': 'js', JAVASCRIPT_NODE: 'js', TypeScript: 'ts', 'Kotlin 1.9': 'kt',
    'C# 8': 'cs', '.NET Core C#': 'cs', 'Mono C#': 'cs', 'F#': 'fs', Go: 'go', 'Go 1.22.2': 'go', 'Rust 2021': 'rs', 'Objective-C': 'm', 'R(RScript)': 'r', 'D DMD32 v2.105.0': 'd',
    'PascalABC.NET 3.8.3': 'pas', 'Free Pascal 3.2.2': 'pas', 'Delphi 7': 'pas', 'Visual Basic': 'vb', 'Lisp (SBCL)': 'lisp', Clojure: 'clj', 'Ruby 3': 'rb', Bash: 'sh',
  };
  for (const [name, extension] of Object.entries(names)) assert.equal(extensionFor('Codeforces', name), extension, name);
  assert.throws(() => extensionFor('Codeforces', 'Befunge'), /Unknown Codeforces language: Befunge/);
});
