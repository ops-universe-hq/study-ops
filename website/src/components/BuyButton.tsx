import { useState } from 'react';
import { SEATS, type PaidPlan, type Period } from '../data/payments';
import { TRIAL_DAYS } from '../data/site';
import { PREVIEW, checkoutUrl } from '../lib/checkout';

// Goes to Dodo's checkout. Pro starts its trial; Teams asks how many people first.
export default function BuyButton({ plan, period, price }: { plan: PaidPlan; period: Period; price: (people: number) => string }) {
  const [typed, setTyped] = useState(String(SEATS.start));
  const [missing, setMissing] = useState(false);
  const teams = plan === 'teams';
  const n = Number(typed), valid = !teams || (Number.isInteger(n) && n >= SEATS.min && n <= SEATS.max);
  const url = valid ? checkoutUrl(plan, period, teams ? n : 1) : null;
  const label = teams ? 'Buy Teams' : `Start ${TRIAL_DAYS}-day free trial`, look = 'btn ' + (teams ? 'ghost' : 'primary');
  const each = `/ ${period === 'yearly' ? 'year' : 'month'}`;
  return (
    <div className="buy">
      {teams && (
        <label className="seats">People
          <input type="number" inputMode="numeric" min={SEATS.min} max={SEATS.max} value={typed} aria-invalid={!valid} aria-describedby="seats-note" onChange={e => setTyped(e.target.value)} />
        </label>
      )}
      <p className="buy-note" id={teams ? 'seats-note' : undefined} aria-live="polite">
        {!valid ? `Choose between ${SEATS.min} and ${SEATS.max} people.` : teams ? `${price(n)} ${each} in total` : `Then ${price(1)} ${each}, unless you cancel first.`}
      </p>
      {url
        ? <a className={look} href={url}>{label}</a>
        : <button type="button" className={look} disabled={!valid} onClick={() => setMissing(true)}>{label}</button>}
      {PREVIEW && <p className="buy-test" role="status">{missing && !url && valid ? `No test product ID yet for ${plan}, ${period}. Add it in src/data/payments.ts.` : 'Test checkout, only on this computer.'}</p>}
    </div>
  );
}
