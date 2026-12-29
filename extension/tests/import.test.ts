import assert from 'node:assert/strict';
import { test } from 'node:test';
import { commitMany } from '../src/github/api.ts';
import { chefRows, IMPORTERS } from '../src/import/sites.ts';
import type { Site } from '../src/import/tab.ts';
import { alreadyThere } from '../src/layout.ts';
import { importDaily, importPast } from '../src/import/index.ts';
import { codechef } from '../src/platforms/codechef.ts';
import { timeLeft } from '../src/pages/past.ts';
import { waiting, type Solved } from '../src/storage.ts';
import { addPast, retry, sync } from '../src/sync.ts';
import { FakeGitHub } from './fake-github.ts';
import { submission, useFakeGitHub, useFakeStorage } from './helpers.ts';

(globalThis as any).GITHUB_CLIENT_ID = 'client';
(globalThis as any).CONSENT = [];
(globalThis as any).IMPORT_PAUSE = 0;
const DAY = 86_400_000;

/** A site that answers from a list of address endings, and with null for anything else. */
const site = (replies: Record<string, unknown>): Site => ({
  json: async (url: string) => find(replies, url),
  maybe: async (url: string) => find(replies, url),
  text: async (url: string, ok) => { const html = find(replies, url) ?? ''; assert.ok(ok(html), url); return html; },
});
const text = async () => '';
/** Without the part that changes each time. */
const find = (replies: Record<string, unknown>, url: string) => (Object.entries(replies).find(([end]) => url.replace(/&_=\d+$/, '').endsWith(end))?.[1] ?? null) as any;

test('LeetCode: lists every page of solved problems, and leaves out one from the last two hours', async () => {
  const slugs = Array.from({ length: 70 }, (_, i) => `p-${i}`);
  let timestamp = String((Date.now() - DAY) / 1000);
  const leetcode: Site = { text, maybe: async () => null, json: async (_, body: any) => {
    const v = body.variables;
    if (v.filters) return { data: { userProgressQuestionList: { totalNum: 70, questions: slugs.slice(v.filters.skip, v.filters.skip + 50).map(titleSlug => ({ titleSlug })) } } } as any;
    if (v.slug) return { data: { questionSubmissionList: { submissions: [{ id: '9', timestamp }] } } };
    return { data: { submissionDetails: { code: 'x', statusCode: 10, lang: { name: 'python3' }, question: { questionFrontendId: '1', title: 'P', titleSlug: 'p-1', difficulty: 'Easy', topicTags: [] } } } };
  } };
  assert.equal((await IMPORTERS.leetcode!.list(leetcode)).length, 70);
  assert.equal((await IMPORTERS.leetcode!.read(leetcode, { problem: 'p-1' }))!.submission.id, '9');
  timestamp = String(Date.now() / 1000);
  assert.equal(await IMPORTERS.leetcode!.read(leetcode, { problem: 'p-1' }), null);
  await assert.rejects(IMPORTERS.leetcode!.list({ text, maybe: async () => null, json: async () => ({ data: { userProgressQuestionList: null } }) as any }), /Sign in to LeetCode/);
});

test('HackerRank: keeps the newest accepted submission of each problem', async () => {
  const row = (id: number, slug: string, status: string) => ({ id, status, challenge: { slug } });
  const rank = site({
    'offset=0&limit=100': { total: 4, models: [row(4, 'a', 'Wrong Answer'), row(3, 'b', 'Accepted')] },
    'offset=2&limit=100': { total: 4, models: [row(2, 'a', 'Accepted'), row(1, 'a', 'Accepted')] },
    '/a/submissions/2': { model: { status: 'Accepted', testcase_status: [1], code: 'x', language: 'python3', created_at: 5 } },
    '/challenges/a': { model: { slug: 'a', name: 'A', track: { name: 'Warmup', track_name: 'Algorithms' } } },
  });
  assert.deepEqual(await IMPORTERS.hackerrank!.list(rank), [{ problem: 'b', id: '3' }, { problem: 'a', id: '2' }]);
  assert.equal((await IMPORTERS.hackerrank!.read(rank, { problem: 'a', id: '2' }))!.at, 5000);
  await assert.rejects(IMPORTERS.hackerrank!.list(site({ 'limit=100': { total: 0, models: [] } })), /sign in there/);
});

