import { useEffect, useRef, useState } from 'react';
import { CONTACT, REPO, TAB_LABELS } from '../data/site';
import { sendContact } from '../lib/contact';
import { to } from '../lib/url';

type Field = { id: string; label: string; required?: string; placeholder?: string; url?: boolean; options?: string[] };
type Reason = { id: string; title: string; text: string; icon: JSX.Element; subject: string; heading: string; msgLabel: string; msgHint: string; fields: Field[]; tip?: JSX.Element };

const REASONS: Reason[] = [
  {
    id: 'wrong', title: 'Report a wrong solution', text: 'Something fails, or the explanation is off.',
    icon: <><path d="M12 4 3 19.5h18L12 4Z" /><path d="M12 10v4.5M12 17v.1" /></>,
    subject: 'Wrong solution', heading: 'Which solution needs fixing?',
    msgLabel: 'What goes wrong?', msgHint: 'A failing input, and what you expected instead, helps most.',
    fields: [
      { id: 'problem', label: 'Problem name', required: 'Tell us which problem it is.', placeholder: 'For example, Two Sum' },
      { id: 'link', label: 'Link to the problem', url: true, placeholder: 'https://' },
      { id: 'lang', label: 'Language', options: ['All or not sure', ...Object.values(TAB_LABELS)] },
      { id: 'kind', label: 'What is wrong', options: ['Wrong answer', 'Too slow', 'Unclear explanation', 'Typo or formatting', 'Something else'] },
    ],
  },
  {
    id: 'request', title: 'Request a problem or platform', text: 'Tell us what is missing from the library.',
    icon: <><rect x="4" y="4" width="16" height="16" rx="4" /><path d="M12 8.5v7M8.5 12h7" /></>,
    subject: 'Request', heading: 'What should we add?',
    msgLabel: 'Why would it help?', msgHint: 'A sentence or two is plenty.',
    fields: [
      { id: 'type', label: 'I am requesting a', options: ['Problem', 'Platform'] },
      { id: 'what', label: 'Name', required: 'Tell us the problem or platform name.', placeholder: 'For example, Merge k Sorted Lists' },
      { id: 'link', label: 'Link', url: true, placeholder: 'https://' },
    ],
    tip: <>Have the details, or a solution to share? <a href={to('submit/')}>Submit the problem</a> instead.</>,
  },
  {
    id: 'partner', title: 'Partnership / sponsorship', text: 'Bootcamps, colleges, sponsors and tools.',
    icon: <><circle cx="8.5" cy="9" r="3.5" /><circle cx="16.5" cy="10" r="2.5" /><path d="M2.5 19c.6-3.2 3-5 6-5s5.4 1.8 6 5M16 15c2.8 0 4.8 1.4 5.5 4" /></>,
    subject: 'Partnership', heading: 'Tell us about the partnership',
    msgLabel: 'What do you have in mind?', msgHint: 'Your goals, audience and rough timing are a good start.',
    fields: [
      { id: 'org', label: 'Organization', required: 'Add your organization.' },
      { id: 'site', label: 'Website', url: true, placeholder: 'https://' },
    ],
  },
  {
    id: 'feedback', title: 'Feedback', text: 'An idea, or something that could be better.',
    icon: <><path d="M4 5.5h16v11h-8.5L7 20v-3.5H4v-11Z" /><path d="M8 9.5h8M8 12.5h5" /></>,
    subject: 'Feedback', heading: 'What is on your mind?',
    msgLabel: 'Your feedback', msgHint: 'Good, bad or half-formed, it all helps.',
    fields: [{ id: 'area', label: 'What is it about', options: ['The website in general', 'Browsing and search', 'Explanations and code', 'Browser extensions', 'Desktop app', 'AI assistant'] }],
  },
  {
    id: 'other', title: 'Something else', text: 'Anything that does not fit the others.',
    icon: <><circle cx="12" cy="12" r="8.5" /><path d="M8.2 12v.1M12 12v.1M15.8 12v.1" /></>,
    subject: 'Hello', heading: 'How can we help?',
    msgLabel: 'Message', msgHint: 'Write as much or as little as you like.', fields: [],
  },
];

const QUICK = [
  { href: `${REPO}/issues`, title: 'GitHub issues', text: 'See known problems or open a new one.' },
  { href: to('submit/'), title: 'Submit a problem', text: 'Send one in, with or without a solution.' },
  { href: to('pricing/#faq'), title: 'FAQ', text: 'Quick answers about plans and the project.' },
];

