import { codechef } from './platforms/codechef.ts';
import { codeforces, follow, followed } from './platforms/codeforces.ts';
import { gfg } from './platforms/gfg.ts';
import { hackerearth } from './platforms/hackerearth.ts';
import { hackerrank } from './platforms/hackerrank.ts';
import { leetcode } from './platforms/leetcode.ts';
import { headersFor } from './platforms/read.ts';
import { toast } from './toast.ts';
import type { Detector, Message, PageReply, PageRequest, Submission, SyncReply } from './types.ts';

// The page's own requests show up here as they finish, so nothing on the page is changed or intercepted.
function watch(detector: Detector) {
  const seen = new Set<string>();
  new PerformanceObserver((list, observer) => {
    // The extension was updated or removed. After an update, a new copy of this script takes over.
    if (!chrome.runtime?.id) return observer.disconnect();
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
  const note = (text: string) => {
    const message: Message = { type: 'noticed', platform: detector.id, note: text };
    if (chrome.runtime?.id) void chrome.runtime.sendMessage(message).catch(() => {});
  };
  let submission: Submission | undefined;
  try {
    note('Waiting for the verdict.');
    const verdict = await detector.resolve(id, request);
    if (detector.id === 'codeforces') followed();
    if (!verdict || typeof verdict === 'string') return note(verdict || 'Not accepted, so not saved.');
    submission = verdict;
    // GitHub can take a few seconds, so say right away that it was noticed.
    toast({ kind: 'saving', heading: 'Accepted. Saving…', submission });
    const message: Message = { type: 'sync', submission };
    const result = (await chrome.runtime.sendMessage(message)) as SyncReply;
    const { update } = result;
    note('message' in result ? result.message : `${result.status === 'synced' ? 'Synced to' : 'Already in'} ${result.repo}`);
    if ('url' in result) {
      const [heading, text] = result.status === 'synced' ? ['Solved and saved', `Synced to ${result.repo}`] : ['Solved again', `Already in ${result.repo}`];
      toast({ kind: 'ok', heading, submission, text, detail: result.path.slice(0, result.path.lastIndexOf('/')), link: result.url, update });
    } else if (result.status === 'held') toast({ kind: 'warn', heading: 'Kept off GitHub', submission, text: result.message, detail: 'Saved only in this browser. To send it, remove that part and submit again.', update });
    else if (result.status === 'saved') toast({ kind: 'ok', heading: 'Solved and saved', submission, text: result.message, detail: 'Only in this browser', update });
    else toast({ kind: 'warn', heading: result.message.startsWith('Not saved') ? 'Not saved' : 'Not on GitHub yet', submission, text: result.message, update });
  } catch (error) {
    note(`Not saved: ${error instanceof Error ? error.message : String(error)}`);
    // The extension was updated or reloaded while this tab stayed open.
    if (!chrome.runtime?.id) toast({ kind: 'warn', heading: 'Not saved', submission, text: 'study-ops was updated. Reload this page, then submit again to save it.' });
    else toast({ kind: 'warn', heading: 'Not saved', submission, text: error instanceof Error ? error.message : String(error) });
  }
}

/** Makes requests to this site for the background, which has no sign-in here of its own. */
async function answer(request: PageRequest): Promise<PageReply> {
  if (request.type === 'ping') return { status: 200, text: '' };
  const { origin } = new URL(request.url);
  if (![location.origin, 'https://practiceapi.geeksforgeeks.org', 'https://utilapi.geeksforgeeks.org'].includes(origin)) throw new Error(`Unexpected address: ${origin}`);
  // Only LeetCode asks for this, and another site may refuse a header it doesn't know.
  const csrf = location.hostname === 'leetcode.com' && /(?:^|;\s*)csrftoken=([^;]+)/.exec(document.cookie)?.[1];
  const response = await fetch(request.url, {
    credentials: 'include',
    cache: 'no-store',
    headers: { accept: 'application/json', ...headersFor(request.url), ...(request.body && { 'content-type': 'application/json' }), ...(request.body && csrf && { 'x-csrftoken': csrf }) },
    ...(request.body && { method: 'POST', body: request.body }),
  });
  return { status: response.status, text: await response.text() };
}

function start() {
  chrome.runtime.onMessage.addListener((request: PageRequest, sender, reply) => {
    if (sender.id !== chrome.runtime.id) return;
    // Status 0 stands for a request that never got an answer.
    answer(request).then(reply, () => reply({ status: 0, text: '' }));
    return true;
  });
  switch (location.hostname) {
    case 'leetcode.com': watch(leetcode); break;
    case 'www.hackerrank.com': watch(hackerrank()); break;
    case 'www.codechef.com': watch(codechef()); break;
    case 'www.geeksforgeeks.org': watch(gfg()); break;
    case 'www.hackerearth.com': watch(hackerearth()); break;
    case 'codeforces.com': follow((id, request) => void sync(codeforces(), id, request)); break;
  }
}

// The background also puts this script into tabs that were already open. A copy left by an older version has no ID any more.
const page = globalThis as { studyOps?: { id?: string } };
if (!page.studyOps?.id) {
  page.studyOps = chrome.runtime;
  start();
}
