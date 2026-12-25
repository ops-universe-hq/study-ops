import { BASE, LIVE } from '@site/lib/url';

// Stands in for the website's lib/navigate.ts; see vite.config.ts. Its pages do not exist in the app, so a link
// made with to() opens on the website. The Rust side sends any outside address to the default browser.
export const go = (href: string) => location.assign(LIVE + href.slice(BASE.length));
