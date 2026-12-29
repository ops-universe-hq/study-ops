import { listFiles } from '../github/api.ts';
import { currentToken } from '../github/auth.ts';
import { alreadyThere } from '../layout.ts';
import { PLATFORMS } from '../platforms/index.ts';
import { DAILY_LIMIT, load, save, type Import } from '../storage.ts';
import { addPast, PER_COMMIT, retry } from '../sync.ts';
import type { PlatformId } from '../types.ts';
import { IMPORTERS, type Found, type Past } from './sites.ts';
import { Halt, withSite } from './tab.ts';

declare const IMPORT_PAUSE: number;
declare const GITHUB_CLIENT_ID: string;

/** Kept in this browser this often, so little is lost if it closes. GitHub gets them in larger commits. */
const BATCH = 10;
const DAY = 86_400_000;
const running = new Map<PlatformId, Promise<void>>();
const stopping = new Set<PlatformId>();

// One copy in memory, because the sites run side by side.
let imports: Partial<Record<PlatformId, Import>> = {};
async function update(id: PlatformId, change: Partial<Import>) {
  imports = { ...imports, [id]: { state: 'running', have: 0, ...imports[id], ...change } };
  await save('imports', imports);
}

/** Brings in every site's past solutions that aren't saved yet. Safe to repeat: what is already here is not read again. `limits` caps how many problems are read. */
export async function importPast(only?: PlatformId[], limits: Partial<Record<PlatformId, number | undefined>> = {}) {
  if (!running.size) imports = await load('imports');
  await Promise.all(PLATFORMS.filter(p => IMPORTERS[p.id] && (!only || only.includes(p.id))).map(async p => {
    if (stopping.has(p.id)) await running.get(p.id); // It was stopped a moment ago and is still finishing its last request.
    if (running.has(p.id)) return;
    const work = run(p.id, p.origin, limits[p.id]).finally(() => {
      running.delete(p.id);
      stopping.delete(p.id);
    });
    running.set(p.id, work);
    await work;
  }));
}

/** What was read so far is kept. */
export async function stopImport(only?: PlatformId[]) {
  if (!running.size) imports = await load('imports');
  for (const id of only ?? PLATFORMS.map(p => p.id)) {
    if (imports[id]?.state !== 'running') continue;
    if (running.has(id)) stopping.add(id);
    await update(id, { state: 'stopped', note: undefined });
  }
}

/** Carries on after the browser closed or stopped the background partway. */
export async function resumeImport() {
  const left = Object.entries(await load('imports')).filter(([, i]) => i.state === 'running') as [PlatformId, Import][];
  if (left.length) await importPast(left.map(([id]) => id), Object.fromEntries(left.map(([id, i]) => [id, i.limit])));
}

/** Runs the daily import if the user turned it on and a day has passed. Leaves out sites they have never brought anything in from. */
export async function importDaily(now = Date.now()) {
  const { on, last } = await load('daily');
  if (!on || now - last < DAY) return;
  await save('daily', { on, last: now });
  const [known, solved] = await Promise.all([load('imports'), load('solved')]);
  const used = PLATFORMS.map(p => p.id).filter(id => known[id]?.total || solved.some(s => s.submission.platform === id));
  if (used.length) await importPast(used, Object.fromEntries(used.map(id => [id, DAILY_LIMIT])));
}

/** The problems that are in the site's repository already. None if GitHub isn't connected or can't be asked, as reading one twice does no harm. */
async function onGitHub(id: PlatformId, list: string[]): Promise<Set<string>> {
  try {
    const repos = await load('repos');
    const repo = repos[id];
    const token = repo && await currentToken(GITHUB_CLIENT_ID);
    if (!token) return new Set();
    return alreadyThere(id, list, await listFiles(token, repo), { repo, shared: Object.values(repos).filter(r => r === repo).length > 1 });
  } catch {
    return new Set();
  }
}

async function run(id: PlatformId, origin: string, limit?: number) {
  try {
    await update(id, { state: 'running', total: undefined, have: 0, from: undefined, note: undefined, there: undefined, limit });
    if (!(await chrome.permissions.contains({ origins: [origin] }))) throw new Halt('The browser is blocking this site. Allow access in Settings.');
    await withSite(id, IMPORT_PAUSE, () => stopping.has(id), async site => {
      const { account, list, read, problem } = IMPORTERS[id]!;
      const name = await account(site);
      const { account: before, other } = imports[id]!;
      // Someone else's solutions could end up in the user's repository, so they decide. A daily run never does.
      if (name && before && name !== before && (name !== other || limit !== undefined)) {
        await update(id, { other: name });
        throw new Halt(`You're signed in as ${name}, but it was ${before} last time. To use ${name}, refresh again.`);
      }
      if (name) await update(id, { account: name, other: undefined });
      const all = await list(site, limit);
      const mine = (await load('solved')).filter(s => s.submission.platform === id).map(s => s.submission);
      const problems = new Set(mine.map(problem));
      const ids = new Set(mine.map(s => s.id));
      const there = new Set([...await onGitHub(id, all.map(p => p.problem))].filter(p => !problems.has(p)));
      const left = all.filter((p: Past) => !there.has(p.problem) && (!problems.has(p.problem) || (p.id !== undefined && !ids.has(p.id))));
      let have = all.length - left.length;
      await update(id, { total: all.length, have, from: { at: Date.now(), have }, there: there.size });

      let skipped = 0;
      let reason = '';
      let batch: Found[] = [];
      let unsent = 0;
      const flush = async (last = false) => {
        const done = batch;
        batch = [];
        await addPast(done);
        unsent += done.length;
        if (unsent < (last ? 1 : PER_COMMIT)) return;
        unsent = 0;
        void retry();
      };
      try {
        for (const past of left.slice(0, limit)) {
          if (limit !== undefined) await update(id, { limit: --limit });
          try {
            const found = await read(site, past);
            if (found) {
              batch.push(found);
              await update(id, { have: ++have });
            } else {
              skipped++;
              reason ||= 'It may be from a contest that is still running. Refresh later to add it.';
            }
          } catch (error) {
            if (error instanceof Halt) throw error;
            skipped++;
            reason = `${past.problem}: ${error instanceof Error ? error.message : String(error)}`;
          }
          if (batch.length >= BATCH) await flush();
        }
      } finally {
        await flush(true);
      }
      const later = all.length - have - skipped;
      const notes = [skipped && `${skipped} left out. ${reason}`, later && `Daily limit reached, ${later} left. Refresh to add them now.`];
      await update(id, { state: 'done', note: notes.filter(Boolean).join(' ') || undefined });
    }, IMPORTERS[id]!.slower);
  } catch (error) {
    await update(id, stopping.has(id) ? { state: 'stopped', note: undefined } : { state: 'failed', note: error instanceof Error ? error.message : String(error) });
  }
}
