# Payments

study-ops takes payments through [Dodo Payments](https://dodopayments.com/), which is the seller on the receipt and handles tax, cards, UPI, PayPal and licence keys.

**Nothing is on sale yet.** The published site shows no checkout until `ON_SALE` is `true` in [`website/src/data/payments.ts`](../website/src/data/payments.ts).

## How it works

1. The pricing page links to Dodo's hosted checkout for the chosen plan. No server is involved.
2. The buyer pays on Dodo's page. Dodo sets the price and the trial, so changing the link can't change what someone pays.
3. Dodo emails a receipt and licence key, and sends the buyer back to the site's thank-you page.
4. An app that unlocks Pro must check the licence key with Dodo. The thank-you page is not proof of payment, because anyone can type its address.

**There are no secrets in the website.** Product and business IDs are public. An API key or webhook secret is not, so never put one in this repository. The site doesn't need either.

## Set up Dodo

Do this in **test mode** first. Test and live mode keep separate products, so repeat it in live mode later, or copy the products across.

### Products

Create four subscription products:

| Product | Price | India price | Repeats | Trial |
| --- | --- | --- | --- | --- |
| Pro monthly | $4 | ₹149 | Every month | 14 days |
| Pro yearly | $40 | ₹1,199 | Every year | 14 days |
| Teams monthly | $3 | ₹99 | Every month | 0 days |
| Teams yearly | $30 | ₹990 | Every year | 0 days |

For each one:

- Set the price in US dollars, then tick **Localized pricing**, choose **By country**, and add India with the rupee price.
- For Teams, the price is for one person. The site sends the number of people as the quantity.
- Leave **Trial Amount** empty, so the trial is free.

These prices must match `TIERS` in `website/src/data/site.ts`, and the trial must match `TRIAL_DAYS`. Changing one doesn't change the other.

### Settings

- **Entitlements:** create a License Key entitlement with **No expiration** and attach it to all four products. Teams buyers get one key per person.
- **Adaptive Currency:** turn it on, so buyers elsewhere can pay in their own currency. UPI subscriptions need it if the Dodo account is outside India.
- **Settings → Subscriptions:** turn on **Prevent Trial Misuse**, so nobody can repeat the free trial. Keep both cancellation options on, because the refund policy describes them.

### Add the IDs

Replace the `REPLACE_…` values in `website/src/data/payments.ts`:

- each product's ID, which starts with `pdt_`
- the business ID, which starts with `bus_`. It's in the customer portal's **Static Link**

## Test it

Run `npm run dev` in `website/` and open the pricing page. The dev server shows the test checkout; a build doesn't.

| To test | Use |
| --- | --- |
| A card that works | `4242 4242 4242 4242`, 06/32, 123 |
| An Indian card that works | `4576 2389 1277 1450`, 06/32, 123 |
| A card that's declined | `4000 0000 0000 0002`, 06/32, 123 |
| UPI | `success@upi` or `failure@upi`, with an Indian billing address |

Check the price for a billing address in India and one elsewhere. Cancel test subscriptions afterwards, or they keep renewing with pretend payments.

## Before going on sale

- [ ] What Pro and Teams promise is built and works, including the licence check.
- [ ] The Terms, Privacy Policy and Refund Policy are approved, and the details in `website/src/data/policies.ts` are filled in. They're drafted in `website/src/pages/Policies.tsx` and the published site doesn't show them until then. Dodo's website review asks for them.
- [ ] Dodo has approved the account and the site's address.
- [ ] The live products exist and their IDs are in `payments.ts`.
- [ ] `ON_SALE` is `true`. The "not on sale" note goes away and the live checkout appears.
