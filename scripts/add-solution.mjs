// Saves accepted solutions into solutions/, for any platform. Used by the automation and by hand.
//
//   node scripts/add-solution.mjs <platform> --title "Two Sum" --url https://… --difficulty Easy solution.py
//   node scripts/add-solution.mjs <platform> --json < rows.json     several at once: [{title, url, code, …}]
//   node scripts/add-solution.mjs <platform> --known                what the library already has, as JSON
//
// It never replaces a solution: code that is already there is skipped, and different code goes into alternates/.
// The library's own check runs afterwards. If that fails, every file is put back as it was.
import { execFileSync } from 'node:child_process';
import { existsSync, mkdirSync, readFileSync, readdirSync, rmdirSync, rmSync, writeFileSync } from 'node:fs';
import { dirname, extname, join, relative } from 'node:path';
import { fileURLToPath } from 'node:url';
import { parseArgs } from 'node:util';

const ROOT = join(dirname(fileURLToPath(import.meta.url)), '..');
export const FILE = { '.py': 'solution.py', '.js': 'solution.js', '.java': 'Solution.java', '.cpp': 'solution.cpp', '.sql': 'solution.sql', '.sh': 'solution.sh' };
const FIELDS = ['title', 'platform', 'number', 'difficulty', 'topics', 'pattern', 'time', 'space', 'url', 'wanted', 'solutions'];
const FRONT = /^---\n([\s\S]*?)\n---\n/;

