// Runs the built Chrome extension in a real Chromium against local stand-ins for a coding site and api.github.com.
import { execFileSync } from 'node:child_process';
import { mkdtempSync, readFileSync, rmSync } from 'node:fs';
import type { IncomingHttpHeaders } from 'node:http';
import { createServer } from 'node:https';
import type { AddressInfo } from 'node:net';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { chromium, type Page } from 'playwright-core';
import type { FakeGitHub } from '../fake-github.ts';

export const EXTENSION = new URL('../../.test-build/chrome', import.meta.url).pathname;

export interface Reply { status: number; type?: string; cookies?: string[]; headers?: Record<string, string>; body: string }
export type Site = (method: string, path: string, headers: IncomingHttpHeaders, body: any) => Reply;
export const json = (value: unknown, status = 200): Reply => ({ status, body: JSON.stringify(value) });
export const toast = (page: Page) => page.locator('study-ops-toast [role=status]');

/** Waits for a sync message. macOS runs the extension's background worker at low priority, so on a busy Mac a sync can take over 30 seconds. */
export async function synced(page: Page, text: string) {
  await toast(page).getByText(text).waitFor({ timeout: 90_000 });
}

/** Chooses GitHub in the first step of setup. */
export async function chooseGitHub(settings: Page) {
  await settings.getByLabel('In this browser and on GitHub').check();
  await settings.getByRole('button', { name: 'Continue', exact: true }).click();
  await settings.locator('#github').waitFor();
}

/** Signs in with a token and picks the repository. The main sign-in has its own test. */
export async function connect(settings: Page, hub: FakeGitHub, platform: string) {
  if (!(await settings.locator('#github').isVisible())) await chooseGitHub(settings);
  if (!(await settings.locator('#token').isVisible())) await settings.click('#manual summary');
  await settings.fill('#token', hub.token);
  await settings.click('#token-form button');
  await settings.getByText('Signed in as octo').waitFor();
  await settings.selectOption(`#repo-${platform} select`, hub.repo);
  await settings.getByText(`Saved. ${hub.repo} is private`).waitFor();
}

export async function launch(hosts: string[], site: Site, hub: FakeGitHub, extension = EXTENSION) {
  const dir = mkdtempSync(join(tmpdir(), 'study-ops-e2e-'));
  execFileSync('openssl', ['req', '-x509', '-newkey', 'rsa:2048', '-nodes', '-days', '1', '-subj', '/CN=localhost',
    '-keyout', join(dir, 'key.pem'), '-out', join(dir, 'cert.pem')], { stdio: 'ignore' });
  const server = createServer({ key: readFileSync(join(dir, 'key.pem')), cert: readFileSync(join(dir, 'cert.pem')) }, async (request, response) => {
    const chunks: Buffer[] = [];
    for await (const chunk of request) chunks.push(chunk as Buffer);
    const text = Buffer.concat(chunks).toString();
    if (request.headers.host === 'github.com') {
      if (request.method === 'POST') response.writeHead(200, { 'content-type': 'application/json' }).end(JSON.stringify(hub.signIn(request.url!)));
      else response.writeHead(200, { 'content-type': 'text/html' }).end('<!doctype html><title>GitHub</title>');
      return;
    }
    // Codeforces submits an ordinary form, which stays as text.
    const body = /^[[{]/.test(text) ? JSON.parse(text) : text || undefined;
    if (request.headers.host === 'api.github.com') {
      const { status, json } = hub.handle(request.method!, request.url!, request.headers.authorization ?? null, body);
      response.writeHead(status, { 'content-type': 'application/json' }).end(JSON.stringify(json));
      return;
    }
    const reply = site(request.method!, request.url!, request.headers, body);
    response.writeHead(reply.status, {
      'content-type': reply.type ?? 'application/json',
      'content-security-policy': "default-src 'self'",
      ...reply.headers,
      ...(reply.cookies && { 'set-cookie': reply.cookies }),
    }).end(reply.body);
  });
  await new Promise<void>(resolve => server.listen(0, '127.0.0.1', resolve));
  const { port } = server.address() as AddressInfo;
  const context = await chromium.launchPersistentContext(join(dir, 'profile'), {
    channel: 'chromium',
    args: [
      `--disable-extensions-except=${extension}`, `--load-extension=${extension}`, '--ignore-certificate-errors',
      // Nothing in these tests can reach the real sites.
      `--host-resolver-rules=${[...hosts, 'github.com', 'api.github.com'].map(h => `MAP ${h}:443 127.0.0.1:${port}`)}, MAP * ~NOTFOUND, EXCLUDE 127.0.0.1`,
    ],
  });
  const worker = context.serviceWorkers()[0] ?? (await context.waitForEvent('serviceworker'));
  context.setDefaultTimeout(30_000);
  // Setup opens after installing, and Chrome may put it in a tab a test has just opened.
  for (let i = 0; i < 100 && !context.pages().some(p => p.url().endsWith('/options.html')); i++) await new Promise(r => setTimeout(r, 100));
  return {
    extension: `chrome-extension://${new URL(worker.url()).host}`,
    pages: () => context.pages(),
    async open(url: string) {
      const page = await context.newPage();
      await page.goto(url);
      return page;
    },
    async close() {
      await context.close();
      server.close();
      rmSync(dir, { recursive: true, force: true });
    },
  };
}

/** Saves a screenshot when SHOTS names a folder. */
export const shot = async (page: Page, name: string) => {
  if (process.env.SHOTS) await page.screenshot({ path: `${process.env.SHOTS}/${name}.png` });
};
