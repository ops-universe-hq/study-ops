import { useEffect, useState } from 'react';

// Types a word, pauses, deletes it and moves to the next. Shows the first word, still, when the
// visitor prefers reduced motion. The visible letters are hidden from screen readers; the caller
// gives the full sentence separately.
export default function Typewriter({ words, typeMs = 70, deleteMs = 38, holdMs = 1600 }: { words: string[]; typeMs?: number; deleteMs?: number; holdMs?: number }) {
  const reduce = typeof matchMedia === 'function' && matchMedia('(prefers-reduced-motion: reduce)').matches;
  const [i, setI] = useState(0);
  const [n, setN] = useState(reduce ? words[0].length : 0);
  const [del, setDel] = useState(false);
  useEffect(() => {
    if (reduce) return;
    const word = words[i];
    let t: number;
    if (!del && n < word.length) t = window.setTimeout(() => setN(n + 1), typeMs);
    else if (!del) t = window.setTimeout(() => setDel(true), holdMs);
    else if (n > 0) t = window.setTimeout(() => setN(n - 1), deleteMs);
    else t = window.setTimeout(() => { setDel(false); setI((i + 1) % words.length); }, 260);
    return () => clearTimeout(t);
  }, [n, del, i, words, typeMs, deleteMs, holdMs, reduce]);
  return (
    <span className="typer" aria-hidden="true">
      <span className="typed">{words[i].slice(0, n)}</span><span className="caret" />
    </span>
  );
}
