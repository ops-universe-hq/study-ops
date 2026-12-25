// Signs a release's updates and describes them in latest.json, which installed apps read to update themselves.
//   node scripts/sign-updates.mjs <folder with the release files> <address they will be downloaded from>
// Needs TAURI_SIGNING_PRIVATE_KEY (the key itself) or TAURI_SIGNING_PRIVATE_KEY_PATH.
import { execFileSync } from 'node:child_process';
import { readFileSync, rmSync, writeFileSync } from 'node:fs';
import { dirname, join, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const APP = join(dirname(fileURLToPath(import.meta.url)), '..');
const [folder, address] = process.argv.slice(2);
if (!folder || !address) throw new Error('Usage: node scripts/sign-updates.mjs <folder> <address>');
const { version } = JSON.parse(readFileSync(join(APP, 'package.json'), 'utf8'));

// The names the updater looks for. An installed app asks for its own kind of installer first.
const FILES = {
  'darwin-aarch64': 'study-ops-mac-apple-silicon.app.tar.gz',
  'darwin-x86_64': 'study-ops-mac-intel.app.tar.gz',
  'windows-x86_64': 'study-ops-windows.exe',
  'windows-x86_64-nsis': 'study-ops-windows.exe',
  'windows-x86_64-msi': 'study-ops-windows.msi',
};
const signatures = {};
for (const file of new Set(Object.values(FILES))) {
  const path = resolve(folder, file);
  // The version is part of what is signed, so an old release can never be passed off as a new one.
  execFileSync(process.execPath, [join(APP, 'node_modules/@tauri-apps/cli/tauri.js'), 'signer', 'sign', '--app-version', version, path],
    { stdio: ['ignore', 'ignore', 'inherit'], env: { TAURI_SIGNING_PRIVATE_KEY_PASSWORD: '', ...process.env } });
  signatures[file] = readFileSync(`${path}.sig`, 'utf8');
  rmSync(`${path}.sig`);
}
const platforms = Object.fromEntries(Object.entries(FILES).map(([name, file]) => [name, { signature: signatures[file], url: `${address}/${file}` }]));
writeFileSync(join(folder, 'latest.json'), JSON.stringify({ version, platforms }, null, 2));
console.log(`Signed ${Object.keys(signatures).length} updates for version ${version}.`);
