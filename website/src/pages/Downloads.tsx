import { useState } from 'react';
import { AI_POINTS, BUILDS, PLUGINS, SYNC_STEPS } from '../data/site';
import { browserName, useOS } from '../lib/hooks';

export default function Downloads() {
  const { os, arch } = useOS();
  const [all, setAll] = useState(false);
  const mine = BUILDS.filter(b => b.os === os);
  const shown = all || !mine.length ? BUILDS : mine;
  const label = { mac: 'macOS', windows: 'Windows', linux: 'Linux', mobile: 'a phone or tablet', other: 'your system' }[os];
  const suggested = (id: string) =>
    (os === 'mac' && id === 'mac-arm' && arch !== 'intel') || (os === 'mac' && id === 'mac-intel' && arch === 'intel') || (os === 'windows' && id === 'win');
  const br = browserName();
  const plugins = br === 'firefox' ? [...PLUGINS].reverse() : PLUGINS;
  return (
    <main>
      <section className="page-head band"><div className="wrap">
        <h1>Downloads</h1>
        <p className="lead">The desktop app, the sync extensions and the AI assistant are in the works. This is where they will live.</p>
      </div></section>

      <section className="band"><div className="wrap">
        <h2>Desktop app</h2>
        <p className="muted">{mine.length ? <>You're on <b>{label}</b>, so these builds come first.</> : <>You're on {label}. The desktop app is planned for macOS and Windows.</>}</p>
        <div className="tiles-3">
          {shown.map(b => (
            <div className={'panel' + (suggested(b.id) ? ' pick' : '')} key={b.id}>
              <b>{b.name}</b><span>{b.variant}</span><small>{b.note}</small>
              <button type="button" className="btn primary" disabled>Coming soon</button>
            </div>
          ))}
        </div>
        {mine.length > 0 && <button type="button" className="link-btn" aria-expanded={all} onClick={() => setAll(!all)}>{all ? 'Show only my system' : 'Show all systems'}</button>}
      </div></section>

      <section className="band tight-top"><div className="wrap">
        <h2>Plugins</h2>
        <p className="muted">Browser extensions that sync your submissions to your own GitHub repository.</p>
        <ol className="steps compact">{SYNC_STEPS.map((t, i) => <li key={i}><span>{t}</span></li>)}</ol>
        <div className="tiles-3">
          {plugins.map(p => (
            <div className={'panel' + (p.id === br ? ' pick' : '')} key={p.id}>
              <b>{p.name}</b><small>{p.text}</small>
              <button type="button" className="btn primary" disabled>Coming soon to {p.store}</button>
            </div>
          ))}
        </div>
      </div></section>

      <section className="band tight-top"><div className="wrap">
        <h2>AI assistant</h2>
        <p className="muted">A paid add-on that helps you solve problems with AI, using your own API key.</p>
        <div className="ai">
          <p className="plan"><b>Paid plan</b> <span>Pricing coming soon</span></p>
          <dl className="points">{AI_POINTS.map(([t, d]) => <div key={t}><dt>{t}</dt><dd>{d}</dd></div>)}</dl>
          <p className="fine">Made for practice and learning. Many platforms do not allow AI help during rated contests, so it is not meant for live contests.</p>
          <div className="cta-row">
            <button type="button" className="btn primary" disabled>Pricing coming soon</button>
            <a href="#contact">Ask to hear when it launches</a>
          </div>
        </div>
      </div></section>
    </main>
  );
}
