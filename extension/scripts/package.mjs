// Makes one ZIP per store in dist/packages, plus the source Mozilla's reviewers rebuild from.
import { execFileSync } from 'node:child_process';
import { copyFile, mkdir, rm } from 'node:fs/promises';

process.chdir(new URL('..', import.meta.url).pathname);
// Store packages must carry the real GitHub App, not a test one.
for (const name of ['STUDY_OPS_GITHUB_CLIENT_ID', 'STUDY_OPS_GITHUB_APP_SLUG', 'STUDY_OPS_OUT']) delete process.env[name];
const out = 'dist/packages';
const run = (command, ...args) => execFileSync(command, args, { stdio: ['ignore', 'ignore', 'inherit'] });
// The source ZIP is made from the last commit, so uncommitted work would make it differ from the packages.
if (execFileSync('git', ['status', '--porcelain', '--untracked-files=no', '.'], { encoding: 'utf8' })) throw new Error('Commit your changes first.');

await rm(out, { recursive: true, force: true });
await mkdir(out, { recursive: true });
run('node', 'scripts/build.mjs');
for (const browser of ['chrome', 'firefox']) run('npx', 'web-ext', 'build', '-s', `dist/${browser}`, '-a', out, '-n', `study-ops-sync-${browser}.zip`, '-o');
// Edge runs the Chrome build unchanged.
await copyFile(`${out}/study-ops-sync-chrome.zip`, `${out}/study-ops-sync-edge.zip`);
run('git', 'archive', '--format=zip', '-o', `${out}/study-ops-sync-firefox-source.zip`, 'HEAD:./');
console.log(`Packages are in ${out}`);
