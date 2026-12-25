import { useEffect, useState } from 'react';
import type { ProblemFile } from '../data/types';

const cache = new Map<string, ProblemFile>();
// The code that came inside the page's own HTML, so opening a problem directly needs no second request.
export const seed = (id: string, file: ProblemFile) => { cache.set(id, file); };

// Loads a problem's code when its page opens. `failed` covers being offline or a missing file.
export function useSolution(id: string | undefined) {
  const [state, setState] = useState<{ id?: string; file?: ProblemFile; failed?: boolean }>({});
  const [attempt, setAttempt] = useState(0);
  useEffect(() => {
    if (!id || cache.has(id)) return;
    let live = true;
    fetch(`${import.meta.env.BASE_URL}code/${id}.json`)
      .then(r => (r.ok ? r.json() : Promise.reject(new Error(String(r.status)))))
      .then((file: ProblemFile) => { cache.set(id, file); if (live) setState({ id, file }); })
      .catch(() => { if (live) setState({ id, failed: true }); });
    return () => { live = false; };
  }, [id, attempt]);
  const mine = state.id === id ? state : {};
  return { file: (id && cache.get(id)) || mine.file, failed: !!mine.failed, retry: () => { setState({}); setAttempt(n => n + 1); } };
}
