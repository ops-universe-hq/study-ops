import Explorer from '../components/Explorer';
import Hero from '../components/Hero';
import OpenSource from '../components/OpenSource';
import TopicLinks from '../components/TopicLinks';
import Story from '../components/Story';
import Ways from '../components/Ways';
import type { Filters } from '../lib/filters';

export default function Home({ filters, setFilters }: { filters: Filters; setFilters: (f: Filters) => void }) {
  return (
    <main>
      <Hero f={filters} set={setFilters} />
      <Story />
      <section className="band" id="solutions">
        <div className="wrap">
          <h2 tabIndex={-1}>Browse the solutions</h2>
          <p className="lead section-lead">Narrow it down by platform, difficulty, topic and language, then open any card for the code.</p>
          <Explorer f={filters} set={setFilters} />
          <TopicLinks />
        </div>
      </section>
      <Ways />
      <OpenSource />
    </main>
  );
}
