import ProblemCard from '../components/ProblemCard';
import TopicLinks from '../components/TopicLinks';
import { LANGS, LIVE_PLATFORMS, and, platformName } from '../data/site';
import { PROBLEMS } from '../data/problems';
import type { Problem } from '../data/types';
import { EMPTY, type Filters } from '../lib/filters';
import type { Route } from '../lib/routes';
import { problemPath, to } from '../lib/url';

const n = (x: number, one = 'problem') => `${x.toLocaleString('en-US')} ${one}${x === 1 ? '' : 's'}`;
const langsOf = (list: Problem[]) => (Object.keys(LANGS) as (keyof typeof LANGS)[]).map(l => ({ l, c: list.filter(p => p.langs.includes(l)).length })).filter(x => x.c).sort((a, b) => b.c - a.c).map(x => LANGS[x.l]);

const Titles = ({ list }: { list: Problem[] }) => (
  <ul className="titles">{list.map(p => <li key={p.id}><a href={to(problemPath(p))}>{p.num ? `${p.num}. ` : ''}{p.title}</a>{p.diff && <small>{p.diff}</small>}</li>)}</ul>
);

// The page of one platform or one topic: the explained problems as cards, then every problem as a link.
export default function ListPage({ of, setFilters }: { of: Extract<Route, { view: 'platform' | 'topic' }>; setFilters: (f: Filters) => void }) {
  const byPlatform = of.view === 'platform';
  const list = byPlatform ? PROBLEMS.filter(p => p.platform === of.platform.id && !p.wanted) : of.topic.problems;
  const name = byPlatform ? of.platform.name : of.topic.name;
  const explained = list.filter(p => p.explained);
  const narrow: Partial<Filters> = byPlatform ? { platform: of.platform.id } : of.topic.isTopic ? { topics: [name] } : { patterns: [name] };
  const groups = byPlatform ? [] : LIVE_PLATFORMS.map(p => ({ p, list: list.filter(x => x.platform === p.id) })).filter(g => g.list.length);
  return (
    <main>
      <section className="page-head band"><div className="wrap">
        <h1>{byPlatform ? `${name} solutions` : `${name} problems and solutions`}</h1>
        <p className="lead">{n(list.length)} {byPlatform ? `from ${name}` : `from ${and(groups.map(g => platformName(g.p.id)))}`}, with code in {and(langsOf(list).slice(0, 3))}.{explained.length > 0 && ` ${explained.length} ${explained.length === 1 ? 'has' : 'have'} a written summary so far.`}</p>
        <a className="btn primary" href={to('#solutions')} onClick={() => setFilters({ ...EMPTY, ...narrow })}>Search and filter these</a>
      </div></section>
      <section className="band"><div className="wrap">
        {explained.length > 0 && <><h2>Start with these</h2><div className="grid">{explained.map(p => <ProblemCard key={p.id} p={p} />)}</div></>}
        {byPlatform
          ? <><h2 className="gap">All {n(list.length, `${name} problem`)}</h2><Titles list={list} /></>
          : groups.map(g => <div key={g.p.id}><h2 className="gap">{name} on {g.p.name}</h2><Titles list={g.list} /></div>)}
        <TopicLinks skip={byPlatform ? of.platform.id : of.topic.slug} label="More platforms and topics" />
      </div></section>
    </main>
  );
}
