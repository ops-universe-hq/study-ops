const WHOLE = ['https://leetcode.com/*', 'https://www.hackerrank.com/*', 'https://www.codechef.com/*'];
const SITES = [...WHOLE, 'https://www.geeksforgeeks.org/*'];
// Most of geeksforgeeks.org is articles, so the script only runs where problems are.
const PAGES = [...WHOLE, 'https://www.geeksforgeeks.org/problems/*', 'https://www.geeksforgeeks.org/explore*'];

/** The manifest for one browser. Everything outside the two browser blocks is shared. */
export function manifest(browser, { version, clientId }) {
  const shared = {
    manifest_version: 3,
    name: 'study-ops sync',
    version,
    description: 'Saves your accepted LeetCode, HackerRank, GeeksforGeeks and CodeChef solutions, with an optional copy in your GitHub repository.',
    icons: { 16: 'icons/16.png', 32: 'icons/32.png', 48: 'icons/48.png', 128: 'icons/128.png' },
    action: { default_popup: 'popup.html', default_icon: { 16: 'icons/16.png', 32: 'icons/32.png' } },
    options_ui: { page: 'options.html', open_in_tab: true },
    // Solutions may live only here, so they shouldn't run into the 10 MB limit.
    permissions: ['storage', 'unlimitedStorage'],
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
        // The solution code and the GitHub token are sent to GitHub, and nowhere else.
        data_collection_permissions: { required: ['authenticationInfo', 'websiteContent'] },
      },
    },
  };
}