test('GeeksforGeeks: only solved problems count, and ones missing from the list are looked up', async () => {
  const data = useFakeStorage();
  const gfg = site({
    'status=solved&page=1': { is_logged_in: true, next: 2, results: [{ id: 1, slug: 'one', solved_status: 1 }, { id: 2, slug: 'two', solved_status: 0 }] },
    'status=solved&page=2': { is_logged_in: true, next: null, results: [{ id: 3, slug: 'three', solved_status: 1 }] },
    'user/solved/?pageMode=explore': { solved_problem_ids: [1, 3, '4'] },
    '/problems/4/': { results: { slug: 'four' } },
    'one/submissions/user/': { results: { submissions: [{ submission_id: 'w', exec_status: 0 }, { submission_id: 'ok', exec_status: 1, lang: 'cpp' }] } },
    'submissions/ok/': { user_code: 'x', language: 'cpp' },
    '/problems/one/': { results: { slug: 'one', problem_name: 'One' } },
  });
  // A daily run may only look up so many names, and a name is only looked up once.
  assert.deepEqual((await IMPORTERS.gfg!.list(gfg, 0)).map(p => p.problem), ['one', 'three']);
  assert.deepEqual((await IMPORTERS.gfg!.list(gfg)).map(p => p.problem), ['one', 'three', 'four']);
  assert.deepEqual(data.gfgNames, { 4: 'four' });
  assert.deepEqual((await IMPORTERS.gfg!.list(gfg, 0)).map(p => p.problem), ['one', 'three', 'four']);
  assert.equal((await IMPORTERS.gfg!.read(gfg, { problem: 'one' }))!.submission.id, 'ok');
  await assert.rejects(IMPORTERS.gfg!.list(site({ 'page=1': { is_logged_in: false, next: 2, results: [] } })), /Sign in/);
});

const chefRow = (code: string, title: string, id?: string) => `<tr ><td  title='${code}'><a href='/problems/${code}' title=''>${code}</a></td><td  title='(100)'><span title='${title}'style='x'></span></td><td>${id ? `<a href='/viewsolution/${id}'>View</a>` : "<a class='disabled'>View</a>"}</td></tr>`;

test('CodeChef: reads the activity table, and leaves out answers to recent contests', async () => {
  assert.deepEqual(chefRows(`<table><tr><th>Time</th></tr>${chefRow('A1', 'accepted', '7')}${chefRow('B', 'accepted')}`), [
    { problem: 'A1', id: '7', accepted: true }, { problem: 'B', id: undefined, accepted: true }]);
  const details = (id: string, practice: number, age: number) => ({ [`submission-details/${id}`]: { data: {
    submitResult: { result_code: 'accepted' }, other_details: { problemCode: 'A1', contestCode: 'START1', isPracticeContest: practice, submissionDate: Date.now() - age } } } });
  const chef = site({
    'contests/PRACTICE/problems/TEST': { user: { username: 'octo' } },
    'page=0&user_handle=octo': { max_page: 2, content: chefRow('A1', 'accepted', '7') + chefRow('C', 'wrong', '6') },
    'page=1&user_handle=octo': { max_page: 2, content: chefRow('A1', 'accepted', '5') + chefRow('D', 'accepted', '4') },
    ...details('7', 1, 0), ...details('8', 0, DAY), ...details('9', 0, 30 * DAY),
    'submission-code/7': { data: { code: 'x', language: { id: 1 } } }, 'submission-code/9': { data: { code: 'x', language: { id: 1 } } },
    'contests/START1/problems/A1': { problem_code: 'A1', problem_name: 'A One' }, // Only listed under its contest.
    'languages/A1': { languages: [{ id: '1', extension: 'py' }] },
  });
  assert.deepEqual(await IMPORTERS.codechef!.list(chef), [{ problem: 'A1', id: '7' }, { problem: 'D', id: '4' }]);
  const { submission: found } = (await IMPORTERS.codechef!.read(chef, { problem: 'A1', id: '7' }))!;
  assert.equal(IMPORTERS.codechef!.problem(found), 'A1');
  assert.equal(await IMPORTERS.codechef!.read(chef, { problem: 'A1', id: '8' }), null);
  assert.ok(await IMPORTERS.codechef!.read(chef, { problem: 'A1', id: '9' }));
});

