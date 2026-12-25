import { useState } from 'react';
import Explorer from '../components/Explorer';
import Hero from '../components/Hero';
import Story from '../components/Story';
import { REPO } from '../data/site';
import type { Filters } from '../lib/filters';
import { copyText } from '../lib/hooks';

const CLONE = 'git clone https://github.com/ops-universe-hq/study-ops.git';

export default function Home({ filters, setFilters }: { filters: Filters; setFilters: (f: Filters) => void }) {
  const [copied, setCopied] = useState(false);
  return (
    <main>
      <Hero f={filters} set={setFilters} />
      <Story />
      <section className="band" id="solutions">
        <div className="wrap">
          <h2 tabIndex={-1}>Browse the solutions</h2>
          <p className="lead section-lead">Narrow it down by platform, difficulty, topic and language, then open any card for the code.</p>
          <Explorer f={filters} set={setFilters} />
        </div>
      </section>
      <section className="band" id="platform">
        <div className="wrap">
          <h2>One project, three ways in</h2>
          <div className="three">
            <div><b>Website</b>Search and study every solution, with the approach, complexity and code side by side.<span className="state">You're looking at it</span></div>
            <div><b>Desktop app</b>The same library offline on macOS and Windows.<span className="state">Coming soon</span></div>
            <div><b>Sync extensions</b>Extensions for Chrome, Firefox, Edge and Safari that commit your accepted submissions to your own GitHub repository.<span className="state">Coming soon</span></div>
          </div>
        </div>
      </section>
      <section className="band tight-top">
        <div className="wrap split">
          <div>
            <h2>Open source from day one</h2>
            <p className="lead">Fix an explanation, add a language or bring in a new platform. Every solution is a folder in a <a href={REPO}>public repository</a>.</p>
          </div>
          <div className="term">
            <button type="button" className="copy" onClick={() => copyText(CLONE, () => setCopied(true))}>{copied ? 'Copied' : 'Copy'}</button>
            <span className="p">$</span> {CLONE}<br /><span className="p">$</span> cd study-ops
          </div>
        </div>
      </section>
    </main>
  );
}
