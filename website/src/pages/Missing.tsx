import { to } from '../lib/url';

export default function Missing() {
  return (
    <main className="page-head band"><div className="wrap">
      <h1>Page not found</h1>
      <p className="lead">Nothing lives at this address. The problem may have been renamed, so try searching for its title.</p>
      <div className="cta-row"><a className="btn primary" href={to('#solutions')}>Browse solutions</a><a className="btn ghost" href={to('submit/')}>Submit a problem</a></div>
    </div></main>
  );
}
