import assert from 'node:assert/strict';
import { after, before, test } from 'node:test';
import type { Page } from 'playwright-core';
import { FakeGitHub } from '../fake-github.ts';
import { chooseGitHub, json, launch, shot } from './harness.ts';

const hub = new FakeGitHub(undefined, 'octo/none-yet');
hub.exists = false;

let browser: Awaited<ReturnType<typeof launch>>;
let settings: Page;
before(async () => { browser = await launch([], () => json({}), hub); });
after(() => browser?.close());

test('setup opens after installing, needs no account, and can sign in with GitHub', async () => {
  // The background worker opens this page, and on a busy Mac it can start late.
  for (let i = 0; !settings && i < 900; i++) {
    settings = browser.pages().find(p => p.url().endsWith('/options.html'))!;
    if (!settings) await new Promise(r => setTimeout(r, 100));
  }
  await settings.getByText('Where do you want to save your solutions?').waitFor();
  assert.equal(await settings.getByLabel('Only in this browser').isChecked(), true);
  await shot(settings, 'wizard-1');
  assert.deepEqual(await settings.locator('#platforms li').allTextContents(), ['LeetCode', 'HackerRank', 'GeeksforGeeks', 'CodeChef', 'Codeforces', 'HackerEarth']);
  assert.equal(await settings.locator('#platforms path:not([d=""])').count(), 6);
  const [first, second] = await Promise.all([0, 1].map(async i => (await settings.locator('.option').nth(i).boundingBox())!));
  assert.ok(first!.y === second!.y && first!.x < second!.x, 'the two choices sit side by side');
  await settings.getByLabel('In this browser and on GitHub').check();
  await shot(settings, 'wizard-1-github');
  await settings.setViewportSize({ width: 400, height: 800 });
  await shot(settings, 'wizard-1-narrow');
  await settings.setViewportSize({ width: 1280, height: 720 });
  await chooseGitHub(settings);
  assert.equal(await settings.locator('#steps li:visible').count(), 3);
  await settings.getByRole('link', { name: 'Create a free GitHub account' }).waitFor();
  assert.equal(await settings.locator('#token').isVisible(), false);
  await shot(settings, 'wizard-2-sign-in');
  await settings.click('#sign-in-google');
  await settings.getByText('WDJB-MJHT').waitFor();
  assert.equal(await settings.locator('#google-hint').isVisible(), true);
  await shot(settings, 'wizard-2-code');
  const opened = settings.context().waitForEvent('page');
  await settings.click('#open-github');
  assert.equal((await opened).url(), 'https://github.com/login/device');
  hub.approved = true;
  await settings.getByText('Signed in as octo').waitFor();
});

test('asks for repository access, and notices when it is given', async () => {
  assert.equal(await settings.locator('#install').getAttribute('href'), 'https://github.com/apps/study-ops-test/installations/new');
  await settings.locator('#install').waitFor();
  assert.equal(await settings.locator('#choose').isVisible(), false);
  await shot(settings, 'wizard-2-access');
  hub.installed = true;
  await settings.evaluate(() => window.dispatchEvent(new Event('focus')));
  await settings.locator('#choose').waitFor();
  assert.equal(await settings.locator('option', { hasText: 'read-only' }).count(), 0);
});

test('creates a repository for one site and picks it for another', async () => {
  const row = settings.locator('#repo-codechef');
  await row.locator('select').selectOption('+');
  assert.equal(await row.locator('input').first().inputValue(), 'codechef-ops');
  hub.canCreate = false;
  await row.getByRole('button', { name: 'Create' }).click();
  assert.equal(await row.getByRole('link', { name: 'Create it on GitHub' }).getAttribute('href'), 'https://github.com/new?name=codechef-ops&visibility=private');
  hub.canCreate = true;
  await row.getByRole('button', { name: 'Create' }).click();
  await row.getByText('Saved. octo/codechef-ops is private.').waitFor();
  assert.equal(await row.locator('optgroup[label=Suggested] option').textContent(), 'octo/codechef-ops');
  await shot(settings, 'wizard-2-repos');

  const other = settings.locator('#repo-leetcode');
  await other.locator('select').selectOption('+');
  await other.locator('input').first().fill('codechef-ops');
  await other.getByRole('button', { name: 'Create' }).click();
  await other.getByText('You may already have a repository with that name').waitFor();
  await other.locator('select').selectOption('octo/codechef-ops');
  await other.getByText('Saved. octo/codechef-ops').waitFor();
  await other.locator('select').selectOption('');
  await other.getByText("LeetCode solutions stay in this browser.").waitFor();

  await settings.getByRole('button', { name: 'Continue' }).click();
  await settings.getByText("You're ready to solve").waitFor();
  const route = (id: string) => settings.locator(`#routes [data-platform=${id}]`);
  assert.equal(await route('codechef').getByRole('link', { name: 'octo/codechef-ops' }).getAttribute('href'), 'https://github.com/octo/codechef-ops');
  await route('leetcode').getByText('Only this browser').waitFor();
  await shot(settings, 'wizard-3');
  assert.equal(await settings.locator('#sites a svg path:not([d=""])').count(), 6);
  assert.equal(await settings.getByRole('link', { name: 'LeetCode', exact: true }).getAttribute('href'), 'https://leetcode.com/problemset/');
});

test('goes back to the first step after setup is finished, and can sign in again', async () => {
  await settings.reload();
  await settings.getByRole('button', { name: 'Run setup again' }).waitFor();
  assert.equal(await settings.locator('#steps').isVisible(), false);
  await shot(settings, 'back-1-finished');
  await settings.click('#restart');
  await settings.getByText('Where do you want to save your solutions?').waitFor();
  // Still signed in, so GitHub stays chosen and nothing is lost by looking.
  assert.equal(await settings.getByLabel('In this browser and on GitHub').isChecked(), true);
  await chooseGitHub(settings);
  await settings.click('#sign-out');

  // Skips signing in, then goes back from the last step.
  await settings.getByRole('button', { name: 'Skip for now' }).click();
  await settings.getByText('Not connected.').waitFor();
  await shot(settings, 'back-2-skipped');
  await settings.getByRole('button', { name: 'Back to the first step' }).click();
  await chooseGitHub(settings);

  // Leaving while a code is shown cancels it. Approving it afterwards must not sign in.
  hub.approved = false;
  await settings.click('#sign-in-google');
  await settings.getByText('WDJB-MJHT').waitFor();
  await settings.locator('#steps').getByRole('button', { name: 'Where to save' }).click();
  hub.approved = true;
  await chooseGitHub(settings);
  await settings.locator('#sign-in').waitFor();
  assert.equal(await settings.locator('#sign-in-google').isEnabled(), true);
  assert.equal(await settings.locator('#auth-status').textContent(), '');
  await settings.waitForTimeout(3000);
  assert.equal(await settings.locator('#account').isVisible(), false);
  await settings.click('#sign-in');
  await settings.getByText('Signed in as octo').waitFor();
});
