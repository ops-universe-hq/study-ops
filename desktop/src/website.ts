import { useEffect } from 'react';

const SITE = 'https://ops-universe-hq.github.io/study-ops/';
const WEBSITE_ONLY = ['submit', 'contact', 'pricing', 'downloads', 'faq'];

// Shared components link to pages that only exist on the website. Open those in the browser and
// keep the library open here. The Rust side sends any outside address to the default browser.
export function useWebsiteLinks() {
  useEffect(() => {
    const on = () => {
      const page = location.hash.slice(1);
      if (!WEBSITE_ONLY.includes(page)) return;
      history.replaceState(null, '', location.pathname);
      location.assign(`${SITE}#${page}`);
    };
    addEventListener('hashchange', on);
    return () => removeEventListener('hashchange', on);
  }, []);
}