test('Codeforces: keeps the newest accepted submission of each public problem, and leaves out recent contests', async () => {
  const entry = (id: number, contestId: number, index: string, over = {}) => ({ id, creationTimeSeconds: 5, programmingLanguage: 'Python 3', verdict: 'OK', author: { participantType: 'PRACTICE' }, problem: { contestId, index, name: 'A Name' }, ...over });
  const header = '<a href="/profile/octo">octo</a>\n | \n<a href="/0a1b/logout">Logout</a>';
  const now = Date.now() / 1000;
  const forces = site({
    '/help': header,
    'user.status?handle=octo': { status: 'OK', result: [entry(9, 4, 'A'), entry(8, 4, 'A'), entry(7, 5, 'B', { verdict: 'WRONG_ANSWER' }), entry(6, 100500, 'A')] },
    '/contest/4/submission/9': '<pre id="program-source-text" class="x">print(1 &lt; 2)</pre>',
  });
  const [only, ...rest] = await IMPORTERS.codeforces!.list(forces);
  assert.deepEqual([only!.problem, only!.id, rest], ['4A', '9', []]);
  const found = (await IMPORTERS.codeforces!.read(forces, only!))!;
  assert.deepEqual([found.at, found.submission.code, IMPORTERS.codeforces!.problem(found.submission)], [5000, 'print(1 < 2)', '4A']);
  const contest = { author: { participantType: 'CONTESTANT' } };
  assert.equal(await IMPORTERS.codeforces!.read(forces, { problem: '4A', entry: entry(9, 4, 'A', { ...contest, creationTimeSeconds: now }) }), null);
  assert.ok(await IMPORTERS.codeforces!.read(forces, { problem: '4A', entry: entry(9, 4, 'A', contest) }));
  await assert.rejects(IMPORTERS.codeforces!.list(site({ '/help': '<a href="/enter?back=%2F">Enter</a>' })), /Sign in to Codeforces/);
});

const earthRow = (id: number, slug: string, title: string, where = 'practice/a/b/c/practice-problems') => `<tr id="submission-row-${id}"><td class="x"><a href="/@octo">Octo</a></td><td><a href="/${where}/algorithm/${slug}/">T</a></td>
  <td class="medium-col"> <i title="${title} - 0.4 seconds"></i> </td><td class="medium-col tool-tip">0.4</td><td class="medium-col">C++17</td><td><a href="/submission/${id}/" data-livestamp="5">1 day ago</a></td></tr>`;

test('HackerEarth: reads every page of accepted practice submissions, and leaves out partial scores and challenges', async () => {
  const earth = site({
    '/community-header/api/header/': { is_logged_in: true, profile: { url: '/@octo' } },
    'user/octo/?result=AC&page=1': { data: `${earthRow(9, 'one-1a', 'Solution Accepted')}${earthRow(8, 'two', 'Partially Solved')}${earthRow(7, 'three', 'Solution Accepted', 'challenges/hiring/x')}<a data-gotopage="2">` },
    'user/octo/?result=AC&page=2': { data: `${earthRow(6, 'one-1a', 'Solution Accepted')}${earthRow(5, 'four', 'Solution Accepted')}` },
    '/problems/algorithm/one-1a/': { title: 'One', problem_data: { level: 'E', tags: 'Approved,Easy,Sorting' } },
    '/submission/9/': '<div class="submission-container x"><pre>int main() {}</pre></div> <!-- submission-container -->',
  });
  const list = await IMPORTERS.hackerearth!.list(earth);
  assert.deepEqual(list.map(p => [p.problem, p.id]), [['one-1a', '9'], ['four', '5']]);
  const { submission: found, at } = (await IMPORTERS.hackerearth!.read(earth, list[0]!))!;
  assert.deepEqual([at, found.slug, found.extension, found.difficulty, found.topics, found.code], [5000, 'one-1a', 'cpp', 'Easy', ['Sorting'], 'int main() {}']);
  await assert.rejects(IMPORTERS.hackerearth!.list(site({ '/header/': { is_logged_in: false } })), /Sign in to HackerEarth/);
  await assert.rejects(IMPORTERS.hackerearth!.list(site({ '/header/': { is_logged_in: true } })), /did not say which account/);
});

