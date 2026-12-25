// Turns ../solutions into the site's data. Runs by itself before dev, build and typecheck.
//   src/data/generated/problems.json   one compact row per problem, for the browser and search
//   public/code/<id>.json              the code and any write-up, loaded when a problem is opened
import { existsSync, mkdirSync, readFileSync, readdirSync, rmSync, writeFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const SITE = join(dirname(fileURLToPath(import.meta.url)), '..'), FROM = join(SITE, '../solutions');
const PLATFORM = { leetcode: 'leetcode', geeksforgeeks: 'gfg', hackerrank: 'hackerrank', codeforces: 'codeforces', codechef: 'codechef' };
const FILES = { 'solution.cpp': 'cpp', 'solution.py': 'py', 'solution.js': 'js', 'Solution.java': 'java', 'solution.sql': 'sql', 'solution.sh': 'sh' };
const errors = [];

function readme(text, where) {
  const m = text.match(/^---\n([\s\S]*?)\n---\n?([\s\S]*)$/);
  if (!m) { errors.push(`${where}: no details block at the top of README.md`); return null; }
  const info = {};
  for (const line of m[1].split('\n').filter(l => /^\S/.test(l))) {
    const [, k, raw] = line.match(/^(\w+):\s*(.*)$/) ?? [];
    if (!k) { errors.push(`${where}: can't read "${line}"`); continue; }
    const v = raw.trim();
    info[k] = v.startsWith('[') ? v.slice(1, -1).split(',').map(s => s.trim()).filter(Boolean) : v.startsWith('"') ? JSON.parse(v) : v;
  }
  const section = name => m[2].match(new RegExp(`^## ${name}\\s*\\n([\\s\\S]*?)(?=^## |(?![\\s\\S]))`, 'm'))?.[1].replace(/<!--[\s\S]*?-->/g, '').trim() || undefined;
  if (!info.title) errors.push(`${where}: "title" is missing`);
  if (info.difficulty && !/^(Easy|Medium|Hard)$/.test(info.difficulty)) errors.push(`${where}: difficulty must be Easy, Medium or Hard`);
  if (info.url && !/^https:\/\//.test(info.url)) errors.push(`${where}: url must start with https://`);
  return { ...info, summary: section('Summary')?.replace(/\s+/g, ' '), approach: section('Approach'), complexity: section('Complexity') };
}

const rows = [], pages = new Map();
for (const [dir, platform] of Object.entries(PLATFORM)) {
  if (!existsSync(join(FROM, dir))) continue;
  for (const slug of readdirSync(join(FROM, dir), { withFileTypes: true }).filter(e => e.isDirectory()).map(e => e.name).sort()) {
    const where = `solutions/${dir}/${slug}`, at = join(FROM, dir, slug);
    if (!existsSync(join(at, 'README.md'))) { errors.push(`${where}: README.md is missing`); continue; }
    const r = readme(readFileSync(join(at, 'README.md'), 'utf8').replace(/\r\n/g, '\n'), where);
    if (!r) continue;
    const id = `p-${platform}-${platform === 'leetcode' ? slug.replace(/^\d+-/, '') : slug}`;
    if (pages.has(id)) errors.push(`${where}: another folder already uses ${id}`);
    const code = {};
    for (const [f, l] of Object.entries(FILES)) if (existsSync(join(at, f))) code[l] = readFileSync(join(at, f), 'utf8').trimEnd();
    pages.set(id, { code, approach: r.approach, complexity: r.complexity, space: r.space });
    // Same order as Row in src/data/problems.ts. A LeetCode link follows from the id.
    const url = r.url === `https://leetcode.com/problems/${id.slice(11)}/` ? 1 : r.url ?? 0;
    rows.push([id, r.number ? +r.number : null, r.title, 'EMH'.indexOf((r.difficulty ?? '-')[0]), r.topics ?? [], r.pattern ?? '', Object.keys(code), r.time ?? '', r.summary ?? '', url, slug]);
  }
}
if (errors.length) { console.error(`Problems in solutions/:\n  ${errors.slice(0, 30).join('\n  ')}`); process.exit(1); }

const out = join(SITE, 'src/data/generated'), code = join(SITE, 'public/code');
for (const d of [out, code]) { rmSync(d, { recursive: true, force: true }); mkdirSync(d, { recursive: true }); }
writeFileSync(join(out, 'problems.json'), JSON.stringify(rows));
for (const [id, p] of pages) writeFileSync(join(code, `${id}.json`), JSON.stringify(p));
console.log(`${rows.length} problems from solutions/`);
