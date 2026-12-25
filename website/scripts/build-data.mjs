// Checks every problem folder in ../solutions and turns them into the site's data. Runs by itself before dev,
// build and typecheck, and on pull requests that change solutions/.
//   src/data/generated/problems.json   one compact row per problem, for the browser and search
//   public/code/<id>.json              every solution and any write-up, loaded when a problem is opened
//   public/api/v1/                     the public JSON API, described in docs/API.md
import { existsSync, mkdirSync, readFileSync, readdirSync, rmSync, writeFileSync } from 'node:fs';
import { dirname, extname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const SITE = join(dirname(fileURLToPath(import.meta.url)), '..'), FROM = join(SITE, '../solutions');
const PLATFORM = { leetcode: 'leetcode', geeksforgeeks: 'gfg', hackerrank: 'hackerrank', codeforces: 'codeforces', codechef: 'codechef' };
const FILES = { 'solution.cpp': 'cpp', 'solution.py': 'py', 'solution.js': 'js', 'Solution.java': 'java', 'solution.sql': 'sql', 'solution.sh': 'sh' };
const FIELDS = ['title', 'platform', 'number', 'difficulty', 'topics', 'pattern', 'time', 'space', 'url', 'solutions', 'wanted'];
const ORIGINS = ['manual', 'automation', 'contributor', 'generated', 'unknown'];
// Text that only appears in a pasted problem statement.
const STATEMENT = /<\/?(p|pre|strong|code|ul|li)\b|&nbsp;|\bExample \d+:|\bConstraints:|Problem Description/i;
const API_LANGS = { cpp: 'cpp', py: 'python', js: 'javascript', java: 'java', sql: 'sql', sh: 'bash' };
const REPO = 'https://github.com/ops-universe-hq/study-ops';
const LIVE = JSON.parse(readFileSync(join(SITE, 'src/data/live.json'), 'utf8')).url;
const list = dir => readdirSync(dir).filter(f => f !== '.DS_Store').sort();
const errors = [], urls = new Map();

function readme(text, where) {
  const m = text.match(/^---\n([\s\S]*?)\n---\n?([\s\S]*)$/);
  if (!m) { errors.push(`${where}: no details block at the top of README.md`); return null; }
  const info = {};
  for (const line of m[1].split('\n').filter(Boolean)) {
    const item = line.match(/^ {2}- \{ file: ([\w./]+), origin: (\w+) \}$/);
    if (item && Array.isArray(info.solutions)) { info.solutions.push({ file: item[1], origin: item[2] }); continue; }
    const [, k, raw] = line.match(/^(\w+):\s*(.*)$/) ?? [];
    if (!k) { errors.push(`${where}: can't read "${line}"`); continue; }
    if (!FIELDS.includes(k)) errors.push(`${where}: "${k}" is not one of ${FIELDS.join(', ')}`);
    const v = raw.trim();
    info[k] = k === 'solutions' ? [] : v.startsWith('[') ? v.slice(1, -1).split(',').map(s => s.trim()).filter(Boolean) : v.startsWith('"') ? JSON.parse(v) : v;
  }
  const section = name => m[2].match(new RegExp(`^## ${name}\\s*\\n([\\s\\S]*?)(?=^## |(?![\\s\\S]))`, 'm'))?.[1].replace(/<!--[\s\S]*?-->/g, '').trim() || undefined;
  if (!info.title) errors.push(`${where}: "title" is missing`);
  if (info.difficulty && !/^(Easy|Medium|Hard)$/.test(info.difficulty)) errors.push(`${where}: difficulty must be Easy, Medium or Hard`);
  if (info.url && !/^https:\/\//.test(info.url)) errors.push(`${where}: url must start with https://`);
  if (STATEMENT.test(m[2])) errors.push(`${where}: README.md looks like it contains a copied problem statement`);
  return { ...info, summary: section('Summary')?.replace(/\s+/g, ' '), approach: section('Approach'), complexity: section('Complexity') };
}

// Every solution in a folder: the main file of each language, followed by that language's files in alternates/.
function solutions(at, listed = [], where) {
  const origin = new Map(listed.map(s => [s.file, s.origin]));
  const files = list(at).filter(f => f !== 'README.md' && f !== 'alternates');
  const others = existsSync(join(at, 'alternates')) ? list(join(at, 'alternates')).map(f => `alternates/${f}`) : [];
  for (const f of files) if (!FILES[f]) errors.push(`${where}: ${f} is not a file name the library uses`);
  for (const f of others) {
    const main = Object.keys(FILES).find(x => extname(x) === extname(f));
    if (!/^alternates\/solution_\d+\.\w+$/.test(f) || !main) errors.push(`${where}: ${f} should be named like alternates/solution_2.py`);
    else if (!files.includes(main)) errors.push(`${where}: ${f} needs a ${main} beside README.md`);
    if (!origin.has(f)) errors.push(`${where}: ${f} is not listed under "solutions"`);
  }
  for (const [f, o] of origin) {
    if (!files.includes(f) && !others.includes(f)) errors.push(`${where}: ${f} is listed under "solutions" but missing`);
    if (!ORIGINS.includes(o)) errors.push(`${where}: the origin of ${f} must be one of ${ORIGINS.join(', ')}`);
  }
  const number = f => +(f.match(/\d+/)?.[0] ?? 0);
  return Object.entries(FILES).filter(([f]) => files.includes(f)).flatMap(([main, lang]) =>
    [main, ...others.filter(f => extname(f) === extname(main)).sort((a, b) => number(a) - number(b))]
      .map(f => ({ lang, code: readFileSync(join(at, f), 'utf8').trimEnd(), origin: origin.get(f) })));
}

const rows = [], pages = new Map(), api = [];
for (const [dir, platform] of Object.entries(PLATFORM)) {
  if (!existsSync(join(FROM, dir))) continue;
  for (const slug of readdirSync(join(FROM, dir), { withFileTypes: true }).filter(e => e.isDirectory()).map(e => e.name).sort()) {
    const where = `solutions/${dir}/${slug}`, at = join(FROM, dir, slug);
    if (!existsSync(join(at, 'README.md'))) { errors.push(`${where}: README.md is missing`); continue; }
    const r = readme(readFileSync(join(at, 'README.md'), 'utf8').replace(/\r\n/g, '\n'), where);
    if (!r) continue;
    const id = `p-${platform}-${platform === 'leetcode' ? slug.replace(/^\d+-/, '') : slug}`;
    if (pages.has(id)) errors.push(`${where}: another folder already uses ${id}`);
    if (!/^[a-z0-9]+(-[a-z0-9]+)*$/.test(slug)) errors.push(`${where}: folder names use lowercase letters, digits and single hyphens`);
    if (r.platform !== dir) errors.push(`${where}: platform must be ${dir}`);
    if (platform === 'leetcode' && slug.split('-')[0] !== String(r.number).padStart(4, '0')) errors.push(`${where}: the number does not match the folder name`);
    if (r.url && urls.has(r.url)) errors.push(`${where}: same url as ${urls.get(r.url)}`);
    urls.set(r.url, where);
    const solved = solutions(at, r.solutions, where), langs = [...new Set(solved.map(s => s.lang))];
    if (r.wanted ? solved.length : !solved.length) errors.push(`${where}: ${solved.length ? 'has a solution, so remove "wanted: true"' : 'has no solution, so add "wanted: true"'}`);
    pages.set(id, { solutions: solved, approach: r.approach, complexity: r.complexity, space: r.space });
    // Same order as Row in src/data/problems.ts. A LeetCode link follows from the id.
    const url = r.url === `https://leetcode.com/problems/${id.slice(11)}/` ? 1 : r.url ?? 0;
    rows.push([id, r.number ? +r.number : null, r.title, 'EMH'.indexOf((r.difficulty ?? '-')[0]), r.topics ?? [], r.pattern ?? '', langs, r.time ?? '', r.summary ?? '', url, slug, r.summary || r.approach ? 1 : 0]);
    // Every field is always there: null when not known, so the two kinds of API file never differ in shape.
    api.push({
      about: {
        id: `${dir}-${id.slice(platform.length + 3)}`, platform: dir, number: r.number ? +r.number : null, title: r.title,
        difficulty: r.difficulty ?? null, topics: r.topics ?? [], pattern: r.pattern || null, summary: r.summary || null,
        time: r.time || null, space: r.space || null, languages: langs.map(l => API_LANGS[l]), wanted: !langs.length,
        problemUrl: r.url || null, pageUrl: `${LIVE}problems/${dir}/${id.slice(platform.length + 3)}/`, sourceUrl: `${REPO}/tree/main/${where}`,
      },
      approach: r.approach ?? null,
      solutions: solved.map(s => ({ language: API_LANGS[s.lang], code: s.code, origin: s.origin ?? 'unknown' })),
    });
  }
}
if (errors.length) { console.error(`Problems in solutions/:\n  ${errors.slice(0, 30).join('\n  ')}`); process.exit(1); }

const out = join(SITE, 'src/data/generated'), code = join(SITE, 'public/code');
for (const d of [out, code]) { rmSync(d, { recursive: true, force: true }); mkdirSync(d, { recursive: true }); }
writeFileSync(join(out, 'problems.json'), JSON.stringify(rows));
for (const [id, p] of pages) writeFileSync(join(code, `${id}.json`), JSON.stringify(p));

const v1 = join(SITE, 'public/api/v1'), json = (file, data) => writeFileSync(join(v1, file), JSON.stringify(data));
rmSync(join(SITE, 'public/api'), { recursive: true, force: true });
mkdirSync(join(v1, 'problems'), { recursive: true });
const tally = values => values.reduce((n, v) => ({ ...n, [v]: (n[v] ?? 0) + 1 }), {});
json('index.json', {
  name: 'study-ops library', version: 1, license: 'MIT', docs: `${REPO}/blob/main/docs/API.md`,
  endpoints: { problems: 'problems.json', problem: 'problems/{id}.json' },
  problems: api.length, platforms: tally(api.map(p => p.about.platform)), languages: tally(api.flatMap(p => p.about.languages)),
});
json('problems.json', { count: api.length, problems: api.map(p => p.about) });
for (const { about, approach, solutions } of api) json(`problems/${about.id}.json`, { ...about, approach, solutions });

const wanted = rows.filter(r => !r[6].length).length;
console.log(`${rows.length} problems from solutions/: ${rows.length - wanted} solved, ${wanted} wanted`);
