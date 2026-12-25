import type { ProblemFile } from '@site/data/types';
import { useSolution as useBundled } from '@site/lib/solution';
import type { Message } from './Notice';
import bundled from './generated/library.json';
import { downloadedLibrary, refreshLibrary, type Stamp } from './native';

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

export async function checkForNew(): Promise<Message> {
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
        ...(app ? [{ label: 'Get the app', run: () => { location.hash = 'downloads'; } }] : []), // opens the browser; see website.ts
      ],
    };
  } catch (e) {
    return { text: String(e) };
  }
}