test('CodeChef: a verdict code it does not know means keep waiting, as on its own page', async () => {
  const codes = ['wait', 'running', 'accepted'];
  globalThis.fetch = (async (url: string) => Response.json(
    url.includes('submission-details') ? { data: { submitResult: { result_code: codes.shift() }, other_details: { problemCode: 'A1' } } }
      : url.includes('submission-code') ? { data: { code: 'x', language: { id: 1 } } }
        : url.includes('languages') ? { languages: [{ id: 1, extension: 'py' }] } : { problem_code: 'A1', problem_name: 'A One' })) as typeof fetch;
  const found = await codechef(1).resolve('7', new URL('https://www.codechef.com/api/ide/submit?solution_id=7'));
  assert.ok(found && typeof found === 'object');
  assert.equal(found.slug, 'A1-a-one');
});

const many = [1, 2, 3].map(n => submission({ id: String(n), number: n, slug: `p-${n}`, title: `P ${n}`, code: `code ${n}` }));

test('many past solutions become one commit, and a bad one does not stop the rest', async () => {
  const hub = new FakeGitHub({ 'README.md': 'mine', 'Solutions/0002-p-2/0002-p-2_1.py': 'code 2', 'Solutions/0002-p-2/README.md': 'notes' });
  useFakeGitHub(hub);
  hub.beforeUpdate = () => hub.push({ 'theirs.md': 'x' }, 'Their commit');
  const results = await commitMany(hub.token, hub.repo, [...many, submission({ number: null }), submission({ id: '5', number: 1, slug: 'p-1', code: 'other' })]);
  assert.deepEqual(results.map(r => r instanceof Error ? 'error' : r.status), ['synced', 'duplicate', 'synced', 'error', 'synced']);
  assert.deepEqual(hub.log.map(c => c.message), ['Add 3 past solutions', 'Their commit', 'Initial commit']);
  assert.equal(hub.files['Solutions/0001-p-1/0001-p-1_2.py'], 'other');
  assert.equal(hub.files['Solutions/0002-p-2/README.md'], 'notes');
  assert.equal(hub.files['theirs.md'], 'x');
});

test('GeeksforGeeks problems that share a name stay apart inside one commit', async () => {
  const hub = new FakeGitHub({ 'README.md': 'mine' });
  useFakeGitHub(hub);
  const gfg = (slug: string) => submission({ platform: 'gfg', id: slug, number: null, slug, topics: ['Arrays'], url: `https://www.geeksforgeeks.org/problems/${slug}/1` });
  const results = await commitMany(hub.token, hub.repo, [gfg('pair-sum1111'), gfg('pair-sum2222')]);
  assert.deepEqual(results.map(r => 'path' in r && r.path), ['GeeksforGeeks/Arrays/pair-sum/pair-sum_1.py', 'GeeksforGeeks/Arrays/pair-sum2222/pair-sum2222_1.py']);
});

test('a new solution goes to GitHub first, ahead of past ones that are waiting', async () => {
  const hub = new FakeGitHub({ 'README.md': 'mine' });
  useFakeGitHub(hub);
  const data = useFakeStorage({ auth: { kind: 'token', login: 'octo', token: hub.token }, repos: { leetcode: hub.repo } }) as { solved?: Solved[] };
  await addPast(many.map(submission => ({ submission, at: 1 })));
  await addPast([{ submission: { ...many[0]!, id: '99' }, at: 1 }]);
  assert.equal(data.solved!.length, 3);
  assert.equal((await sync(submission({ title: 'New' }))).status, 'synced');
  await retry();
  assert.equal((await waiting()).length, 0);
  assert.deepEqual(hub.log.map(c => c.message), ['Add 3 past solutions', 'Add accepted solution for New', 'Initial commit']);
});

