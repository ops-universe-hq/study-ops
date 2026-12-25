import type { ProblemFile } from '@site/data/types';
import { useSolution as useBundled } from '@site/lib/solution';
import { to } from '@site/lib/url';
import type { Message } from './Notice';
import bundled from './generated/library.json';
import { downloadedLibrary, installUpdate, refreshLibrary, type Stamp } from './native';
import { go } from './website';

// The library inside the app, or the newer one the user downloaded.
interface Library extends Stamp { problems: unknown[]; pages: Record<string, ProblemFile> }
let downloaded: Library | null = null;

/** Must finish before anything reads the problem list, so main.tsx loads the app after it. */
export async function openLibrary() {
  const text = await downloadedLibrary(bundled);
  if (text) downloaded = JSON.parse(text);
}
export const downloadedRows = () => downloaded?.problems;

export function useSolution(id: string | undefined): ReturnType<typeof useBundled> {
  const fromApp = useBundled(downloaded ? undefined : id);
  return downloaded ? { file: id ? downloaded.pages[id] : undefined, failed: false, retry: () => {} } : fromApp;
}

let updating = false;
async function update(version: string, show: (m: Message) => void) {
  if (updating) return;
  updating = true;
  const progress = (percent: number) => show({ text: percent < 100 ? `Downloading version ${version}: ${percent}%` : `Installing version ${version}. The app will restart.` });
  progress(0);
  try {
    await installUpdate(progress);
  } catch (e) {
    show({ text: String(e), acts: [{ label: 'Open the website', run: () => go(to('downloads/')) }] });
  }
  updating = false;
}

export async function checkForNew(show: (m: Message) => void): Promise<Message> {
  try {
    const { format, made, hash } = downloaded ?? bundled;
    const { problems, app } = await refreshLibrary({ format, made, hash });
    if (problems === null && !app) return { text: 'You have the latest solutions and app.', brief: true };
    const news = [
      problems !== null && `New solutions are ready. The library now has ${problems.toLocaleString('en')} problems.`,
      app && `Version ${app} of the app is out.`,
    ];
    return {
      text: news.filter(Boolean).join(' '),
      acts: [
        ...(problems !== null ? [{ label: 'Show solutions', run: () => location.reload() }] : []),
        ...(app ? [{ label: 'Update and restart', run: () => update(app, show) }] : []),
      ],
    };
  } catch (e) {
    return { text: String(e) };
  }
}
