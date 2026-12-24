import type { ListKey } from './filters';

const HOLD = 1800; // how long the highlight stays

const flash = (el: HTMLElement) => {
  el.dataset.flash = '';
  setTimeout(() => { delete el.dataset.flash; }, HOLD);
};

// Takes the visitor from the hero to the filtered results: scrolls to the heading (the sticky header
// is allowed for by scroll-padding-top), moves focus there, then points out the filter that was
// applied. Call it straight after setting the filter. Instant when reduced motion is preferred.
export function revealResults(key: ListKey, value: string) {
  // pushState keeps Back working without the browser's own jump to the anchor.
  if (location.hash !== '#solutions') history.pushState(null, '', '#solutions');
  setTimeout(() => { // once the new filter has rendered
    const heading = document.querySelector<HTMLElement>('#solutions h2');
    if (!heading) return;
    const still = matchMedia('(prefers-reduced-motion: reduce)').matches;
    heading.focus({ preventScroll: true });

    // Get the sidebar ready before the page moves: a change of layout halfway can stop a smooth scroll.
    const option = document.querySelector<HTMLElement>(`.fopt[data-filter="${key}:${value}"]`);
    if (option) {
      option.closest('details')!.open = true;
      // The sidebar scrolls on its own; bring the option into its view without moving the page.
      const bar = option.closest<HTMLElement>('.sidebar')!;
      const o = option.getBoundingClientRect(), b = bar.getBoundingClientRect();
      if (o.top < b.top + 70 || o.bottom > b.bottom - 10) bar.scrollTop += o.top - b.top - b.height / 2;
    }
    // On small screens the sidebar is a closed drawer, so the chip above the results lights up too.
    const chip = [...document.querySelectorAll<HTMLElement>('#solutions .chips .chip')].find(c => c.textContent?.includes(value));

    let timer = 0;
    const arrived = () => {
      clearTimeout(timer);
      removeEventListener('scrollend', check);
      if (option) flash(option);
      if (chip) flash(chip);
    };
    // An earlier scroll may only be ending now, so make sure the heading really is at the top.
    const check = () => { const { top } = heading.getBoundingClientRect(); if (top >= 0 && top < 200) arrived(); };
    heading.scrollIntoView({ block: 'start', behavior: still ? 'instant' : 'smooth' });
    if (still) arrived();
    else { addEventListener('scrollend', check); timer = window.setTimeout(arrived, 2500); } // the timer covers browsers without scrollend
  }, 0);
}
