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
  for (let i = 0; !settings && i < 100; i++) {
    settings = browser.pages().find(p => p.url().endsWith('/options.html'))!;
    if (!settings) await new Promise(r => setTimeout(r, 100));
  }
  await settings.getByText('Where do you want to save your solutions?').waitFor();
  assert.equal(await settings.getByLabel('Only in this browser').isChecked(), true);
  await shot(settings, 'wizard-1');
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
  await settings.getByText('CodeChef goes to octo/codechef-ops.').waitFor();
  await shot(settings, 'wizard-3');
});