const slugify = s => s.normalize('NFKD').replace(/\p{M}/gu, '').toLowerCase().replace(/['’]/g, '').replace(/\+\+/g, 'pp').replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
const plainTitle = s => slugify(s).replace(/-/g, '');
const tidy = text => text.replace(/\r\n?/g, '\n').replace(/[ \t]+$/gm, '').trim() + '\n';
const quote = s => (/^[\w][^:#[\]{},"]*$/.test(s) && s.trim() === s ? s : JSON.stringify(s));
// A problem's address without the parts that vary: /problems/two-sum/description/?tab=1 is /problems/two-sum.
const address = url => {
  const { host, pathname } = new URL(url);
  return host + pathname.toLowerCase().replace(/\/+$/, '').replace(/\/(description|problem)$/, '').replace(/^(\/problems\/[^/]+)\/\d$/, '$1');
};
const sameLink = (a, b) => address(a) === address(b);
const linkSlug = url => (url ? address(url).match(/\/([a-z0-9-]{3,})$/)?.[1] : undefined);

export function library(platform) {
  const base = join(ROOT, 'solutions', platform);
  if (!existsSync(base)) return [];
  return readdirSync(base, { withFileTypes: true }).filter(e => e.isDirectory() && existsSync(join(base, e.name, 'README.md'))).map(e => {
    const front = readFileSync(join(base, e.name, 'README.md'), 'utf8').replace(/\r\n/g, '\n').match(FRONT)?.[1] ?? '';
    const get = k => { const v = front.match(new RegExp(`^${k}:[ \\t]*(.+)$`, 'm'))?.[1].trim(); return v?.startsWith('"') ? JSON.parse(v) : v; };
    return { folder: e.name, title: get('title') ?? '', url: get('url') ?? null, number: get('number') ? +get('number') : null, wanted: get('wanted') === 'true' };
  });
}

function clean(row, platform) {
  const at = `"${row?.title ?? 'untitled'}"`;
  const bad = (test, why) => { if (test) throw new Error(`${at}: ${why}`); };
  bad(typeof row?.title !== 'string' || !slugify(row.title) || /[\r\n]/.test(row.title), 'needs a one-line title');
  bad(typeof row.code !== 'string' || !row.code.trim(), 'has no code');
  bad(row.url && !/^https:\/\/[^\s"]+$/.test(row.url), 'the link must start with https://');
  bad(row.difficulty && !/^(Easy|Medium|Hard)$/.test(row.difficulty), 'difficulty must be Easy, Medium or Hard');
  bad(row.number != null && !/^\d+$/.test(row.number), 'number must be a whole number');
  bad((row.topics ?? []).some(t => !/^[\w][\w .+-]*$/.test(t)), 'topics may only hold letters, digits and spaces');
  const ext = row.ext ?? '.py';
  bad(!FILE[ext], `${ext} is not a language the library uses`);
  return { ...row, platform, ext, title: row.title.trim(), number: row.number != null ? +row.number : null, code: tidy(row.code), origin: row.origin ?? 'manual' };
}

// Link first, then the site's number, then the folder name, then the title. A name or title only counts when the links
// don't disagree, so a solution is never added to a different problem that happens to share a title.
function find(known, row) {
  const free = p => !p.url || !row.url || sameLink(p.url, row.url);
  const names = [slugify(row.title), row.slug, linkSlug(row.url)].filter(Boolean);
  return (row.url && known.find(p => p.url && sameLink(p.url, row.url)))
    || (row.number != null && known.find(p => p.number === row.number))
    || known.find(p => free(p) && names.includes(p.number != null ? p.folder.replace(/^\d+-/, '') : p.folder))
    || known.find(p => free(p) && plainTitle(p.title) === plainTitle(row.title));
}

function setFront(text, set, drop = []) {
  const [, front] = text.match(FRONT) ?? [];
  if (front === undefined) throw new Error('its README.md has no details block at the top');
  const lines = front.split('\n').filter(l => l && !drop.some(k => l.startsWith(`${k}:`)));
  for (const [k, v] of Object.entries(set)) {
    if (v == null || v.length === 0 || lines.some(l => l.startsWith(`${k}:`))) continue;
    const later = lines.findIndex(l => FIELDS.indexOf(l.match(/^(\w+):/)?.[1]) > FIELDS.indexOf(k));
    const line = `${k}: ${Array.isArray(v) ? `[${v.join(', ')}]` : typeof v === 'string' && k !== 'url' ? quote(v) : v}`;
    lines.splice(later < 0 ? lines.length : later, 0, line);
  }
  return text.replace(FRONT, () => `---\n${lines.join('\n')}\n---\n`);
}
function listFile(text, file, origin) {
  return text.replace(FRONT, (_, front) => {
    const has = /^solutions:/m.test(front);
    return `---\n${front}${has ? '' : '\nsolutions:'}\n  - { file: ${file}, origin: ${origin} }\n---\n`;
  });
}

export function add(platform, input, { dry = false, check = true } = {}) {
  if (!/^[a-z0-9]+$/.test(platform ?? '')) throw new Error('Name a platform, for example leetcode');
  const base = join(ROOT, 'solutions', platform), known = library(platform);
  const writes = new Map(); // nothing touches the disk until every row is planned
  const read = f => writes.get(f) ?? (existsSync(f) ? readFileSync(f, 'utf8').replace(/\r\n/g, '\n') : null);
  const results = input.map(raw => {
    const row = clean(raw, platform);
    let p = find(known, row), isNew = !p;
    if (isNew) {
      const number = row.number != null ? `${String(row.number).padStart(4, '0')}-` : '';
      // A numbered problem is named after its link, like the rest of its library.
      // A CodeChef problem has a code in its link: FLOW001 goes in flow001-add-two-numbers.
      // A Codeforces one has its contest and letter: /problem/2242/A goes in 2242a-bigrams.
      const forces = platform === 'codeforces' && row.url && address(row.url).match(/\/(\d+)\/([a-z0-9]+)$/);
      const names = forces ? [`${forces[1]}${forces[2]}-${slugify(row.title)}`] : platform === 'codechef' && linkSlug(row.url) ? [`${slugify(linkSlug(row.url))}-${slugify(row.title)}`] : (number ? [linkSlug(row.url), slugify(row.title)] : [slugify(row.title), linkSlug(row.url)]).filter(Boolean).map(n => number + slugify(n));
      const folder = names.find(n => !known.some(k => k.folder === n) && !existsSync(join(base, n)));
      if (!folder) throw new Error(`"${row.title}": the folder name ${names[0]} is taken by a different problem`);
      p = { folder, title: row.title, url: row.url ?? null, number: row.number, wanted: false };
      known.push(p);
      writes.set(join(base, folder, 'README.md'), setFront('---\n\n---\n\n<!-- Saved without a write-up. Add Summary, Approach and Complexity sections: see CONTRIBUTING.md. -->\n', {
        title: row.title, platform, number: row.number, difficulty: row.difficulty, topics: row.topics?.slice(0, 4), url: row.url,
      }));
    }
    const dir = join(base, p.folder), main = FILE[row.ext], page = join(dir, 'README.md');
    const others = [...new Set([...(existsSync(join(dir, 'alternates')) ? readdirSync(join(dir, 'alternates')) : []),
      ...[...writes.keys()].filter(f => dirname(f) === join(dir, 'alternates')).map(f => f.slice(dirname(f).length + 1))])].filter(f => extname(f) === row.ext);
    const at = `solutions/${platform}/${p.folder}`;
    const same = [main, ...others.map(f => `alternates/${f}`)].find(f => { const t = read(join(dir, f)); return t !== null && tidy(t) === row.code; });
    if (same) return { title: row.title, folder: at, file: same, status: 'already there' };
    const file = read(join(dir, main)) === null ? main : `alternates/solution_${Math.max(1, ...others.map(f => +(f.match(/\d+/)?.[0] ?? 0))) + 1}${row.ext}`;
    writes.set(join(dir, file), row.code);
    writes.set(page, listFile(setFront(read(page), { difficulty: row.difficulty, topics: row.topics?.slice(0, 4), url: row.url }, ['wanted']), file, row.origin));
    p.url ??= row.url ?? null;
    return { title: row.title, folder: at, file, status: isNew ? 'new problem' : file === main ? 'first in this language' : 'another version' };
  });
  if (dry || !writes.size) return results;

  const before = new Map([...writes.keys()].map(f => [f, existsSync(f) ? readFileSync(f) : null]));
  try {
    for (const [f, text] of writes) { mkdirSync(dirname(f), { recursive: true }); writeFileSync(f, text); }
    if (check) checkLibrary(results.map(r => r.folder));
  } catch (error) {
    for (const [f, old] of before) {
      if (old !== null) { writeFileSync(f, old); continue; }
      rmSync(f, { force: true });
      // Only folders this run made can be empty now.
      for (let d = dirname(f); d !== join(ROOT, 'solutions'); d = dirname(d)) { try { rmdirSync(d); } catch { break; } }
    }
    throw new Error(`Nothing was saved. ${error.message}`);
  }
  return results;
}

function checkLibrary(folders) {
  try { execFileSync(process.execPath, [join(ROOT, 'website/scripts/build-data.mjs')], { stdio: ['ignore', 'ignore', 'pipe'] }); }
  catch (error) { throw new Error(`The library check failed:\n${String(error.stderr ?? error).trim()}`); }
  // The check passes over platforms it doesn't know, so make sure these problems really reached the site's data.
  const shown = JSON.parse(readFileSync(join(ROOT, 'website/public/api/v1/problems.json'), 'utf8')).problems.map(p => p.sourceUrl);
  const missing = folders.find(f => !shown.some(u => u.endsWith(`/${f}`)));
  if (missing) throw new Error(`${missing} is not on the site: add its platform to website/scripts/build-data.mjs first`);
}

function main() {
  const { values: o, positionals: [platform, file, ...rest] } = parseArgs({
    allowPositionals: true,
    options: {
      title: { type: 'string' }, url: { type: 'string' }, difficulty: { type: 'string' }, number: { type: 'string' }, topics: { type: 'string' },
      origin: { type: 'string', default: 'manual' }, json: { type: 'boolean' }, known: { type: 'boolean' }, 'dry-run': { type: 'boolean' },
    },
  });
  if (rest.length) throw new Error('Give one solution file at a time');
  if (!platform) throw new Error('Use: node scripts/add-solution.mjs <platform> --title "…" --url https://… --difficulty Easy solution.py');
  if (o.known) return console.log(JSON.stringify(library(platform)));
  if (o.json) return console.log(JSON.stringify(add(platform, JSON.parse(readFileSync(0, 'utf8')), { dry: o['dry-run'] })));
  if (!file) throw new Error('Name the solution file to add');
  const row = { title: o.title, url: o.url, difficulty: o.difficulty, number: o.number, origin: o.origin, topics: o.topics?.split(',').map(t => t.trim()).filter(Boolean), ext: extname(file), code: readFileSync(file, 'utf8') };
  for (const r of add(platform, [row], { dry: o['dry-run'] })) console.log(`${o['dry-run'] ? '[dry run] ' : ''}${r.status}: ${r.folder}/${r.file}`);
}
if (process.argv[1] && fileURLToPath(import.meta.url) === process.argv[1]) {
  try { main(); } catch (error) { console.error(error.message); process.exitCode = 1; }
}