test('the time left follows the pace so far', () => {
  const at = (have: number, minutes: number) => timeLeft({ state: 'running', total: 1026, have, from: { at: 0, have: 26 } }, minutes * 60_000);
  assert.equal(at(28, 1), ''); // Too early to say.
  assert.equal(at(526, 20), 'About 20 min left');
  assert.equal(at(126, 20), 'About 3 hours left');
  assert.equal(at(1020, 30), 'Less than a minute left');
});

test('finds what a repository already has, whichever way its folders are laid out', () => {
  const has = (platform: Parameters<typeof alreadyThere>[0], list: string[], paths: string[], repo = 'octo/solutions', shared = true) =>
    [...alreadyThere(platform, list, paths, { repo, shared })];
  assert.deepEqual(has('leetcode', ['two-sum', 'add', 'notes'], ['LeetCode/0001-two-sum/0001-two-sum_1.py', 'LeetCode/0003-notes/README.md', 'Other/0002-add/0002-add_1.py']), ['two-sum']);
  assert.deepEqual(has('leetcode', ['two-sum'], ['Solutions/0001-two-sum/0001-two-sum.py'], 'octo/leetcode-ops', false), ['two-sum']);
  assert.deepEqual(has('codechef', ['FLOW001', 'FLOW002'], ['CodeChef/FLOW001-add-two/FLOW001-add-two_2.cpp']), ['FLOW001']);
  assert.deepEqual(has('codeforces', ['4A', '4B'], ['Codeforces/4A-watermelon/4A-watermelon_1.py']), ['4A']);
  assert.deepEqual(has('hackerearth', ['one-1a', 'one'], ['HackerEarth/one-1a/one-1a_1.py']), ['one-1a']);
  assert.deepEqual(has('hackerrank', ['a-b', 'c'], ['HackerRank/Algorithms/Warmup/a-b/a-b_1.py']), ['a-b']);
  // One of two problems with the same name is there, and the folder doesn't say which.
  const arrays = ['GeeksforGeeks/Arrays/pair-sum/pair-sum_1.py', 'GeeksforGeeks/Arrays/adding-one/adding-one_1.py', 'GeeksforGeeks/Arrays/key3333/key3333_1.py'];
  assert.deepEqual(has('gfg', ['pair-sum1111', 'pair-sum2222', 'adding-one2529', 'key3333', 'key4444'], arrays), ['adding-one2529', 'key3333']);
});

/** LeetCode as the extension sees it through a tab. Says which problems were read. */
function leetcodeTab(slugs: string[], who = { username: 'octo' }) {
  const read: string[] = [];
  Object.assign((globalThis as any).chrome, {
    permissions: { contains: async () => true },
    runtime: { getPlatformInfo: async () => ({}) },
    tabs: { query: async () => [{ id: 1 }], sendMessage: async (_: number, { type, body }: any) => {
      if (type === 'ping') return true;
      const { query, variables: v } = JSON.parse(body);
      if (query.includes('studyOpsUser')) return { status: 200, text: JSON.stringify({ data: { userStatus: who } }) };
      const n = slugs.indexOf(v.slug) + 1;
      if (v.slug) read.push(v.slug);
      const data = v.filters ? { userProgressQuestionList: { totalNum: slugs.length, questions: slugs.slice(v.filters.skip, v.filters.skip + 50).map(titleSlug => ({ titleSlug })) } }
        : v.slug ? { questionSubmissionList: { submissions: [{ id: String(n), timestamp: '1700000000' }] } }
          : { submissionDetails: { code: `code ${v.id}`, statusCode: 10, lang: { name: 'python3' }, question: { questionFrontendId: String(v.id), title: 'P', titleSlug: slugs[v.id - 1], difficulty: 'Easy', topicTags: [] } } };
      return { status: 200, text: JSON.stringify({ data }) };
    } },
  });
  return read;
}
const problems = (n: number) => Array.from({ length: n }, (_, i) => `p-${i + 1}`);

