import { useEffect, useState } from 'react';
import BuyButton from '../components/BuyButton';
import { ON_SALE, type Period } from '../data/payments';
import { FAQ, TIERS, TRIAL_DAYS, type Currency, type Tier } from '../data/site';
import { CAN_BUY } from '../lib/checkout';
import { inIndia } from '../lib/hooks';

const PERIODS: Period[] = ['monthly', 'yearly'];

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
        <p className="plan-price"><b>{money(yearly ? price.year! : price.month, currency)}</b>{!free && <span>{t.perPerson && 'per person '}{yearly ? '/ year' : '/ month'}</span>}</p>
        <p className="plan-period" key={period}>{free ? 'Free to use' : yearly ? `Billed yearly, saves ${saving(price)}%` : 'Billed monthly'}</p>
        {t.pick && <p className="plan-trial">Starts with a {TRIAL_DAYS}-day free trial</p>}
      </div>
      <ul className="checks">
        {t.items.map(i => <li key={i}><svg viewBox="0 0 20 20" aria-hidden="true"><path d="m5 10.5 3.3 3.3L15 7" /></svg>{i}</li>)}
      </ul>
      {CAN_BUY && t.id !== 'free'
        ? <BuyButton plan={t.id} period={period} price={people => money((yearly ? price.year! : price.month) * people, currency)} />
        : <a className={'btn ' + (t.pick ? 'primary' : 'ghost')} href={t.cta.href}>{t.cta.label}</a>}
    </article>
  );
}

export default function Pricing() {
  const [period, setPeriod] = useState<Period>('monthly');
  const currency: Currency = inIndia() ? 'INR' : 'USD';
  const saves = TIERS.map(t => saving(t.prices[currency])).filter(Boolean), save = Math.max(...saves);
  // #faq opens this page at the questions.
  useEffect(() => { if (location.hash === '#faq') document.getElementById('faq')?.scrollIntoView(); }, []);
  return (
    <main>
      <section className="page-head band pricing-head"><div className="wrap">
        <h1>Pricing</h1>
        <p className="lead">The library stays free. Pro and Teams add the AI assistant, progress tracking and team tools.{!ON_SALE && ' They aren’t on sale yet; these are the launch prices.'}</p>
        <fieldset className="period" data-period={period}>
          <legend className="sr">Billing period</legend>
          {PERIODS.map(p => (
            <label key={p}><input type="radio" className="sr" name="period" checked={period === p} onChange={() => setPeriod(p)} />
              <span>{p === 'monthly' ? 'Monthly' : <>Yearly <em>{saves.every(n => n === save) ? `Save ${save}%` : `Up to ${save}% off`}</em></>}</span></label>
          ))}
        </fieldset>
      </div></section>
      <section className="band"><div className="wrap">
        <div className="plans">{TIERS.map(t => <PlanCard key={t.name} t={t} period={period} currency={currency} />)}</div>
        <p className="plan-note">{currency === 'INR' ? 'Prices for India, in rupees. We keep them low so students pay a fair price, with no college email or ID needed.' : 'Prices in US dollars.'} The desktop app launches as a free beta.{CAN_BUY && <> By buying a plan, you agree to the <a href="#terms">Terms of Service</a> and <a href="#refunds">refund policy</a>.</>}</p>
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
