import { COVERED, LIVE_PLATFORMS, PLATFORMS, TOTAL } from '../data/site';
import type { Filters } from '../lib/filters';
import { go } from '../lib/navigate';
import { to } from '../lib/url';
import { tilt } from '../lib/tilt';
import CountUp from './CountUp';
import PlatformIcon from './PlatformIcon';
import DevScene from './DevScene';
import HeroSearch from './HeroSearch';
import Typewriter from './Typewriter';

const WORDS = LIVE_PLATFORMS.map(p => p.name);

// Search and platform tiles on the left, the developer scene on the right.
export default function Hero({ f, set }: { f: Filters; set: (f: Filters) => void }) {
  const pick = (id: string) => { set({ ...f, platform: id }); go(to('#solutions')); };
  return (
    <section className="hero band" {...tilt}>
      <div className="wrap">
        <div className="hero-copy">
          <h1>
            <span className="sr">Pick your platform and find the solution, on {COVERED}.</span>
            <span className="h1-line" aria-hidden="true">Pick your platform.</span>
            <span className="h1-line" aria-hidden="true">Find the solution on <Typewriter words={WORDS} /></span>
          </h1>
          <p className="lead">The code for {TOTAL.toLocaleString('en-US')} problems, with written explanations being added. Open source, and free to browse.</p>
          <HeroSearch f={f} set={set} />
          <div className="tiles" role="group" aria-label="Choose a platform">
            <button type="button" data-brand="all" aria-pressed={f.platform === 'all'} onClick={() => pick('all')}><PlatformIcon id="all" /><b>All</b><small><CountUp id="hero-all" value={TOTAL} /></small><i aria-hidden="true">→</i></button>
            {PLATFORMS.map(p => (
              <button type="button" key={p.id} data-brand={p.id} className={p.soon ? 'soon' : ''} aria-pressed={f.platform === p.id} onClick={() => pick(p.id)}>
                <PlatformIcon id={p.id} /><b>{p.name}</b><small>{p.soon ? 'Coming soon' : <CountUp id={`hero-${p.id}`} value={p.count} />}</small><i aria-hidden="true">→</i>
              </button>
            ))}
          </div>
        </div>
        <DevScene />
      </div>
    </section>
  );
}
