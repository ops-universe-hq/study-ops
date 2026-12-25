import type { ReactNode } from 'react';
import { ON_SALE } from '../data/payments';
import { POLICIES_READY, POLICY, REFUND_DAYS, SHOW_POLICIES } from '../data/policies';
import { REPO, TRIAL_DAYS } from '../data/site';
import { PORTAL } from '../lib/checkout';

export type PolicyId = 'terms' | 'privacy' | 'refunds';
type Section = [heading: string, body: ReactNode];

const Fill = ({ value, name }: { value: string | null; name: string }) => value ? <>{value}</> : <mark className="to-fill">{name} to be added</mark>;
const Owner = () => <Fill value={POLICY.owner} name="Legal name" />;
const Email = () => POLICY.email ? <a href={`mailto:${POLICY.email}`}>{POLICY.email}</a> : <Fill value={null} name="Email address" />;
const Portal = () => PORTAL ? <a href={PORTAL}>customer portal</a> : <>customer portal</>;
const DODO = <a href="https://dodopayments.com/">Dodo Payments</a>;
const Who = () => <p>study-ops is run by <Owner />, <Fill value={POLICY.address} name="Postal address" />. Email <Email />.</p>;

const PAGES: Record<PolicyId, { title: string; short: ReactNode; sections: Section[] }> = {
  terms: {
    title: 'Terms of Service',
    short: 'The library is free and open source. Pro and Teams are subscriptions that renew until you cancel. Please use the solutions to learn, and follow the rules of the sites you practise on.',
    sections: [
      ['Who we are', <><Who /><p>By using study-ops or buying a plan, you agree to these terms. If you don’t agree, please don’t use it.</p></>],
      ['The free library', <>
        <p>You don’t need an account to read the solutions. The code in our <a href={REPO}>public repository</a> is under the <a href={`${REPO}/blob/main/LICENSE`}>MIT license</a>, which lets you use, change and share it if you keep the license notice.</p>
        <p>We work to keep solutions correct, but some may contain mistakes or be out of date. Test them before you rely on them.</p>
      </>],
      ['Using it fairly', <>
        <p>Use study-ops to learn. Don’t use it to:</p>
        <ul>
          <li>break the rules of a coding platform, contest, course, employer or interview</li>
          <li>break the law, or harm or overload the site</li>
          <li>get around the limits of a paid plan, or share or resell licence keys</li>
        </ul>
      </>],
      ['Pro and Teams', <>
        <p>The <a href="#pricing">pricing page</a> shows what each plan includes and costs. Pro is for one person. Teams is for the number of people you buy it for, and each of them gets their own licence key.</p>
        <p>If you’re under 18, ask a parent or guardian to buy the plan for you.</p>
      </>],
      ['Payment', <p>{DODO} is the seller for every purchase. It takes the payment, adds any tax that applies, and sends your receipt. Its <a href="https://dodopayments.com/legal/buyer-terms">buyer terms</a> apply to the purchase as well as these.</p>],
      ['Free trial', <p>Pro starts with a {TRIAL_DAYS}-day free trial, once per person. You may be asked for a payment method at the start. If you don’t cancel before the trial ends, the plan begins and you’re charged for the first month or year.</p>],
      ['Renewal and cancelling', <>
        <p>Plans renew every month or year, at the price you agreed to, until you cancel. You can cancel at any time in the <Portal />, and the <a href="#refunds">Refund and Cancellation Policy</a> explains what happens next.</p>
        <p>If we raise the price of your plan, we’ll email you at least 30 days before it applies to you, so you can cancel first.</p>
      </>],
      ['The AI assistant', <p>The assistant uses an API key you get from an AI provider. That provider bills you separately, and its own terms apply. AI answers can be wrong, so check them. The assistant never submits anything for you.</p>],
      ['What you contribute', <p>When you add a solution or explanation, you confirm it’s yours to share, and you share it under the MIT license. Please don’t copy problem statements, which belong to each platform.</p>],
      ['Names and trademarks', <p>LeetCode, GeeksforGeeks, HackerRank, Codeforces, CodeChef and other names belong to their owners. study-ops isn’t affiliated with or endorsed by them.</p>],
      ['Changes and interruptions', <p>We may change, pause or stop parts of study-ops. If we stop a paid plan for good, we’ll refund the part of your current period you haven’t used. We may end a plan that is used to break these terms.</p>],
      ['Our responsibility', <>
        <p>study-ops is provided as it is. As far as the law allows, we don’t promise that it will always be available or free of mistakes, or that it will help you pass an interview. We aren’t responsible for indirect losses, and our total responsibility to you is limited to what you paid for study-ops in the 12 months before the problem.</p>
        <p>Nothing here takes away rights the law gives you as a consumer, or limits responsibility that can’t legally be limited.</p>
      </>],
      ['Law', <p>The laws of India apply to these terms, and the courts of <Fill value={POLICY.courts} name="City" /> hear any dispute. If you’re a consumer elsewhere, you also keep the protections and courts your local law gives you. Please write to us first, because most problems can be put right quickly.</p>],
      ['Changes to these terms', <p>If we make an important change, we’ll update the date above and email people with a paid plan before it applies.</p>],
    ],
  },
  privacy: {
    title: 'Privacy Policy',
    short: 'You can read the whole library without an account. We don’t use analytics, ads or tracking cookies, and we never see your full card number.',
    sections: [
      ['Who is responsible', <Who />],
      ['When you browse', <>
        <ul>
          <li><b>Your theme choice</b> (light, dark or system) is saved in your browser. It isn’t sent to us.</li>
          <li><b>Your time zone</b> is read in your browser to show prices in rupees or dollars. It isn’t saved. If you go to the checkout from an Indian time zone, the link tells Dodo Payments to start with India as the country.</li>
          <li><b>Your IP address</b> is logged by GitHub, which hosts the site, to keep it secure. We don’t receive those logs. See <a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement">GitHub’s privacy statement</a>.</li>
        </ul>
        <p>We don’t set cookies on this site, and we don’t build a profile of you.</p>
      </>],
      ['When you write to us', <>
        <p>If you email us, we get your address and whatever you write, and use them to reply.</p>
        <p>The contact and submission forms on this site aren’t connected yet, so what you type in them isn’t sent to us or saved. We’ll update this page before that changes.</p>
      </>],
      ['When you contribute on GitHub', <p>Issues, pull requests and your GitHub name are public, and stay in the project’s history. GitHub’s privacy statement covers them.</p>],
      ['When you buy a plan', <>
        <p>{DODO} collects your name, email, billing address and payment details, and handles them under its <a href="https://dodopayments.com/legal/privacy-policy">privacy policy</a>. It shares with us what we need to run your plan: your name, email, billing details, what you bought, its status and your licence key. We never receive your full card number.</p>
        <p>When you come back from the checkout, your browser receives the result, your email and your licence key in the page address. The page reads them to show you the result, then removes them from the address. It doesn’t save them.</p>
      </>],
      ['The apps and the AI assistant', <p>The desktop app, browser extensions and AI assistant aren’t released yet. Before each one is, we’ll explain here what it stores and sends.</p>],
      ['Why we’re allowed to use it', <p>We use purchase details to provide the plan you bought and to meet tax and accounting law. We use your messages to answer you, which is in both our interests. We don’t sell personal data, or use it for advertising.</p>],
      ['Who else sees it', <p>Only GitHub, Dodo Payments and our email provider, for the reasons above, or an authority when the law requires it. They may process data in other countries, with the safeguards the law asks of them.</p>],
      ['How long we keep it', <p>We keep messages for up to two years after the last one, and purchase records for as long as tax law requires. After that we delete them.</p>],
      ['Your choices', <>
        <p>You can ask us for a copy of your personal data, or to correct or delete it, by writing to <Email />. You can also withdraw a permission you gave us. We’ll reply within 30 days. For payment details, you can also ask Dodo Payments directly.</p>
        <p>If you’re unhappy with our answer, you can complain to the data protection authority where you live. In India, that’s the Data Protection Board of India.</p>
      </>],
      ['Children', <p>Anyone can read the library without giving us personal data. People under 18 should ask a parent or guardian before writing to us or buying a plan.</p>],
      ['Changes', <p>If we change how we use personal data, we’ll update this page and its date, and email people with a paid plan about anything important.</p>],
    ],
  },
  refunds: {
    title: 'Refund and Cancellation Policy',
    short: <>Cancel whenever you like. If you’ve been charged and change your mind, ask within {REFUND_DAYS} days and we’ll refund that payment in full.</>,
    sections: [
      ['Cancelling', <>
        <p>Open the <Portal />, sign in with the email you used to buy, and choose <b>Cancel subscription</b>. You can cancel:</p>
        <ul>
          <li><b>at the next billing date</b>, and keep your plan until then</li>
          <li><b>straight away</b>, which also ends your plan and licence key at once</li>
        </ul>
        <p>Either way, you won’t be charged again. If you can’t get in, write to <Email /> and we’ll cancel it for you.</p>
      </>],
      ['During the free trial', <p>Cancel before the {TRIAL_DAYS} days are up and you pay nothing.</p>],
      ['Refunds', <>
        <p>You can have a full refund of any payment for Pro or Teams, including a renewal, if you ask <b>within {REFUND_DAYS} days</b> of being charged. You don’t need to give a reason. The plan that payment was for then ends.</p>
        <p>After {REFUND_DAYS} days we don’t usually refund the rest of a month or year. We will always put it right if you were charged by mistake or charged twice, or if the plan doesn’t work and we can’t fix it.</p>
        <p>If the law where you live gives you more time or more rights, those apply instead.</p>
      </>],
      ['How to ask', <p>Write to <Email /> from the email you used to buy, with your payment ID from the receipt if you have it. We’ll reply within 2 working days.</p>],
      ['Getting your money back', <p>{DODO} sends the refund to the card, UPI account or wallet you paid with. Once we approve it, your bank may take several working days to show it. The refund includes the tax you paid.</p>],
      ['Teams', <p>The person who bought the plan can cancel it or ask for a refund. When a plan ends, everyone’s licence key stops working.</p>],
      ['If something looks wrong', <p>Please write to us before you dispute a charge with your bank. It’s usually faster, and we can fix a mistake straight away.</p>],
    ],
  },
};

export default function Policies({ id }: { id: PolicyId }) {
  const { title, short, sections } = PAGES[id];
  if (!SHOW_POLICIES) return <main><section className="page-head band"><div className="wrap"><h1>{title}</h1><p className="lead">This page isn’t ready yet. {!ON_SALE && 'Nothing is on sale until it is.'}</p></div></section></main>;
  return (
    <main>
      <section className="page-head band"><div className="wrap policy">
        <h1>{title}</h1>
        <p className="policy-date">In effect from <Fill value={POLICY.date} name="Date" /></p>
        {!POLICIES_READY && <p className="buy-test">Draft for review. Published pages don’t show this until it’s approved.</p>}
      </div></section>
      <section className="band"><div className="wrap policy">
        <div className="panel policy-short"><h2>In short</h2><p>{short}</p></div>
        {sections.map(([heading, body]) => <section key={heading}><h2>{heading}</h2>{body}</section>)}
        <p className="policy-more">Also see: {(Object.keys(PAGES) as PolicyId[]).filter(x => x !== id).map((x, i) => <span key={x}>{i > 0 && ' and '}<a href={'#' + x}>{PAGES[x].title}</a></span>)}.</p>
      </div></section>
    </main>
  );
}
