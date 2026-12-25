import { useEffect, useLayoutEffect, useRef, useState } from 'react';

// The built HTML holds the final number; the count starts over before the browser next paints.
const useBeforePaint = typeof window === 'undefined' ? useEffect : useLayoutEffect;
const MS = 1400;
// Numbers that have already run, so moving between pages doesn't replay them.
const done = new Set<string>();
const still = () => !('IntersectionObserver' in window) || matchMedia('(prefers-reduced-motion: reduce)').matches;

// Counts from 0 to `value` the first time it scrolls into view. `id` names the number so it runs
// once per visit. The final text always holds the width, and screen readers only get the final text.
export default function CountUp({ id, value, prefix = '', suffix = '' }: { id: string; value: number; prefix?: string; suffix?: string }) {
  const ref = useRef<HTMLSpanElement>(null);
  const [n, setN] = useState(value);
  useBeforePaint(() => {
    if (done.has(id) || still() || !ref.current) { setN(value); return; }
    setN(0);
    let raf = 0;
    const io = new IntersectionObserver(es => {
      if (!es.some(e => e.isIntersecting)) return;
      io.disconnect();
      let start: number | undefined;
      const step = (t: number) => {
        start ??= t;
        const p = Math.min(1, (t - start) / MS);
        setN(Math.round(value * (1 - (1 - p) ** 3)));
        if (p < 1) raf = requestAnimationFrame(step);
        else done.add(id);
      };
      raf = requestAnimationFrame(step);
    }, { threshold: 0.5 });
    io.observe(ref.current);
    return () => { io.disconnect(); cancelAnimationFrame(raf); };
  }, [id, value]);
  const text = (x: number) => prefix + x.toLocaleString('en-US') + suffix;
  return (
    <span className="countup" ref={ref} data-final={text(value)}>
      <span aria-hidden="true">{text(n)}</span><span className="sr">{text(value)}</span>
    </span>
  );
}
