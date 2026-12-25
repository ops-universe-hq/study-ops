import { useEffect, useState } from 'react';
import { FAQ, TIERS, type Currency, type Tier } from '../data/site';
import { inIndia } from '../lib/hooks';

const PERIODS = ['monthly', 'yearly'] as const;
type Period = (typeof PERIODS)[number];

const money = (n: number, c: Currency) => new Intl.NumberFormat(c === 'INR' ? 'en-IN' : 'en-US', { style: 'currency', currency: c, maximumFractionDigits: 0 }).format(n);
const saving = ({ month, year }: { month: number; year?: number }) => year ? Math.round((1 - year / (month * 12)) * 100) : 0;

function PlanCard({ t, period, currency }: { t: Tier; period: Period; currency: Currency }) {
  const price = t.prices[currency];
  const yearly = period === 'yearly' && !!price.year;
  const free = price.month === 0;
  return (
    <article className={'plan-card' + (t.pick ? ' popular' : '')}>
      {t.pick && <p className="popular-tag">Recommended</p>}
      <div className="plan-top">
        <h2>{t.name}</h2>
        <p className="plan-for">{t.for}</p>
        <p className="plan-price"><b>{money(yearly ? price.year! : price.month, currency)}</b>{!free && <span>{t.perPerson ? 'per person / month' : yearly ? '/ year' : '/ month'}</span>}</p>
        <p className="plan-period" key={period}>{free ? 'Free to use' : yearly ? `Billed yearly, saves ${saving(price)}%` : 'Billed monthly'}</p>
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
  const currency: Currency = inIndia() ? 'INR' : 'USD';
  const save = Math.max(...TIERS.map(t => saving(t.prices[currency])));
  // #faq opens this page at the questions.
  useEffect(() => { if (location.hash === '#faq') document.getElementById('faq')?.scrollIntoView(); }, []);
  return (
    <main>
      <section className="page-head band pricing-head"><div className="wrap">
        <h1>Pricing</h1>
        <p className="lead">The library stays free. Pro and Teams add the AI assistant, progress tracking and team tools. They aren’t on sale yet; these are the launch prices.</p>
        <fieldset className="period" data-period={period}>
          <legend className="sr">Billing period</legend>
          {PERIODS.map(p => (
            <label key={p}><input type="radio" className="sr" name="period" checked={period === p} onChange={() => setPeriod(p)} />
              <span>{p === 'monthly' ? 'Monthly' : <>Yearly <em>Save {save}%</em></>}</span></label>
          ))}
        </fieldset>
      </div></section>
      <section className="band"><div className="wrap">
        <div className="plans">{TIERS.map(t => <PlanCard key={t.name} t={t} period={period} currency={currency} />)}</div>
        <p className="plan-note">{currency === 'INR' ? 'Prices for India, in rupees.' : 'Prices in US dollars.'} The desktop app launches as a free beta.</p>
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
