import { LANGS, platformName } from '../data/site';
import type { Problem } from '../data/types';
import { problemPath, to } from '../lib/url';
import PlatformIcon from './PlatformIcon';

export default function ProblemCard({ p }: { p: Problem }) {
  return (
    <a className="card" href={to(problemPath(p))}>
      <div className="card-top">
        <span className="pname"><PlatformIcon id={p.platform} />{platformName(p.platform)}{p.num ? ` · #${p.num}` : ''}</span>
        {p.time && <span className="cx-chip">{p.time}</span>}
      </div>
      <h3>{p.title}</h3>
      {p.summary && <p>{p.summary}</p>}
      <div className="row">
        {p.diff && <span className={'diff ' + p.diff.toLowerCase()}>{p.diff}</span>}
        {p.wanted && <span className="wanted">Wanted</span>}
        {p.topics.map(t => <span className="tag" key={t}>{t}</span>)}
      </div>
      <div className="row">{p.langs.map(l => <span className="lang" key={l}>{LANGS[l]}</span>)}</div>
    </a>
  );
}