test('a new browser reads only what the repository lacks, and sends it in few commits', async () => {
  const slugs = problems(130);
  const there = Object.fromEntries(slugs.slice(0, 10).map((s, i) => [`LeetCode/${String(i + 1).padStart(4, '0')}-${s}/${String(i + 1).padStart(4, '0')}-${s}_1.py`, 'old']));
  const hub = new FakeGitHub(there);
  useFakeGitHub(hub);
  const data = useFakeStorage({ auth: { kind: 'token', login: 'octo', token: hub.token }, repos: { leetcode: hub.repo } }) as any;
  const read = leetcodeTab(slugs);
  await importPast(['leetcode']);
  await retry();
  assert.deepEqual(read, slugs.slice(10));
  assert.deepEqual([data.imports.leetcode.have, data.imports.leetcode.total, data.imports.leetcode.there], [130, 130, 10]);
  assert.equal(data.solved.length, 120);
  assert.equal(Object.keys(hub.files).filter(f => f.endsWith('.py')).length, 130);
  assert.ok(hub.log.length <= 3, `${hub.log.length - 1} commits`);
  await importPast(['leetcode']);
  assert.equal(read.length, 120);
});

test('if GitHub cannot say what is there, everything is read', async () => {
  globalThis.fetch = (async () => { throw new TypeError('offline'); }) as typeof fetch;
  useFakeStorage({ auth: { kind: 'token', login: 'octo', token: 'x' }, repos: { leetcode: 'octo/x' } });
  const read = leetcodeTab(problems(3));
  await importPast(['leetcode']);
  await retry(); // Nothing is left running when the next test starts.
  assert.equal(read.length, 3);
});

test('the daily import is off by default, runs once a day, and stops at its limit', async () => {
  const slugs = problems(70);
  const data = useFakeStorage({ solved: [{ submission: submission({ slug: 'p-1', id: '1' }), at: 1 }] }) as any;
  const read = leetcodeTab(slugs);
  await importDaily();
  assert.equal(read.length, 0);
  data.daily = { on: true, last: Date.now() };
  await importDaily();
  assert.equal(read.length, 0);
  await importDaily(Date.now() + DAY);
  assert.equal(read.length, 50);
  assert.deepEqual(Object.keys(data.imports), ['leetcode']); // The other sites were never used.
  assert.match(data.imports.leetcode.note, /Daily limit reached, 19 left/);
  await importDaily(Date.now() + DAY);
  assert.equal(read.length, 50);
  await importPast(['leetcode']); // Refresh has no limit.
  assert.equal(read.length, 69);
});

test('GeeksforGeeks is asked for a current list every time, not a stored one', async () => {
  useFakeStorage();
  const asked: string[] = [];
  const json = async (url: string) => { asked.push(url); return (url.includes('status=solved') ? { is_logged_in: true, next: null, results: [] } : null) as any; };
  await IMPORTERS.gfg!.list({ text, json, maybe: json });
  assert.equal(asked.length, 2);
  for (const url of asked) assert.match(url, /&_=\d{13}$/);
});

test('another account on a site is only used once the user agrees', async () => {
  const data = useFakeStorage() as any;
  const who = { username: 'octo' };
  const read = leetcodeTab(problems(2), who);
  await importPast(['leetcode']);
  assert.equal(data.imports.leetcode.account, 'octo');
  data.solved = [];
  who.username = 'someone';
  await importPast(['leetcode'], { leetcode: 50 }); // As a daily run does.
  await importPast(['leetcode'], { leetcode: 50 });
  assert.equal(read.length, 2);
  assert.match(data.imports.leetcode.note, /signed in as someone, but it was octo last time/);
  await importPast(['leetcode']);
  assert.equal(read.length, 4);
  assert.equal(data.imports.leetcode.account, 'someone');
});
