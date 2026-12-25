#!/usr/bin/env node
// Copies accepted solutions from the three source repos into solutions/<platform>/<slug>/.
//
//   node scripts/import-solutions.mjs --from <folder holding leetcode-ops, geekforgeek-ops and hackerRank-ops> [--dry-run]
//
// Only facts are taken from the source READMEs: title, number, link, difficulty and topic tags. The problem
// statements in them belong to the platforms and are never copied. Files that already exist here are left
// alone, so hand-written READMEs and contributed solutions survive a second run. Other Python versions of a
// problem go into its alternates/ folder, and its README lists where each Python solution came from.
// Needs python3, which tells two versions of the same code apart from two different solutions.
import { execFileSync } from 'node:child_process';
import { existsSync, mkdirSync, readFileSync, readdirSync, writeFileSync } from 'node:fs';
import { basename, dirname, extname, join, relative } from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = join(dirname(fileURLToPath(import.meta.url)), '..');
const args = process.argv.slice(2);
const from = args[args.indexOf('--from') + 1], dry = args.includes('--dry-run');
if (!args.includes('--from') || !from) { console.error('Usage: node scripts/import-solutions.mjs --from <folder> [--dry-run]'); process.exit(1); }
const over = JSON.parse(readFileSync(join(ROOT, 'scripts/import-overrides.json'), 'utf8'));

