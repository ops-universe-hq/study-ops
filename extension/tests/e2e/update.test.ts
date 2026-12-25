import assert from 'node:assert/strict';
import { cpSync, mkdtempSync, readFileSync, rmSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { after, before, test } from 'node:test';
import { FakeGitHub } from '../fake-github.ts';
import { chooseGitHub, EXTENSION, json, launch } from './harness.ts';

// Chrome keeps using the permissions it loaded, while pages come straight from the updated files.
const copy = mkdtempSync(join(tmpdir(), 'study-ops-update-'));
const file = join(copy, 'manifest.json');
let updated: string;
let browser: Awaited<ReturnType<typeof launch>>;

before(async () => {
  cpSync(EXTENSION, copy, { recursive: true });
  updated = readFileSync(file, 'utf8');
  const older = JSON.parse(updated);
  older.host_permissions = older.host_permissions.filter((h: string) => !h.includes('github.com/login'));
  writeFileSync(file, JSON.stringify(older));
  browser = await launch([], () => json({}), new FakeGitHub(), copy);
});
after(async () => {
  await browser?.close();
  rmSync(copy, { recursive: true, force: true });
});

test('signing in after an update reloads the extension, then works', async () => {
  // Chrome only starts an unpacked extension again when Developer mode is on, as it is for anyone who loaded one.
  const extensions = await browser.open('chrome://extensions');
  await extensions.evaluate(() => (globalThis as any).chrome.developerPrivate.updateProfileConfiguration({ inDeveloperMode: true }));
  const old = await browser.open(`${browser.extension}/options.html`);
  for (const page of browser.pages()) if (page !== old && page.url().endsWith('/options.html')) await page.close();
  await chooseGitHub(old);
  writeFileSync(file, updated);
  const closed = old.waitForEvent('close');
  await old.click('#sign-in');
  await closed;
  let settings;
  for (let i = 0; !settings && i < 300; i++) {
    settings = browser.pages().find(p => p.url().endsWith('/options.html'));
    if (!settings) await new Promise(r => setTimeout(r, 100));
  }
  assert.ok(settings, 'settings opens again by itself');
  // Setup carries on from the same step.
  await settings.click('#sign-in');
  await settings.getByText('WDJB-MJHT').waitFor();
});
