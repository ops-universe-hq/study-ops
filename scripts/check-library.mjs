// Checks every problem folder under solutions/. Run from the repository root: node scripts/check-library.mjs
import { existsSync, readdirSync, readFileSync } from 'node:fs';
import { basename, dirname, extname, join } from 'node:path';
import { folders, json, readDetails, root } from './library.mjs';

const languages = json(join(root, 'languages.json'));
const DIFFICULTY = ['Easy', 'Medium', 'Hard'];
const ORIGIN = ['manual', 'automation', 'contributor', 'generated', 'unknown'];
// Text that only appears in a pasted problem statement.
const STATEMENT = /<\/?(p|pre|strong|code|ul|li)\b|&nbsp;|\bExample \d+:|\bConstraints:|Problem Description/i;

const errors = [], ids = new Set(), related = [];
for (const platform of folders(root)) {
  const info = existsSync(join(root, platform, 'platform.json')) ? json(join(root, platform, 'platform.json')) : null;
  const urls = new Map(), count = { problems: 0, solved: 0, wanted: 0, drafts: 0 };
  if (!info) errors.push(`${platform}: platform.json is missing`);
  for (const name of folders(join(root, platform))) {
    const at = `${platform}/${name}`, dir = join(root, platform, name), bad = message => errors.push(`${at}: ${message}`);
    ids.add(at); count.problems++;
    try {
      if (!/^[a-z0-9]+(-[a-z0-9]+)*$/.test(name)) bad('folder names use lowercase letters, digits and single hyphens');
      const { details: d, body } = readDetails(readFileSync(join(dir, 'README.md'), 'utf8'));
      if (!d.title) bad('title is missing');
      if (d.platform !== platform) bad(`platform should be ${platform}`);
      if (!DIFFICULTY.includes(d.difficulty)) bad('difficulty should be Easy, Medium or Hard');
      if (!Array.isArray(d.topics)) bad('topics should be a list');
      if (platform === 'leetcode' && name.slice(0, 4) !== String(d.number).padStart(4, '0')) bad('number does not match the folder');
      if (!/^https:\/\//.test(d.url ?? '')) bad('url is missing');
      if (urls.has(d.url)) bad(`same url as ${urls.get(d.url)}`);
      urls.set(d.url, name);
      if (STATEMENT.test(body)) bad('looks like it contains a copied problem statement');
      if (d.draft !== 'true' && (!d.topics?.length || !/^## Summary\n\n\S/m.test(body))) bad('needs a summary and topics, or draft: true');
      related.push(...(d.related ?? []).map(to => [at, to]));

      const listed = d.solutions ?? [];
      if (d.wanted === 'true' ? listed.length : !listed.length) bad('list its solutions, or mark it wanted: true');
      for (const s of listed) {
        const language = languages[s.language];
        if (!language) bad(`${s.language} is not in languages.json`);
        else if (extname(s.file) !== extname(language.file) || (dirname(s.file) === '.' ? s.file !== language.file : dirname(s.file) !== 'alternates')) bad(`${s.file} should be ${language.file}, or be inside alternates/`);
        if (!ORIGIN.includes(s.origin)) bad(`origin should be one of ${ORIGIN.join(', ')}`);
        if (!s.author) bad(`${s.file} has no author`);
      }
      const onDisk = [...readdirSync(dir).filter(f => f !== 'README.md' && f !== 'alternates' && f !== '.DS_Store'), ...(existsSync(join(dir, 'alternates')) ? readdirSync(join(dir, 'alternates')).map(f => `alternates/${f}`) : [])].filter(f => basename(f) !== '.DS_Store');
      const names = listed.map(s => s.file);
      for (const f of onDisk) if (!names.includes(f)) bad(`${f} is not listed in README.md`);
      for (const f of names) if (!onDisk.includes(f)) bad(`${f} is listed but missing`);
      count[d.wanted === 'true' ? 'wanted' : 'solved']++;
      if (d.draft === 'true') count.drafts++;
    } catch (error) { bad(error.message); }
  }
  console.log(`${info?.name ?? platform}: ${count.problems} problems, ${count.solved} solved, ${count.wanted} wanted, ${count.drafts} drafts`);
}
for (const [from, to] of related) if (!ids.has(to)) errors.push(`${from}: related problem ${to} does not exist`);
if (errors.length) { console.error(errors.join('\n') + `\n${errors.length} problems found`); process.exit(1); }
console.log('Library OK');
