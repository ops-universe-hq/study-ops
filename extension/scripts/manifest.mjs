const WHOLE = ['https://leetcode.com/*', 'https://www.hackerrank.com/*', 'https://www.codechef.com/*', 'https://codeforces.com/*', 'https://www.hackerearth.com/*'];
const SITES = [...WHOLE, 'https://www.geeksforgeeks.org/*'];
// Most of geeksforgeeks.org is articles, so the script only runs where problems are.
export const PAGES = [...WHOLE, 'https://www.geeksforgeeks.org/problems/*', 'https://www.geeksforgeeks.org/explore*'];

/** What goes to GitHub, and nowhere else, once someone connects it. Firefox asks about these then, not at install. */
export const SHARED_DATA = ['authenticationInfo', 'websiteContent'];

/** The manifest for one browser. Everything outside the two browser blocks is shared. */
export function manifest(browser, { version, clientId }) {
  const shared = {
    manifest_version: 3,
    name: 'study-ops sync',
    version,
    description: 'Saves your accepted solutions from LeetCode, GeeksforGeeks, Codeforces and other sites, with an optional copy in your GitHub.',
    icons: { 16: 'icons/16.png', 32: 'icons/32.png', 48: 'icons/48.png', 128: 'icons/128.png' },
    action: { default_popup: 'popup.html', default_icon: { 16: 'icons/16.png', 32: 'icons/32.png' } },
    options_ui: { page: 'options.html', open_in_tab: true },
    // Solutions may live only here, so they shouldn't run into the 10 MB limit.
    // Scripting puts the content script into tabs that were open before the extension was.
    // Alarms are for the daily import, which is off until someone turns it on.
    permissions: ['storage', 'unlimitedStorage', 'scripting', 'alarms'],
    host_permissions: [
      ...SITES,
      'https://api.github.com/*',
      // Only signing in through the GitHub App needs this one.
      ...(clientId ? ['https://github.com/login/*'] : []),
    ],
    content_scripts: [{ matches: PAGES, js: ['content.js'], run_at: 'document_start' }],
  };
  if (browser === 'chrome') {
    return { ...shared, minimum_chrome_version: '123', background: { service_worker: 'background.js' } };
  }
  return {
    ...shared,
    background: { scripts: ['background.js'] },
    browser_specific_settings: {
      gecko: {
        // Permanent once the add-on is published.
        id: 'study-ops-sync@ops-universe-hq',
        strict_min_version: '140.0',
        data_collection_permissions: { required: ['none'], optional: SHARED_DATA },
      },
    },
  };
}
