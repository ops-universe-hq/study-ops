// Details the Terms, Privacy Policy and Refund Policy need. While one is null, the dev server marks it on the page.
export const POLICY: { approved: boolean; date: string | null; owner: string | null; email: string | null; address: string | null; courts: string | null } = {
  approved: false, // the project owner has read and agreed to all three pages
  date: '1 January 2027', // when they take effect, such as '15 January 2027'
  owner: 'Ankit Parekh', // the legal name of the person or business that sells Pro and Teams
  email: 'ankit77parekh@gmail.com', // an address someone reads
  address: 'Mumbai, Thane 401107', // the postal address to show
  courts: 'Mumbai', // the city whose courts hear disputes, such as 'Mumbai'
};
export const REFUND_DAYS = 7; // Dodo Payments turns down requests made later than this

/** The published site shows none of the drafts, and nothing can be sold, until this is true. */
export const POLICIES_READY = Object.values(POLICY).every(Boolean);
export const SHOW_POLICIES = POLICIES_READY || import.meta.env.DEV;
