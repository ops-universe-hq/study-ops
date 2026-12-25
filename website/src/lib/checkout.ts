import { DODO, ON_SALE, type PaidPlan, type Period } from '../data/payments';
import { POLICIES_READY } from '../data/policies';
import { inIndia } from './hooks';

const mode = ON_SALE ? 'live' : 'test';
const account = DODO[mode];
const HOST = mode === 'live' ? 'https://checkout.dodopayments.com' : 'https://test.checkout.dodopayments.com';
const isSet = (id: string) => /^pdt_\w+$/.test(id);

/** Test checkout, which only the dev server shows. */
export const PREVIEW = !ON_SALE && import.meta.env.DEV;
// Selling needs the policies and every live ID, so a missing one leaves the "Ask about Pro" buttons rather than a broken checkout.
export const CAN_BUY = PREVIEW || (ON_SALE && POLICIES_READY && Object.values(account.products).every(p => Object.values(p).every(isSet)));

/** Dodo's hosted checkout for a plan, or null while its product ID is missing. Dodo sets the price, not this link. */
export function checkoutUrl(plan: PaidPlan, period: Period, seats = 1): string | null {
  const id = account.products[plan][period];
  if (!isSet(id)) return null;
  const q = new URLSearchParams({ quantity: String(seats), redirect_url: `${location.origin}${import.meta.env.BASE_URL}?checkout=done` });
  // Dodo charges the rupee price when the billing country is India. The buyer can still change it there.
  if (inIndia()) q.set('country', 'IN');
  return `${HOST}/buy/${id}?${q}`;
}

/** Where customers change their card or cancel. They sign in with a link sent to their email. */
export const PORTAL = /^bus_\w+$/.test(account.business)
  ? `https://${mode === 'live' ? '' : 'test.'}customer.dodopayments.com/login/${account.business}` : null;

export type Receipt = { result: 'paid' | 'pending' | 'failed'; keys: string[] };
let receipt: Receipt | null = null;

// Dodo sends the buyer back with the result in the address, including their email and licence key. Read it once,
// then take it out of the address so it isn't left in the browser history or a shared link. Anyone can type
// these values, so they only choose what the page says. The apps must check the licence key with Dodo.
export function readReturn() {
  const q = new URLSearchParams(location.search);
  if (q.get('checkout') !== 'done') return;
  const status = q.get('status') ?? '';
  receipt = {
    result: /^(succeeded|active)$/.test(status) ? 'paid' : /^(failed|cancelled|expired)$/.test(status) ? 'failed' : 'pending',
    keys: (q.get('license_key') ?? '').split(',').map(k => k.trim()).filter(k => /^[\w-]{6,80}$/.test(k)),
  };
  history.replaceState(null, '', `${location.pathname}#thanks`);
}
export const getReceipt = () => receipt;
