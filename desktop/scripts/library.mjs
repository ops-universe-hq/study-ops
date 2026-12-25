// Stamps the library that `npm run data` made, so the app can tell which copy is newer.
//   node scripts/library.mjs          src/generated/library.json, the stamp of the copy inside the app
//   node scripts/library.mjs <dir>    <dir>/version.json and library.json, which the website publishes for the app to download
import { execFileSync } from 'node:child_process';
import { createHash } from 'node:crypto';
import { mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { dirname, join, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const FORMAT = 1; // raise with FORMAT in src-tauri/src/library.rs when older apps could not read the file
const APP = join(dirname(fileURLToPath(import.meta.url)), '..'), SITE = join(APP, '../website');
const read = path => JSON.parse(readFileSync(path, 'utf8'));

const problems = read(join(SITE, 'src/data/generated/problems.json'));
const pages = Object.fromEntries(problems.map(([id]) => [id, read(join(SITE, `public/code/${id}.json`))]));
const hash = createHash('sha256').update(JSON.stringify([problems, pages])).digest('hex');
// When the solutions last changed. In a shallow checkout this is the newest commit, which is never too early.
let made = 0;
try {
  made = Number(execFileSync('git', ['log', '-1', '--format=%ct', '--', 'solutions', 'website/scripts/build-data.mjs'], { cwd: join(APP, '..'), encoding: 'utf8' }));
} catch { console.warn('No git history, so any published library counts as newer than this one.'); }
const stamp = { format: FORMAT, made, hash };
// The newest desktop release, so the app can say when a new version is out. Set by .github/workflows/pages.yml.
const app = process.env.VITE_DESKTOP_RELEASE?.replace('desktop-v', '') || undefined;

const publish = process.argv[2];
const out = publish ? resolve(publish) : join(APP, 'src/generated');
mkdirSync(out, { recursive: true });
writeFileSync(join(out, publish ? 'version.json' : 'library.json'), JSON.stringify(publish ? { ...stamp, app } : stamp));
if (publish) writeFileSync(join(out, 'library.json'), JSON.stringify({ ...stamp, problems, pages }));