const Icon = ({ children }: { children: React.ReactNode }) => <span className="ichip line" aria-hidden="true"><svg viewBox="0 0 24 24">{children}</svg></span>;
const EMPTY_FORM = { name: '', email: '', msg: '' };

// Pick a reason first; the subject and fields then follow that choice.
export default function Contact() {
  const [reason, setReason] = useState<Reason | null>(null);
  const [v, setV] = useState(EMPTY_FORM);
  const [subject, setSubject] = useState<string | null>(null); // null until the visitor edits the suggested one
  const [extra, setExtra] = useState<Record<string, string>>({}); // keyed "reason.field"
  const [errors, setErrors] = useState<Record<string, string>>({});
  const [state, setState] = useState<'edit' | 'sending' | 'failed' | 'sent' | 'preview'>('edit');
  const form = useRef<HTMLFormElement>(null);
  const doneTitle = useRef<HTMLHeadingElement>(null);
  const finished = state === 'sent' || state === 'preview';

  useEffect(() => { if (finished) { window.scrollTo(0, 0); doneTitle.current?.focus({ preventScroll: true }); } }, [finished]);
  useEffect(() => { if (Object.keys(errors).length) form.current?.querySelector<HTMLElement>('[aria-invalid="true"]')?.focus(); }, [errors]);

  const get = (r: Reason, f: Field) => extra[`${r.id}.${f.id}`] ?? f.options?.[0] ?? '';
  const suggested = (r: Reason) => {
    const about = (extra[`${r.id}.problem`] ?? extra[`${r.id}.what`] ?? extra[`${r.id}.org`] ?? '').trim();
    const base = r.id === 'request' ? `${get(r, r.fields[0])} request` : r.subject;
    return about ? `${base}: ${about}` : base;
  };
  const pick = (r: Reason) => { setReason(r); setSubject(null); setErrors({}); setState('edit'); };

  const submit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!reason || state === 'sending') return;
    const errs: Record<string, string> = {};
    for (const f of reason.fields) {
      const x = get(reason, f).trim();
      if (f.required && !x) errs[f.id] = f.required;
      if (f.url && x && !/^https?:\/\/\S+\.\S+$/.test(x)) errs[f.id] = 'Use a full link starting with https://, or leave it empty.';
    }
    if (!v.name.trim()) errs.name = 'Add your name.';
    if (!/^\S+@\S+\.\S+$/.test(v.email.trim())) errs.email = 'Add a valid email so we can reply.';
    if (!v.msg.trim()) errs.msg = 'Write a short message.';
    setErrors(errs);
    if (Object.keys(errs).length) return;
    setState('sending');
    try {
      const { sent } = await sendContact({
        reason: reason.id, subject: (subject ?? '').trim() || suggested(reason), name: v.name.trim(), email: v.email.trim(), message: v.msg.trim(),
        details: Object.fromEntries(reason.fields.map(f => [f.id, get(reason, f).trim()])),
      });
      setState(sent ? 'sent' : 'preview');
    } catch { setState('failed'); }
  };
  const again = () => { setReason(null); setSubject(null); setExtra({}); setErrors({}); setV({ ...v, msg: '' }); setState('edit'); };

  // Shared wiring for each field: label, error text and the aria attributes that tie them together.
  const field = (id: string, label: string, optional: boolean, control: (a: { id: string; 'aria-invalid': boolean; 'aria-describedby'?: string }) => JSX.Element) => (
    <div className="cfield" key={id}>
      <label htmlFor={`c-${id}`}>{label}{optional && <span className="opt-l"> (optional)</span>}</label>
      {control({ id: `c-${id}`, 'aria-invalid': !!errors[id], 'aria-describedby': errors[id] ? `c-${id}-e` : undefined })}
      {errors[id] && <p className="ferr" id={`c-${id}-e`}>{errors[id]}</p>}
    </div>
  );

  if (finished && reason) return (
    <main>
      <section className="band"><div className="wrap">
        <div className="sent">
          <span className="sent-mark" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="m5.5 12.5 4.2 4.2 8.8-9.2" /></svg></span>
          <h1 ref={doneTitle} tabIndex={-1}>Thanks, {v.name.trim()}.</h1>
          {state === 'sent'
            ? <p className="lead">Your message is on its way. We usually reply within a few days, to {v.email.trim()}.</p>
            : <p className="lead">Your message is complete and ready to go.</p>}
          <dl className="recap">
            <div><dt>About</dt><dd>{reason.title}</dd></div>
            <div><dt>Subject</dt><dd>{(subject ?? '').trim() || suggested(reason)}</dd></div>
          </dl>
          {state === 'preview' && <p className="notice">This is a preview: the contact form is not connected yet, so nothing was sent. For now, <a href={`${REPO}/issues`}>open an issue on GitHub</a>.</p>}
          <div className="cta-row"><a className="btn primary" href={to('#solutions')}>Browse solutions</a><button type="button" className="btn ghost" onClick={again}>Write another message</button></div>
        </div>
      </div></section>
    </main>
  );

  return (
    <main>
      <section className="page-head band"><div className="wrap">
        <h1>Hi there. What can we help with?</h1>
        <p className="lead">Pick what fits best and we'll ask only for what we need. We usually reply within a few days.</p>
      </div></section>
      <section className="band"><div className="wrap">
        <fieldset className="reasons">
          <legend>Why are you writing?</legend>
          {REASONS.map(r => (
            <label key={r.id} className="reason">
              <input type="radio" name="reason" className="sr" checked={reason?.id === r.id} onChange={() => pick(r)} />
              <Icon>{r.icon}</Icon><span><b>{r.title}</b><small>{r.text}</small></span>
            </label>
          ))}
        </fieldset>

        <div className="contact-grid">
          {reason ? (
            <form className="panel form cform" key={reason.id} ref={form} onSubmit={submit} noValidate>
              <h2>{reason.heading}</h2>
              {reason.tip && <p className="hint">{reason.tip}</p>}
              {reason.fields.length > 0 && <div className="two">
                {reason.fields.map(f => {
                  const set = (e: React.ChangeEvent<HTMLInputElement | HTMLSelectElement>) => setExtra({ ...extra, [`${reason.id}.${f.id}`]: e.target.value });
                  return field(f.id, f.label, !f.required && !f.options, a => f.options
                    ? <select {...a} value={get(reason, f)} onChange={set}>{f.options.map(o => <option key={o}>{o}</option>)}</select>
                    : <input {...a} type={f.url ? 'url' : 'text'} value={get(reason, f)} placeholder={f.placeholder} onChange={set} />);
                })}
              </div>}
              {field('subject', 'Subject', false, a => <input {...a} value={subject ?? suggested(reason)} onChange={e => setSubject(e.target.value)} />)}
              {field('msg', reason.msgLabel, false, a => <textarea {...a} rows={5} value={v.msg} placeholder={reason.msgHint} onChange={e => setV({ ...v, msg: e.target.value })} />)}
              <div className="two">
                {field('name', 'Your name', false, a => <input {...a} autoComplete="name" value={v.name} onChange={e => setV({ ...v, name: e.target.value })} />)}
                {field('email', 'Email', false, a => <input {...a} type="email" autoComplete="email" value={v.email} onChange={e => setV({ ...v, email: e.target.value })} />)}
              </div>
              <button type="submit" className="btn primary" disabled={state === 'sending'}>{state === 'sending' ? 'Sending…' : 'Send message'}</button>
              <p className="formnote" role="status">{state === 'failed' ? 'That did not go through. Your message is still here, so please try again.' : ''}</p>
            </form>
          ) : (
            <div className="pick-first"><p>Choose a reason above and the form will appear here.</p></div>
          )}
          <aside className="contact-side" aria-label="Other ways to get help">
            <h2>Quick links</h2>
            <ul className="quick">
              {QUICK.map(q => <li key={q.title}><a href={q.href}><span><b>{q.title}</b><small>{q.text}</small></span><svg viewBox="0 0 20 20" aria-hidden="true"><path d="M4 10h12M11 5l5 5-5 5" /></svg></a></li>)}
            </ul>
            <h2>Contact details</h2>
            <dl className="links">
              {CONTACT.map(c => <div key={c.label}><dt>{c.label}</dt><dd>{c.href ? <a href={c.href}>{c.value}</a> : <span className="blank">{c.value}</span>}</dd></div>)}
            </dl>
            <p className="fine">Details marked “To be added” will be filled in before launch.</p>
          </aside>
        </div>
      </div></section>
    </main>
  );
}
