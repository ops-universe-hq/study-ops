import { PLATFORMS, TOTAL } from '../data/site';
import type { Filters } from '../lib/filters';
import { tilt } from '../lib/tilt';
import CountUp from './CountUp';
import PlatformIcon from './PlatformIcon';
import DevScene from './DevScene';
import HeroSearch from './HeroSearch';
import Typewriter from './Typewriter';

// Search and platform tiles on the left, the developer scene on the right.
export default function Hero({ f, set }: { f: Filters; set: (f: Filters) => void }) {
  const pick = (id: string) => { set({ ...f, platform: id }); location.hash = 'solutions'; };
  return (
    <section className="hero band" {...tilt}>
      <div className="wrap">
        <div className="hero-copy">
          <h1>
            <span className="sr">Pick your platform and find the solution, on LeetCode, GeeksforGeeks, HackerRank, Codeforces and CodeChef.</span>
            <span className="h1-line" aria-hidden="true">Pick your platform.</span>
            <span className="h1-line" aria-hidden="true">Find the solution on <Typewriter words={PLATFORMS.map(p => p.name)} /></span>
          </h1>
          <p className="lead">Worked solutions with the approach and the code, for the five platforms developers practise on most. Open source, and free to browse.</p>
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
