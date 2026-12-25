import { useState, type CSSProperties } from 'react';
import { REPO, TOTAL } from '../data/site';
import { copyText, useInView } from '../lib/hooks';

const CLONE = 'git clone https://github.com/ops-universe-hq/study-ops.git';
const GUIDE = `${REPO}/blob/main/CONTRIBUTING.md`;
const JOBS = [
  { t: 'Fix an explanation', d: 'Each problem has a README.md with its summary and approach.', href: `${GUIDE}#readmemd` },
  { t: 'Add a language', d: 'Drop your solution into the problem’s folder.', href: `${GUIDE}#files` },
  { t: 'Bring in a platform', d: 'Open an issue and tell us which one is missing.', href: `${REPO}/issues/new/choose` },
];
const TREE: [depth: number, name: string, isNew?: boolean][] = [
  [0, 'solutions/'], [1, 'leetcode/'], [2, '0001-two-sum/'], [3, 'README.md'], [3, 'solution.cpp'], [3, 'solution.py'], [3, 'solution.js', true],
];
const at = (i: number, pad = 0) => ({ '--i': i, '--pad': pad }) as CSSProperties;

export default function OpenSource() {
  const [ref, view] = useInView<HTMLElement>();
  const [copied, setCopied] = useState(false);
  return (
    <section className={'band tight-top opens ' + view} id="open" ref={ref}>
      <div className="wrap">
        <div className="os-panel">
          <div className="os-copy">
            <h2>Open source from day one</h2>
            <p className="lead">All {TOTAL.toLocaleString('en-US')} solutions are folders in a <a href={REPO}>public repository</a>, free to use under the MIT license. Anyone can make them better.</p>
            <ul className="os-jobs">
              {JOBS.map(j => (
                <li key={j.t}><a href={j.href}><span><b>{j.t}</b>{j.d}</span><svg viewBox="0 0 16 16" aria-hidden="true"><path d="m6 3 5 5-5 5" /></svg></a></li>
              ))}
            </ul>
            <div className="cta-row">
              <a className="btn primary" href={REPO}>Star on GitHub</a>
              <a className="btn ghost" href={GUIDE}>Read the guide</a>
            </div>
          </div>
          <div className="os-term">
            <div className="os-bar"><span className="wy-dots" aria-hidden="true"><i /><i /><i /></span>
              <button type="button" className="btn ghost" onClick={() => copyText(CLONE, () => { setCopied(true); setTimeout(() => setCopied(false), 2000); })}><span aria-live="polite">{copied ? 'Copied' : 'Copy command'}</span></button>
            </div>
            <div className="os-body">
              <p className="os-line" style={at(0)}><i>$</i> {CLONE}</p>
              <p className="os-line" style={at(1)}><i>$</i> cd study-ops</p>
              <div className="os-tree" aria-hidden="true">
                {TREE.map(([pad, name, isNew], i) => <p key={name} className={'os-row' + (name.endsWith('/') ? ' dir' : '') + (isNew ? ' new' : '')} style={at(i, pad)}>{name}{isNew && <em>Your solution</em>}</p>)}
              </div>
              <p className="os-merged" aria-hidden="true"><svg viewBox="0 0 16 16"><path d="m3 8.5 3.5 3.5L13 4.5" /></svg>Pull request merged</p>
            </div>
          </div>
        </div>
      </div>
    </section>
  );
}
