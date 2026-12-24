import { useEffect, useState } from 'react';
import { FAQ, TIERS } from '../data/site';

const PERIODS = ['monthly', 'yearly'] as const;
type Period = (typeof PERIODS)[number];
type Tier = (typeof TIERS)[number];
const PLANS = TIERS.filter(t => !t.addon), ADDONS = TIERS.filter(t => t.addon);

function PlanCard({ t, period }: { t: Tier; period: Period }) {
  return (
    <article className={'plan-card' + (t.pick ? ' popular' : '') + (t.addon ? ' addon' : '')}>
      {t.pick && <p className="popular-tag">Most popular</p>}
      <div className="plan-top">
        <h2>{t.name}</h2>
        <p className="plan-for">{t.for}</p>
        {/* Prices are not decided. Once they are, show the one for `period` here. */}
        <p className="plan-price">Pricing coming soon</p>
        {t.name !== 'Free' && <p className="plan-period" key={period}>Billed {period}</p>}
      </div>
      <ul className="checks">
        {t.items.map(i => <li key={i}><svg viewBox="0 0 20 20" aria-hidden="true"><path d="m5 10.5 3.3 3.3L15 7" /></svg>{i}</li>)}
      </ul>
      <a className={'btn ' + (t.pick ? 'primary' : 'ghost')} href={t.cta.href}>{t.cta.label}</a>
    </article>
  );
}

export default function Pricing() {
  const [period, setPeriod] = useState<Period>('monthly');
  // #faq opens this page at the questions.
  useEffect(() => { if (location.hash === '#faq') document.getElementById('faq')?.scrollIntoView(); }, []);
  return (
    <main>
      <section className="page-head band pricing-head"><div className="wrap">
        <h1>Pricing</h1>
        <p className="lead">The library stays free. Paid plans add progress tracking, team tools and the AI assistant. Prices will be announced before launch.</p>
        <fieldset className="period" data-period={period}>
          <legend className="sr">Billing period</legend>
          {PERIODS.map(p => (
            <label key={p}><input type="radio" className="sr" name="period" checked={period === p} onChange={() => setPeriod(p)} />
              <span>{p === 'monthly' ? 'Monthly' : <>Yearly <em>Save</em></>}</span></label>
          ))}
        </fieldset>
      </div></section>
      <section className="band"><div className="wrap">
        <div className="plans">{PLANS.map(t => <PlanCard key={t.name} t={t} period={period} />)}</div>
        {ADDONS.map(t => <PlanCard key={t.name} t={t} period={period} />)}
        <div className="panel tracks">
          <b>Interview prep tracks</b>
          <p>Curated lists of problems for interview practice, ordered from warm-up to hard. Partners such as bootcamps can sponsor a track, and sponsored tracks are always labelled.</p>
        </div>
      </div></section>
      <section className="band tight-top" id="faq"><div className="wrap faq">
        <div><h2>Questions, answered</h2><p className="muted">Something else on your mind? <a href="#contact">Ask us</a>.</p></div>
        <div>{FAQ.map(([q, a]) => <details key={q}><summary>{q}</summary><p>{a}</p></details>)}</div>
      </div></section>
    </main>
  );
}
