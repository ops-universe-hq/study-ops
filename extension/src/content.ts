import { codechef } from './platforms/codechef.ts';
import { gfg } from './platforms/gfg.ts';
import { hackerrank } from './platforms/hackerrank.ts';
import { leetcode } from './platforms/leetcode.ts';
import { toast } from './toast.ts';
import type { Detector, Message, SyncResult } from './types.ts';

// The page's own requests show up here as they finish, so nothing on the page is changed or intercepted.
function watch(detector: Detector) {
  const seen = new Set<string>();
  new PerformanceObserver(list => {
    for (const entry of list.getEntries()) {
      const request = new URL(entry.name, location.href);
      const id = detector.match(request, new URL(location.href));
      if (!id || seen.has(id)) continue;
      seen.add(id);
      void sync(detector, id, request);
    }
  }).observe({ type: 'resource', buffered: true });
}

async function sync(detector: Detector, id: string, request: URL) {
  try {
    const submission = await detector.resolve(id, request);
    if (!submission) return;
    const message: Message = { type: 'sync', submission };
    const result = (await chrome.runtime.sendMessage(message)) as SyncResult;
    if (result.status === 'synced') toast(`Synced to ${result.repo}`, 'ok', result.url);
    else if (result.status === 'duplicate') toast(`Already in ${result.repo}`, 'ok', result.url);
    else toast(result.message, result.status === 'saved' ? 'ok' : 'warn');
  } catch (error) {
    // The extension was updated or reloaded while this tab stayed open.
    if (!chrome.runtime?.id) toast('study-ops was updated. Reload this page, then submit again to save it.', 'warn');
    else toast(`Not saved: ${error instanceof Error ? error.message : String(error)}`, 'warn');
  }
}

switch (location.hostname) {
  case 'leetcode.com': watch(leetcode); break;
  case 'www.hackerrank.com': watch(hackerrank()); break;
  case 'www.codechef.com': watch(codechef()); break;
  case 'www.geeksforgeeks.org': watch(gfg()); break;
}
