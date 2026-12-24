import CodeTabs from '../components/CodeTabs';
import PlatformIcon from '../components/PlatformIcon';
import ProblemCard from '../components/ProblemCard';
import { FEATURE } from '../data/problems';
import { LANGS, PLATFORMS } from '../data/site';
import type { Problem } from '../data/types';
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

export default function ProblemPage({ problem: p }: { problem: Problem | null }) {
  if (!p) return <main className="band wrap"><h1>Problem not found</h1><a href="#solutions">Back to solutions</a></main>;
  const pf = PLATFORMS.find(x => x.id === p.platform)!;
  const feat = p.id === FEATURE.id;
  const rel = related(p);
  return (
    <main className="band">
      <div className="wrap">
        <p><a href="#solutions">Back to solutions</a></p>
        <p className="meta"><span className="pname"><PlatformIcon id={pf.id} />{pf.name}</span>{p.num ? ` · #${p.num}` : ''} · <span className={'diff ' + p.diff.toLowerCase()}>{p.diff}</span></p>
        <h1>{p.title}</h1>
        <ul className="tags">{p.topics.map(t => <li key={t}>{t}</li>)}<li className="pat">{p.pattern}</li></ul>
        <div className="ide">
          <div>
            <h2>The problem</h2>
            <p>{p.summary}</p>
            <p><a className="out" href={p.url}>Read the full problem statement on {pf.name}</a></p>
            <p className="fine">Problem statements belong to {pf.name}, so study-ops links to them. The approach, explanation and code here are the project's own.</p>
            <h2>Approach: {p.pattern.toLowerCase()}</h2>
            {feat ? (
              <>
                <ol>{FEATURE.approach.map((t, i) => <li key={i}>{t}</li>)}</ol>
                <h3>Walkthrough on "{FEATURE.example}"</h3>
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
                <p>{FEATURE.why}</p>
                <dl className="cx"><div><dt>Time</dt><dd>{FEATURE.time}</dd></div><div><dt>Space</dt><dd>{FEATURE.space}</dd></div></dl>
              </>
            ) : (
              <>
                <dl className="cx"><div><dt>Time</dt><dd>{p.time}</dd></div><div><dt>Solved in</dt><dd>{p.langs.map(l => LANGS[l]).join(', ')}</dd></div></dl>
                <p className="fine">For now the full walkthrough and code tabs are filled in for one problem: <a href={'#' + FEATURE.id}>Longest Substring Without Repeating Characters</a>. The importer will load every write-up from the solution repos.</p>
              </>
            )}
          </div>
          <div>
            {feat ? (
              <>
                <h2>Solution</h2>
                <CodeTabs code={FEATURE.code} />
                <p className="fine">The C++ is the accepted solution in <a href={FEATURE.source}>leetcode-ops</a>. The other languages follow the same approach.</p>
              </>
            ) : (
              <><h2>Related problems</h2><div className="grid">{rel.map(r => <ProblemCard key={r.id} p={r} />)}</div></>
            )}
          </div>
        </div>
        {feat && <><h2 className="gap">Related problems</h2><div className="grid">{rel.map(r => <ProblemCard key={r.id} p={r} />)}</div></>}
      </div>
    </main>
  );
}
