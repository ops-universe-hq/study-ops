/** How a site's data is read: by the content script itself after a submit, or through one of the site's tabs for past solutions. */
export interface Reader {
  json<T>(url: string): Promise<T | null>;
  /** A page. `ok` says whether it is the expected one, because these sites may answer with another page when asked too often. */
  text(url: string, ok: (html: string) => boolean): Promise<string>;
}

const sleep = (ms: number) => new Promise(resolve => setTimeout(resolve, ms));

/** Reads with the page's own sign-in. `waitMs` is only changed by tests. */
export function pageReader(name: string, waitMs = 3000): Reader {
  async function read<T>(url: string, use: (response: Response) => Promise<T | undefined>): Promise<T | null> {
    for (let attempt = 0; attempt < 5; attempt++) {
      if (attempt) await sleep(waitMs);
      const response = await fetch(url, { credentials: 'include', cache: 'no-store', headers: headersFor(url) });
      if (response.status === 404) return null;
      if (response.status === 429 || response.status >= 500) continue;
      if (!response.ok) throw new Error(`${name} returned ${response.status}`);
      const found = await use(response);
      if (found !== undefined) return found;
    }
    throw new Error(`${name} did not return what was expected`);
  }
  return {
    json: <T>(url: string) => read<T>(url, async r => (await r.json().catch(() => undefined)) as T | undefined),
    text: async (url, ok) => (await read(url, async r => { const html = await r.text(); return ok(html) ? html : undefined; })) ?? '',
  };
}

/** HackerEarth's own page marks these requests this way. */
export const headersFor = (url: string): Record<string, string> => (/^https:\/\/www\.hackerearth\.com\/.*AJAX\//.test(url) ? { 'x-requested-with': 'XMLHttpRequest' } : {});

const NAMED: Record<string, string> = { lt: '<', gt: '>', quot: '"', apos: "'", nbsp: ' ', amp: '&' };

/** The text of a piece of HTML that has no tags in it, as a browser would show it in a code box. */
export const unescape = (html: string) => html.replace(/\r\n?/g, '\n').replace(/^\n/, '')
  .replace(/&(?:#(\d+)|#x([\da-f]+)|(\w+));/gi, (all, dec, hex, name) =>
    (name ? NAMED[name.toLowerCase()] : String.fromCodePoint(dec ? Number(dec) : parseInt(hex, 16))) ?? all);
