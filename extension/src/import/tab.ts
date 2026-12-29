import { PLATFORMS } from '../platforms/index.ts';
import type { Reader } from '../platforms/read.ts';
import type { PageReply, PageRequest, PlatformId } from '../types.ts';

/** Something the user has to act on, such as signing in. */
export class Halt extends Error {}
/** People often have several browser profiles, and the extension only sees the sign-ins of its own. */
export const signIn = (name: string) => new Halt(`Sign in to ${name} in this browser profile, then refresh.`);

export interface Site extends Reader {
  /** Reads JSON, or null for an address the site says is missing. */
  json<T>(url: string, body?: unknown): Promise<T | null>;
  /** The same for something the import can do without: one try, and null if anything is wrong. */
  maybe<T>(url: string, body?: unknown): Promise<T | null>;
}

const wait = (ms: number) => new Promise(resolve => setTimeout(resolve, ms));

/** Browsers stop an extension's background after 30 idle seconds. Asking the browser for something counts as activity. */
async function rest(ms: number, stopped: () => boolean) {
  for (let left = ms; left > 0 && !stopped(); left -= 1000) {
    await wait(Math.min(left, 1000));
    await chrome.runtime.getPlatformInfo();
  }
}

function giveUp<T>(work: Promise<T>, ms: number): Promise<T> {
  let timer: ReturnType<typeof setTimeout>;
  const late = new Promise<never>((_, reject) => { timer = setTimeout(() => reject(new Error('No answer')), ms); });
  return Promise.race([work, late]).finally(() => clearTimeout(timer));
}
const ask = (tab: number, request: PageRequest, ms: number) => giveUp(chrome.tabs.sendMessage(tab, request) as Promise<PageReply>, ms);

/** Waits until the content script in a tab answers, adding it to a page that was open before the extension was. */
async function ready(tab: number): Promise<boolean> {
  // A page that has loaded and still doesn't answer is an error page.
  for (let attempt = 0, loaded = 0; attempt < 30 && loaded < 5; attempt++) {
    try {
      if (await ask(tab, { type: 'ping' }, 3000)) return true;
    } catch { /* Not there yet. */ }
    const now = await chrome.tabs.get(tab).catch(() => null);
    if (!now) return false;
    if (now.status === 'complete') {
      loaded++;
      await inject(tab);
    }
    await wait(1000);
  }
  return false;
}

export const inject = (tab: number) => chrome.scripting.executeScript({ target: { tabId: tab }, files: ['content.js'] }).catch(() => {});

/**
 * Requests to one site, made from one of its tabs. Uses a tab the user has open, or opens one in the background and closes it after.
 * `pause` is the time left between requests, to stay well under the sites' limits. `slower` multiplies it.
 */
export async function withSite<T>(id: PlatformId, pause: number, stopped: () => boolean, work: (site: Site) => Promise<T>, slower = 1): Promise<T> {
  const { name, start, pages } = PLATFORMS.find(p => p.id === id)!;
  let tab: number | undefined;
  let ours: number | undefined;
  let lost = 0;

  async function open(): Promise<number> {
    if (tab !== undefined) return tab;
    if (lost++ > 2) throw new Halt(`${name}'s tab was closed. Refresh to carry on.`);
    for (const open of await chrome.tabs.query({ url: pages, discarded: false, status: 'complete' })) {
      if (open.id !== undefined && (await ready(open.id))) return (tab = open.id);
    }
    ours = (await chrome.tabs.create({ url: start, active: false })).id!;
    if (!(await ready(ours))) throw new Halt(`${name} didn't open. Open it yourself, then refresh.`);
    return (tab = ours);
  }

  async function send(request: PageRequest): Promise<PageReply> {
    for (;;) {
      if (stopped()) throw new Halt('Stopped.');
      const target = await open();
      try {
        return await ask(target, request, 60_000);
      } catch {
        tab = undefined; // Closed, moved to another address, or put to sleep by the browser.
        if (ours !== undefined) await chrome.tabs.remove(ours).catch(() => {});
        ours = undefined;
      }
    }
  }

  const site: Site = {
    async maybe(url, body) {
      await rest(pause * slower, stopped);
      const { status, text } = await send({ type: 'fetch', url, ...(body !== undefined && { body: JSON.stringify(body) }) });
      try {
        return status === 200 ? JSON.parse(text) : null;
      } catch {
        return null;
      }
    },
    json: (url, body) => read(url, text => JSON.parse(text), body),
    async text(url, ok) {
      const html = await read(url, text => { if (ok(text)) return text; throw new Error('Another page'); });
      if (html === null) throw new Error(`${name} did not return the page`);
      return html;
    },
  };

  /** Asks again, more slowly, until `use` accepts the answer. Null for an address the site says is missing. */
  async function read<T>(url: string, use: (text: string) => T, body?: unknown): Promise<T | null> {
    for (let attempt = 0; attempt < 6; attempt++) {
      await rest(attempt ? pause * 10 * 2 ** attempt : pause * slower, stopped);
      const { status, text } = await send({ type: 'fetch', url, ...(body !== undefined && { body: JSON.stringify(body) }) });
      if (status === 404) return null;
      if (status === 401 || (status === 403 && id !== 'leetcode' && id !== 'codeforces')) throw signIn(name);
      // LeetCode and Codeforces also answer 403 when asked too often.
      if (status === 0 || status === 403 || status === 429 || status >= 500) continue;
      if (status >= 400) throw new Error(`${name} returned ${status}`);
      try {
        return use(text);
      } catch {
        continue; // A page instead of data, which is how some of these sites say "slow down".
      }
    }
    throw new Halt(`${name} is limiting requests. Refresh later to carry on.`);
  }

  try {
    return await work(site);
  } finally {
    if (ours !== undefined) await chrome.tabs.remove(ours).catch(() => {});
  }
}
