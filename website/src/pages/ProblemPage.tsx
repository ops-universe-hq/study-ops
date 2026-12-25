import { useEffect, useState } from 'react';
import CodeTabs from '../components/CodeTabs';
import PlatformIcon from '../components/PlatformIcon';
import ProblemCard from '../components/ProblemCard';
import WriteUp from '../components/WriteUp';
import { loadEntry } from '../data/library';
import { FEATURE } from '../data/problems';
import { LANGS, PLATFORMS, REPO } from '../data/site';
import type { Entry, Platform, Problem } from '../data/types';
import { related } from '../lib/filters';

// Window positions for the walkthrough example, computed rather than typed.
function steps(s: string) {
  const w = new Set<string>(); let l = 0, best = 0; const out: { l: number; r: number; best: number }[] = [];
  for (let r = 0; r < s.length; r++) {
    while (w.has(s[r])) { w.delete(s[l]); l++; }
    w.add(s[r]); best = Math.max(best, r - l + 1); out.push({ l, r, best });
  }
  return out;
}

function Walkthrough() {
  return (
    <>
      <h2>Walkthrough on "{FEATURE.example}"</h2>
      <ol className="window">
        {steps(FEATURE.example).map((st, i) => (
          <li key={i}>
            <span className="cells">{[...FEATURE.example].map((c, j) => (
              <span key={j} className={j >= st.l && j <= st.r ? 'in' : ''} data-new={j === st.r}>{c}</span>
            ))}</span>
            <span className="note">Window "{FEATURE.example.slice(st.l, st.r + 1)}", best so far {st.best}</span>
          </li>
        ))}
      </ol>
    </>
  );
}

type Loaded = 'loading' | 'failed' | Entry | null;

function Code({ p, pf, entry }: { p: Problem; pf: Platform; entry: Loaded }) {
  if (p.wanted) return (
    <>
      <h2>Wanted</h2>
      <p>This problem doesn't have a solution yet. If you've solved it, you can add yours with a pull request.</p>
      <p><a className="btn primary" href={`${REPO}/blob/main/CONTRIBUTING.md#submit-a-problem-and-wanted-problems`}>How to add a solution</a></p>
    </>
  );
  return (
    <>
      <h2>{entry && typeof entry === 'object' && entry.solutions.length > 1 ? 'Solutions' : 'Solution'}</h2>
      {entry === 'loading' ? <p className="fine" role="status">Loading the code…</p>
        : entry === 'failed' ? <p role="alert">The code didn't load. Check your connection, then <button type="button" className="more" onClick={() => location.reload()}>reload the page</button>.</p>
        : entry ? <CodeTabs solutions={entry.solutions} />
        : <p>The code for this one isn't on the site yet. It will be here once {pf.name} is added to the library.</p>}
    </>
  );
}

function Page({ p }: { p: Problem }) {
  const [entry, setEntry] = useState<Loaded>('loading');
  useEffect(() => {
    let live = true;
    loadEntry(p).then(e => live && setEntry(e), () => live && setEntry('failed'));
    return () => { live = false; };
  }, [p]);
  const pf = PLATFORMS.find(x => x.id === p.platform)!;
  const rel = related(p);
  const text = entry && typeof entry === 'object' ? entry.text : '';
  const facts: [string, string | undefined][] = [
    ...(/^## Complexity/m.test(text) ? [] : [['Time', p.time], ['Space', p.space]] as [string, string | undefined][]),
    ['Solved in', p.langs.map(l => LANGS[l]).join(', ')],
  ];
  return (
    <main className="band">
      <div className="wrap">
        <p><a href="#solutions">Back to solutions</a></p>
        <p className="meta"><span className="pname"><PlatformIcon id={pf.id} />{pf.name}</span>{p.num ? ` · #${p.num}` : ''} · <span className={'diff ' + p.diff.toLowerCase()}>{p.diff}</span>{p.wanted && <> <span className="wanted">Wanted</span></>}</p>
        <h1>{p.title}</h1>
        {(p.topics.length > 0 || p.pattern) && <ul className="tags">{p.topics.map(t => <li key={t}>{t}</li>)}{p.pattern && <li className="pat">{p.pattern}</li>}</ul>}
        <div className="ide">
          <div>
            <h2>The problem</h2>
            {p.summary ? <p>{p.summary}</p> : <p className="soon-text">Description coming soon.</p>}
            <p><a className="out" href={p.url}>Read the full problem statement on {pf.name}</a></p>
            <p className="fine">Problem statements belong to {pf.name}, so study-ops links to them.</p>
            <WriteUp text={text} />
            {p.id === FEATURE.id && <Walkthrough />}
            <dl className="cx">{facts.map(([k, v]) => v && <div key={k}><dt>{k}</dt><dd>{v}</dd></div>)}</dl>
          </div>
          <div><Code p={p} pf={pf} entry={entry} /></div>
        </div>
        {rel.length > 0 && <><h2 className="gap">Related problems</h2><div className="grid">{rel.map(r => <ProblemCard key={r.id} p={r} />)}</div></>}
      </div>
    </main>
  );
}

export default function ProblemPage({ problem: p }: { problem: Problem | null }) {
  if (!p) return <main className="band wrap"><h1>Problem not found</h1><a href="#solutions">Back to solutions</a></main>;
  return <Page key={p.id} p={p} />; // keyed, so each problem starts fresh
}
