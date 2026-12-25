import hljs from 'highlight.js/lib/core';
import python from 'highlight.js/lib/languages/python';
import { FEATURE, PROBLEMS } from '../data/problems';
import { PLATFORMS } from '../data/site';
import Logo from './Logo';
import PlatformIcon from './PlatformIcon';

hljs.registerLanguage('python', python);
const HTML = hljs.highlight(FEATURE.code.py ?? '', { language: 'python' }).value;
const open = PROBLEMS.find(p => p.id === FEATURE.id);
const LIST = PROBLEMS.filter(p => p.platform === 'leetcode' && p.summary && p.diff).slice(0, 9);

// A picture of the desktop app: the same three panes as desktop/, drawn with the site's data and theme.
export default function AppPreview({ windows }: { windows: boolean }) {
  return (
    <div className={'appwin' + (windows ? ' win' : '')} role="img" aria-label="The study-ops desktop app: platforms on the left, a list of problems, and a solution open beside it">
      <div className="aw-side" aria-hidden="true">
        {!windows && <div className="aw-dots"><i /><i /><i /></div>}
        <p className="aw-brand"><Logo />study-ops</p>
        <p className="aw-h">Platforms</p>
        <p className="aw-nav on"><PlatformIcon id="all" />All platforms</p>
        {PLATFORMS.map(p => <p className="aw-nav" key={p.id}><PlatformIcon id={p.id} />{p.name}{p.soon && <em>Soon</em>}</p>)}
        <p className="aw-h">Difficulty</p>
        {['Easy', 'Medium', 'Hard'].map(d => <p className="aw-nav" key={d}><i className={'aw-dot ' + d.toLowerCase()} />{d}</p>)}
      </div>
      <div className="aw-list" aria-hidden="true">
        <p className="aw-search">Search or jump<kbd>{windows ? 'Ctrl K' : '⌘K'}</kbd></p>
        {LIST.map(p => (
          <div className={'aw-row' + (p.id === FEATURE.id ? ' on' : '')} key={p.id}>
            <b>{p.title}</b><span>#{p.num}</span>
            <small><i className={'aw-dot ' + p.diff!.toLowerCase()} />{p.diff}</small><small>{p.time}</small>
          </div>
        ))}
      </div>
      <div className="aw-read" aria-hidden="true">
        {windows && <div className="aw-ctl"><svg viewBox="0 0 60 10"><path d="M0 5h10M25 0h10v10H25zM50 0l10 10M60 0 50 10" /></svg></div>}
        <p className="aw-meta"><PlatformIcon id="leetcode" />LeetCode #{open?.num}</p>
        <p className="aw-title">{open?.title}</p>
        <p className="aw-tags"><span className="diff medium">{open?.diff}</span><span>{open?.pattern}</span><span>{FEATURE.time}</span></p>
        <ol>{FEATURE.approach.map(t => <li key={t}>{t}</li>)}</ol>
        <div className="aw-code"><p><b>Python</b>C++<span>Java</span><span>JavaScript</span></p><pre><code className="hljs" dangerouslySetInnerHTML={{ __html: HTML }} /></pre></div>
      </div>
    </div>
  );
}
