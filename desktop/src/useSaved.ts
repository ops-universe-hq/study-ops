import { useEffect, useRef, useState } from 'react';
import { loadSaved, setSaved } from './native';

// Saved problem ids. The file on disk is the truth: the screen changes at once, and goes back to
// what the file says if a change could not be kept.
export function useSaved(onError: (text: string) => void): [ReadonlySet<string>, (id: string, saved: boolean) => void] {
  const [ids, setIds] = useState<ReadonlySet<string>>(new Set());
  const queue = useRef(Promise.resolve()); // one change at a time, in the order they were made

  const reload = () => loadSaved().then(list => setIds(new Set(list)));
  useEffect(() => { queue.current = queue.current.then(reload).catch(e => onError(String(e))); }, []);

  const change = (id: string, saved: boolean) => {
    setIds(old => {
      const next = new Set(old);
      if (saved) next.add(id); else next.delete(id);
      return next;
    });
    queue.current = queue.current
      .then(() => setSaved(id, saved))
      .catch(e => { onError(String(e)); return reload(); })
      .catch(() => {}); // the first error is already on screen
  };
  return [ids, change];
}
