// Adds the problems the library lacks from a repository that the browser extension saves to. Runs daily: see import-solutions.yml.
//
//   node scripts/import-repo.mjs <folder of that repository> [--dry-run]
//
// It only adds problems the library doesn't have, and never changes one it has. A file that seems to contain a password,
// token or key is left out. The list it prints is public when it runs on GitHub, so it never shows any code.
import { appendFileSync, readFileSync, readdirSync, writeFileSync } from 'node:fs';
import { dirname, extname, join, relative } from 'node:path';
import { fileURLToPath } from 'node:url';
import { findSecret } from '../extension/src/secrets.ts';
import { add, FILE, library } from './add-solution.mjs';
import { TOPIC } from './topics.mjs';

const SITES = { leetcode: 'LeetCode', geeksforgeeks: 'GeeksforGeeks', hackerrank: 'HackerRank', codechef: 'CodeChef', codeforces: 'Codeforces', hackerearth: 'HackerEarth' };
// Desktop app 0.1.0 refuses a library with a HackerEarth problem in it. Empty this once a newer desktop app is released.
export const HELD = new Map([['hackerearth', 'waits for a desktop app that can show HackerEarth problems']]);
const LEVEL = { school: 'Easy', basic: 'Easy', easy: 'Easy', medium: 'Medium', hard: 'Hard', advanced: 'Hard', expert: 'Hard' };
const plain = s => s.replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&#39;/g, "'").replace(/&quot;/g, '"').replace(/&amp;/g, '&').replace(/\\([[\]*_])/g, '$1').trim();

/** Every solution in the repository, by site, and what was left out and why. */
export function read(root, held = HELD) {
  const rows = Object.fromEntries(Object.keys(SITES).map(id => [id, []]));
  const skipped = [];
  const pages = readdirSync(root, { recursive: true, withFileTypes: true }).filter(e => e.isFile() && e.name === 'README.md' && e.parentPath !== root).map(e => e.parentPath).sort();
  for (const folder of pages) {
    const text = readFileSync(join(folder, 'README.md'), 'utf8');
    const [, heading, link] = text.match(/^#+ \[(.+?)\]\((https:\/\/[^)\s]+)\)/m) ?? [];
    const site = link && new URL(link).hostname.match(/^(?:www\.|practice\.)?(\w+)\.(?:com|org)$/)?.[1];
    if (!rows[site]) { skipped.push([relative(root, folder), 'its page has no link to a site the library covers']); continue; }
    if (held.has(site)) { skipped.push([relative(root, folder), held.get(site)]); continue; }
    const list = name => text.match(new RegExp(`^\\*\\*${name}:\\*\\* *(.+)$`, 'm'))?.[1].split(',').map(t => TOPIC[t.trim().toLowerCase()]).filter(Boolean) ?? [];
    const number = site === 'leetcode' ? Number(heading.match(/^(\d+)\. /)?.[1]) || null : null;
    for (const file of readdirSync(folder, { withFileTypes: true }).filter(f => f.isFile() && f.name !== 'README.md').map(f => f.name).sort()) {
      const code = readFileSync(join(folder, file), 'utf8');
      const secret = findSecret(code);
      const why = secret ? `it looks like it has ${secret}` : !FILE[extname(file)] ? 'the library has no such language yet' : !code.trim() && 'it is empty';
      if (why) { skipped.push([relative(root, join(folder, file)), why]); continue; }
      rows[site].push({
        title: plain(heading).replace(/^\d+\. /, ''), url: link.replace(/\?.*$/, ''), number, ext: extname(file), code, origin: 'automation',
        difficulty: LEVEL[text.match(/^\*\*Difficulty:\*\* *(\w+)/m)?.[1].toLowerCase()],
        topics: [...new Set([...list('Topics'), ...list('Subdomain'), ...list('Domain')])].slice(0, 4),
      });
    }
  }
  return { rows, skipped };
}

/** The solutions to problems the library doesn't have, or only lists as wanted. */
export function onlyNew(site, rows) {
  const have = new Set(library(site).filter(p => !p.wanted).map(p => `solutions/${site}/${p.folder}`));
  const plan = add(site, rows, { dry: true });
  return rows.filter((_, i) => !have.has(plan[i].folder));
}

/** Puts the current numbers in the README. The website counts for itself. */
export function count(readme, totals) {
  const number = n => n.toLocaleString('en-US');
  let text = readme.replace(/(the library now holds )[\d,]+( problems)/, `$1${number(Object.values(totals).reduce((a, b) => a + b, 0))}$2`);
  for (const [id, name] of Object.entries(SITES)) {
    if (totals[id]) text = text.replace(new RegExp(`^(\\| \\[${name}\\]\\([^)]+\\) \\| )(?:[\\d,]+|–)( \\| )(?:Coming soon|On the site)`, 'm'), `$1${number(totals[id])}$2On the site`);
  }
  return text;
}

function main([root, flag]) {
  if (!root || (flag && flag !== '--dry-run')) throw new Error('Use: node scripts/import-repo.mjs <folder> [--dry-run]');
  const { rows, skipped } = read(root);
  if (!Object.values(rows).some(r => r.length)) throw new Error(`No solutions found in ${root}`);
  const totals = {};
  const lines = ['| Site | New problems | In the library |', '| --- | ---: | ---: |'];
  for (const [site, name] of Object.entries(SITES)) {
    const fresh = onlyNew(site, rows[site]);
    const added = fresh.length ? add(site, fresh, { dry: !!flag, check: false }) : [];
    const problems = new Set(added.map(r => r.folder)).size;
    totals[site] = library(site).filter(p => !p.wanted).length;
    lines.push(`| ${name} | ${problems} | ${totals[site] + (flag ? problems : 0)} |`);
  }
  if (skipped.length) lines.push('', `Left out: ${skipped.length}`, ...skipped.map(([what, why]) => `- ${what}: ${why}`));
  if (!flag) {
    const readme = join(dirname(fileURLToPath(import.meta.url)), '..', 'README.md');
    writeFileSync(readme, count(readFileSync(readme, 'utf8'), totals));
  }
  console.log(lines.join('\n'));
  if (process.env.GITHUB_STEP_SUMMARY) appendFileSync(process.env.GITHUB_STEP_SUMMARY, `### ${flag ? 'Dry run: nothing was saved' : 'New solutions'}\n\n${lines.join('\n')}\n`);
}
if (process.argv[1] && fileURLToPath(import.meta.url) === process.argv[1]) {
  try { main(process.argv.slice(2)); } catch (error) { console.error(error.message); process.exitCode = 1; }
}
