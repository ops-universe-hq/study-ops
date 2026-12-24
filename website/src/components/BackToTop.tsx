import { useEffect, useRef, useState } from 'react';

// Smooth unless the visitor prefers reduced motion. From the keyboard, focus follows to the header.
export function toTop(e: React.MouseEvent) {
  scrollTo({ top: 0, behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'instant' : 'smooth' });
  if (e.detail === 0) document.querySelector<HTMLElement>('.site-header .logo')?.focus({ preventScroll: true });
}

const R = 21, LENGTH = 2 * Math.PI * R;

// Round button that fades in once the hero (or the first screen, on other pages) has scrolled
// away. The ring shows how far down the page you are.
export default function BackToTop() {
  const [shown, setShown] = useState(false);
  const ring = useRef<SVGCircleElement>(null);
  useEffect(() => {
    const on = () => {
      const hero = document.querySelector('.hero');
      setShown(hero ? hero.getBoundingClientRect().bottom < 0 : scrollY > innerHeight * 0.8);
      const max = document.documentElement.scrollHeight - innerHeight;
      if (ring.current) ring.current.style.strokeDashoffset = String(LENGTH * (1 - (max > 0 ? Math.min(1, scrollY / max) : 0)));
    };
    on();
    addEventListener('scroll', on, { passive: true });
    addEventListener('resize', on);
    return () => { removeEventListener('scroll', on); removeEventListener('resize', on); };
  }, []);
  return (
    <button type="button" className={'to-top' + (shown ? ' shown' : '')} aria-label="Back to top" onClick={toTop}>
      <svg viewBox="0 0 48 48" aria-hidden="true">
        <circle className="track" cx="24" cy="24" r={R} />
        <circle className="ring" ref={ring} cx="24" cy="24" r={R} strokeDasharray={LENGTH} strokeDashoffset={LENGTH} />
        <path d="M24 32V17M17.5 23.5 24 17l6.5 6.5" />
      </svg>
    </button>
  );
}