const FILE = { '.py': 'solution.py', '.js': 'solution.js', '.java': 'Solution.java', '.cpp': 'solution.cpp', '.sql': 'solution.sql', '.sh': 'solution.sh' };
const walk = dir => readdirSync(dir, { withFileTypes: true }).flatMap(e => e.name === '.git' ? [] : e.isDirectory() ? walk(join(dir, e.name)) : [join(dir, e.name)]);
const cache = new Map(); // source files are asked for several times
const read = f => {
  if (!f.startsWith(from)) return existsSync(f) ? readFileSync(f, 'utf8') : '';
  if (!cache.has(f)) cache.set(f, existsSync(f) ? readFileSync(f, 'utf8') : '');
  return cache.get(f);
};
const slugify = s => s.normalize('NFKD').replace(/\p{M}/gu, '').toLowerCase().replace(/['’]/g, '').replace(/\+\+/g, 'pp').replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
const unescape = s => s.replace(/&amp;/g, '&').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&#39;/g, "'").replace(/&quot;/g, '"').replace(/\s+/g, ' ').trim();
const fromName = s => s.replace(/[_-]+/g, ' ').replace(/\s+/g, ' ').trim();
const titleCase = s => fromName(s).replace(/\b[a-z]/g, c => c.toUpperCase());
const uniq = a => [...new Set(a)];

// Platform tags, folded into the topics and patterns the site filters by.
const TOPIC = {
  array: 'Arrays', arrays: 'Arrays', string: 'Strings', strings: 'Strings', 'hash table': 'Hash', hash: 'Hash', map: 'Hash', math: 'Math', mathematics: 'Math', mathematical: 'Math',
  'number theory': 'Math', numbers: 'Math', combinatorics: 'Math', geometry: 'Geometry', matrix: 'Matrix', 'linked list': 'Linked list', tree: 'Trees', 'binary tree': 'Trees',
  'binary search tree': 'Trees', bst: 'Trees', 'graph theory': 'Graph', graph: 'Graph', 'heap (priority queue)': 'Heap', heap: 'Heap', greedy: 'Greedy', stack: 'Stack', queue: 'Queue',
  sorting: 'Sorting', 'binary search': 'Binary search', search: 'Searching', searching: 'Searching', 'bit manipulation': 'Bit manipulation', 'bit magic': 'Bit manipulation',
  'dynamic programming': 'Dynamic programming', backtracking: 'Backtracking', recursion: 'Recursion', design: 'Design', database: 'Databases', sql: 'Databases', shell: 'Shell', 'linux shell': 'Shell',
  trie: 'Trie', simulation: 'Simulation', 'game theory': 'Game theory', 'divide and conquer': 'Divide and conquer', 'pattern searching': 'Strings',
  introduction: 'Language basics', classes: 'Language basics', inheritance: 'Language basics', stl: 'Language basics', 'other concepts': 'Language basics', debugging: 'Language basics', cpp: 'Language basics',
  'c++': 'Language basics', java: 'Language basics', python: 'Language basics', 'python operators': 'Language basics', 'python loops': 'Language basics', 'pattern printing': 'Language basics',
  stacks: 'Stack', queues: 'Queue', 'sliding window': 'Arrays', 'text processing': 'Shell', bash: 'Shell',
};
// First match wins: the most telling tag names the pattern.
const PATTERN = [
  ['sliding window', 'Sliding window'], ['monotonic stack', 'Monotonic stack'], ['union-find', 'Union find'], ['topological sort', 'Topological sort'], ['two pointers', 'Two pointers'],
  ['prefix sum', 'Prefix sum'], ['trie', 'Trie'], ['segment tree', 'Segment tree'], ['binary indexed tree', 'Segment tree'], ['backtracking', 'Backtracking'], ['binary search', 'Binary search'],
  ['dynamic programming', 'Dynamic programming'], ['breadth-first search', 'BFS'], ['bfs', 'BFS'], ['depth-first search', 'DFS'], ['dfs', 'DFS'], ['heap (priority queue)', 'Heap'], ['heap', 'Heap'],
  ['bit manipulation', 'Bit tricks'], ['greedy', 'Greedy'], ['divide and conquer', 'Divide and conquer'], ['hash table', 'Hashing'], ['hash', 'Hashing'],
];
// Only used when a problem has no tags at all: topics its own title spells out.
const TITLE_TOPIC = [
  [/linked list/i, 'Linked list'], [/\b(tree|bst|trees)\b/i, 'Trees'], [/\b(string|strings|substring|palindrom\w*|anagrams?|vowels?|words?|characters?)\b/i, 'Strings'], [/\b(matrix|grid)\b/i, 'Matrix'],
  [/\b(array|arrays|subarrays?)\b/i, 'Arrays'], [/\bgraph\b/i, 'Graph'], [/\bstack\b/i, 'Stack'], [/\bqueue\b/i, 'Queue'], [/\bheap\b/i, 'Heap'], [/\bsort(ed|ing)?\b/i, 'Sorting'],
  [/\b(xor|bits?)\b/i, 'Bit manipulation'], [/\b(numbers?|digits?|primes?|factorials?|fibonacci|gcd|lcm|divisors?|divisib\w+|sum)\b/i, 'Math'],
];
const DIFF = { school: 'Easy', basic: 'Easy', easy: 'Easy', medium: 'Medium', hard: 'Hard', advanced: 'Hard', expert: 'Hard' };

// Title, link, difficulty and tags from any of the README styles in the source repos.
function meta(text) {
  const link = text.match(/^#+ \[(.+?)\]\(<?(https?:[^)>\s]+)/m) ?? text.match(/<h2><a href="([^"]+)">(.+?)<\/a>/);
  const html = link?.[0].startsWith('<h2');
  const heading = text.match(/^# (.+)$/m)?.[1];
  const title = unescape((html ? link[2] : link?.[1]) ?? heading ?? '').replace(/^\d+\. /, '');
  const url = (html ? link[1] : link?.[2]) ?? text.match(/\[(?:Problem statement|Problem|LeetCode problem)\]\(<?(https?:[^)>\s]+)/)?.[1];
  const diff = text.match(/Difficulty:?(?:\*\*)?:?\s*(\w+)|<h3>(\w+)<\/h3>|Difficulty-(\w+)-/);
  const list = k => text.match(new RegExp(`^\\*\\*${k}:\\*\\* *(.+)$`, 'm'))?.[1].split(',').map(s => s.trim().toLowerCase()) ?? [];
  return { title, url: url?.replace(/\?.*$/, ''), diff: DIFF[(diff?.[1] ?? diff?.[2] ?? diff?.[3] ?? '').toLowerCase()], tags: [...list('Topics'), ...list('Subdomain'), ...list('Domain')] };
}

// key -> { platform, folder, title, num, url, diff, tags, files }
const found = new Map();
const stats = { files: 0, empty: [], other: [], untitled: [] };
function add(platform, name, info, files) {
  const key = over.sameProblem[platform]?.[name] ?? name; // renamed on the platform since it was solved
  if (over.titles[`${platform}/${key}`]) info = { ...info, title: over.titles[`${platform}/${key}`] };
  const id = `${platform}/${key}`;
  const e = found.get(id) ?? { platform, key, tags: [], files: [] };
  for (const [k, v] of Object.entries(info)) if (k === 'tags') e.tags.push(...v); else e[k] ??= v || undefined;
  e.files.push(...files);
  found.set(id, e);
}
const isCode = f => extname(f) in FILE;
const inFolders = (repo, skip) => {
  const by = new Map();
  for (const f of walk(join(from, repo)).filter(isCode)) {
    const d = relative(join(from, repo), dirname(f));
    if (!skip(d)) by.set(d, [...(by.get(d) ?? []), f]);
  }
  return by;
};

function leetcode() {
  const base = join(from, 'leetcode-ops');
  const tags = {};
  for (const part of read(join(base, 'README.md')).split('# LeetCode Topics')[1]?.split(/\n## /).slice(1) ?? []) {
    const name = part.split('\n')[0].trim().toLowerCase();
    for (const [, d] of part.matchAll(/\| \[(\d{4}-[^\]]+)\]/g)) (tags[d] ??= []).push(name);
  }
  for (const d of readdirSync(join(base, 'Solutions'))) {
    const m = d.match(/^(\d+)-(.+)/);
    if (!m) continue;
    const i = meta(read(join(base, 'Solutions', d, 'README.md')));
    // A few pandas answers were saved as .txt.
    const files = walk(join(base, 'Solutions', d)).filter(f => isCode(f) || (extname(f) === '.txt' && /\bdef \w+\(/.test(read(f))));
    add('leetcode', +m[1], { num: +m[1], ...i, title: i.title || titleCase(m[2]), url: `https://leetcode.com/problems/${m[2]}/`, tags: [...(tags[d] ?? []), ...i.tags] }, files);
  }
  const byTitle = { 'Add Two Numbers': 2, 'Length of Last Word': 58 };
  for (const f of ['Python', 'Java'].flatMap(l => walk(join(base, 'Solutions', l))).filter(isCode)) {
    const name = basename(f, extname(f));
    let n = byTitle[name] ?? parseInt(name, 10);
    if (n === 356 && /reverseVowels/.test(read(f))) n = 345; // saved under the wrong number
    add('leetcode', n, { num: n }, [f]);
  }
  const byHand = join(base, '.codingops/manual-submissions');
  for (const f of existsSync(byHand) ? walk(byHand).filter(isCode) : []) add('leetcode', parseInt(basename(f), 10), {}, [f]);
}

function geeksforgeeks() {
  for (const [d, files] of inFolders('geekforgeek-ops', d => d.startsWith('Solutions'))) {
    const i = meta(read(join(from, 'geekforgeek-ops', d, 'README.md')));
    const top = d.split('/')[0];
    const title = (i.url ? i.title : '') || titleCase(basename(d).replace(/\d{4,}$/, ''));
    add('geeksforgeeks', slugify(title), { ...i, title, tags: i.tags.length || top === 'Automation' ? i.tags : [fromName(top).toLowerCase()] }, files);
  }
  for (const f of walk(join(from, 'geekforgeek-ops', 'Solutions')).filter(isCode)) {
    const title = fromName(basename(f, extname(f)));
    add('geeksforgeeks', slugify(title), { title, tags: extname(f) === '.cpp' ? ['cpp'] : [] }, [f]);
  }
}

function hackerrank() {
  const flat = /^(10 Days|30 [Dd]ays|Java$|Python$|SQL$)/;
  for (const [d, files] of inFolders('hackerRank-ops', d => flat.test(d))) {
    const i = meta(read(join(from, 'hackerRank-ops', d, 'README.md')));
    const parts = d.split('/').slice(0, -1).filter(p => !/^(Automation|Algorithms|Data Structures|CPP|Linux_Shell)$/.test(p));
    const title = i.title || titleCase(basename(d));
    add('hackerrank', slugify(title), { ...i, title, tags: i.tags.length ? i.tags : parts.map(p => fromName(p).toLowerCase()) }, files);
  }
  for (const [d, files] of inFolders('hackerRank-ops', d => !flat.test(d))) for (const f of files) {
    const name = fromName(basename(f, extname(f)));
    const day = d.match(/Day (\d+)$/)?.[1] ?? (d.startsWith('30') ? name.match(/^Day (\d+)/)?.[1] : null);
    if (d.startsWith('30')) {
      // The same challenge in several languages: only some files carry its name.
      const label = d.includes('/') ? name.replace(/ \d+$/, '') : name.replace(/^Day \d+\s*/, '');
      add('hackerrank', `30-days-${day}`, { day: +day, title: label && `30 Days of Code, Day ${day}: ${label[0].toUpperCase() + label.slice(1)}`, tags: ['cpp'] }, [f]);
    } else {
      const title = d.startsWith('10') ? `10 Days of JavaScript, ${name.replace(/^(Day \d+) /, '$1: ')}` : name[0].toUpperCase() + name.slice(1);
      add('hackerrank', slugify(title), { title, tags: [d === 'SQL' ? 'sql' : 'cpp'] }, [f]);
    }
  }
}
leetcode(); geeksforgeeks(); hackerrank();

// One clear solution per language: the latest accepted export, then the automation and session files, then the highest number.
const rank = f => {
  const n = basename(f, extname(f)), num = +(n.match(/_(\d+)$/)?.[1] ?? 0);
  return n.includes('_export_') ? 3000 + num : /_auto$/.test(n) ? 2000 : /_session$/.test(n) ? 1000 : num;
};
const outName = f => (extname(f) === '.txt' ? 'solution.py' : FILE[extname(f)]);
const tidy = text => text.replace(/\r\n?/g, '\n').replace(/[ \t]+$/gm, '').trim() + '\n';
const isJava = text => /^\s*(public\s+)?class\s+\w+\s*\{/m.test(text); // a few Java files were saved as .py
const originOf = f => (/_(auto|session)\.\w+$|\/Automation\/|\/\.codingops\//.test(f) ? 'automation' : 'unknown');
const quote = s => (/^[\w][^:#[\]{},"]*$/.test(s) ? s : JSON.stringify(s));
const ID = { leetcode: 'leetcode', geeksforgeeks: 'gfg', hackerrank: 'hackerrank' };

const byUrl = new Map(Object.entries(over.problems).filter(([, p]) => p.url).map(([id, p]) => [p.url, id]));
// A problem that has a hand-written title here may also exist under that title: join the two.
for (const [id, e] of found) {
  const title = over.problems[byUrl.get(e.url)]?.title, twin = title && `${e.platform}/${slugify(title)}`;
  if (!twin || twin === id || !found.has(twin)) continue;
  e.files.push(...found.get(twin).files);
  found.delete(twin);
}
let made = 0, codeFiles = 0, kept = 0, alternates = 0;
const count = {}, taken = new Set(), langs = {}, python = [];
for (const e of found.values()) {
  const pick = {};
  for (const f of e.files) {
    stats.files++;
    if (!read(f).trim()) { stats.empty.push(relative(from, f)); continue; }
    const out = outName(f);
    if (pick[out]) alternates++;
    if (!pick[out] || rank(f) > rank(pick[out])) pick[out] = f;
  }
  if (!Object.keys(pick).length) continue;
  const lc = e.platform === 'leetcode' ? over.leetcode[e.num] ?? {} : {};
  const hand = over.problems[byUrl.get(e.url)] ?? over.problems[`p-${ID[e.platform]}-${slugify(e.title ?? '')}`] ?? {};
  const title = hand.title ?? e.title ?? lc.title ?? (e.day != null ? `30 Days of Code, Day ${e.day}` : undefined);
  if (!title) { stats.untitled.push(e.key); continue; }
  const slug = e.platform === 'leetcode' ? (e.url?.match(/problems\/([^/]+)/)?.[1] ?? slugify(title)) : slugify(title);
  const tags = uniq(e.tags);
  let topics = hand.topics ?? lc.topics ?? uniq(tags.map(t => TOPIC[t]).filter(Boolean));
  if (!topics.length) topics = TITLE_TOPIC.filter(([re]) => re.test(title)).map(([, t]) => t);
  const info = {
    title, platform: e.platform, number: e.num, difficulty: hand.diff ?? e.diff ?? lc.diff, topics: topics.slice(0, 4),
    pattern: hand.pattern ?? PATTERN.find(([t]) => tags.includes(t))?.[1], time: hand.time,
    url: hand.url ?? e.url ?? (e.platform === 'leetcode' ? `https://leetcode.com/problems/${slug}/` : undefined),
  };
  const folder = (e.num ? String(e.num).padStart(4, '0') + '-' : '') + slug;
  const dir = join(ROOT, 'solutions', e.platform, folder);
  if (taken.has(dir)) throw new Error(`Two problems want ${dir}`);
  taken.add(dir);
  const front = Object.entries(info).filter(([, v]) => v !== undefined && v.length !== 0)
    .map(([k, v]) => `${k}: ${Array.isArray(v) ? `[${v.join(', ')}]` : typeof v === 'string' && k !== 'url' ? quote(v) : v}`).join('\n');
  const body = hand.summary ? `## Summary\n\n${hand.summary}\n` : '<!-- Imported without a write-up. Add Summary, Approach and Complexity sections: see CONTRIBUTING.md. -->\n';
  const write = (name, text) => {
    const to = join(dir, name);
    if (existsSync(to)) { kept++; return; }
    if (process.env.SHOW_NEW) console.log('new', relative(ROOT, to));
    if (!dry) { mkdirSync(dir, { recursive: true }); writeFileSync(to, text); }
    if (name !== 'README.md') codeFiles++;
  };
  write('README.md', `---\n${front}\n---\n\n${body}`);
  for (const [name, f] of Object.entries(pick)) { write(name, tidy(read(f))); langs[name] = (langs[name] ?? 0) + 1; }
  const versions = e.files.filter(f => outName(f) === 'solution.py' && read(f).trim() && !isJava(read(f))).sort((a, b) => rank(b) - rank(a));
  if (versions.length) python.push({ dir, versions, main: read(join(dir, 'solution.py')) || tidy(read(pick['solution.py'])) });
  made++; count[e.platform] = (count[e.platform] ?? 0) + 1;
}

// Two files are the same solution when they parse to the same program, whatever their comments and spacing.
const SAME = `import ast, json, sys
def key(code):
    try: return ast.dump(ast.parse(code))
    except (SyntaxError, ValueError): return ''.join(code.split())
print(json.dumps([key(c) for c in json.load(sys.stdin)]))`;
const texts = python.flatMap(p => [p.main, ...p.versions.map(f => tidy(read(f)))]);
const keys = JSON.parse(execFileSync('python3', ['-I', '-W', 'ignore', '-c', SAME], { input: JSON.stringify(texts), maxBuffer: 1 << 30 }));
const origins = { automation: 0, unknown: 0 };
let added = 0, at = 0;
for (const { dir, versions, main } of python) {
  const mainKey = keys[at++], same = new Map([[mainKey, []]]);
  for (const f of versions) { const k = keys[at++]; same.set(k, [...(same.get(k) ?? []), f]); }
  const to = join(dir, 'README.md'), text = read(to);
  if (dry ? /^solutions:/m.test(text) : !text || /^solutions:/m.test(text)) continue; // already listed
  if (isJava(main)) continue;
  const lines = [...same.values()].map((files, i) => {
    const file = i ? `alternates/solution_${i + 1}.py` : 'solution.py', origin = files.some(f => originOf(f) === 'automation') ? 'automation' : 'unknown';
    if (i) { added++; if (!dry) { mkdirSync(join(dir, 'alternates'), { recursive: true }); writeFileSync(join(dir, file), tidy(read(files[0]))); } }
    origins[origin]++;
    return `  - { file: ${file}, origin: ${origin} }`;
  });
  if (!dry) writeFileSync(to, text.replace(/^(---\n[\s\S]*?)\n---\n/, (_, front) => `${front}\nsolutions:\n${lines.join('\n')}\n---\n`));
}

const missing = Object.keys(over.problems).filter(id => { const [, p, ...s] = id.split('-'); const dir = { leetcode: 'leetcode', gfg: 'geeksforgeeks', hackerrank: 'hackerrank' }[p]; return ![...taken].some(t => t.includes(`/${dir}/`) && basename(t).replace(p === 'leetcode' ? /^\d+-/ : /^$/, '') === s.join('-')); });
console.log(`${dry ? '[dry run] ' : ''}${made} problems`, count);
console.log(`${codeFiles} code files written, ${kept} existing files kept, ${alternates} files were another version of the same language`, langs);
console.log(`${added} other Python versions added to alternates/. Python solutions by origin:`, origins);
if (stats.empty.length) console.log('Empty files skipped:', stats.empty);
if (stats.untitled.length) console.log('No title, skipped:', stats.untitled);
if (missing.length) console.log('Overrides that match no problem:', missing);
