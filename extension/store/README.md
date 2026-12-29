# Publishing to the stores

Order: Chrome Web Store, Firefox Add-ons, then [Safari](safari.md). The text and answers for every form are in [listing.md](listing.md).

## Make the packages

```bash
npm run package
```

It builds from the last commit into `dist/packages`:

| Store | File |
| --- | --- |
| Chrome | `study-ops-sync-chrome.zip` |
| Firefox | `study-ops-sync-firefox.zip`, plus `study-ops-sync-firefox-source.zip` for its reviewers |

Each new upload needs a higher `version` in `package.json`.

## Before the first upload

- [ ] **Privacy policy online.** Merge [PRIVACY.md](../PRIVACY.md), which takes effect on 1 January 2027. The link in the listing works only once it is on `main`. The website's own policy, still a draft on `website/payments`, says the extensions aren't released and will be explained there. Before that page goes live, it should link to this one.
- [ ] **A full real run.** Sign in with the real GitHub App and check one real commit for each site.
- [ ] **Publisher.** Decide whether the listing belongs to a person or the organisation. Use an email address that can be public.
- [ ] **Trader or not.** Chrome asks every publisher. Selling Pro or Teams points towards trader, and a trader's legal name, address and phone number are shown publicly. This is the publisher's legal decision.

## Each store

**Chrome.** Needs a Google account with 2-Step Verification and a one-time registration fee (US$5 when last checked). Upload the ZIP, then fill in Store listing, Privacy and Distribution. Site access can lengthen the review.

**Firefox.** Free, with a Mozilla account.
- [ ] Try all four sites in Firefox 140 or later first. So far the add-on has only been checked with Mozilla's lint.
- The manifest marks both kinds of data as optional, so Firefox asks when someone connects GitHub, not at install. Turning them off in the add-on's settings signs them out of GitHub.
- The add-on ID, `study-ops-sync@ops-universe-hq`, is permanent after the first upload.
- Say yes when asked whether the code is bundled, and attach the source ZIP.

## Where the rules come from

Checked on 26 December 2026: [Chrome images](https://developer.chrome.com/docs/webstore/images), [Chrome privacy fields](https://developer.chrome.com/docs/webstore/cws-dashboard-privacy), [Chrome registration](https://developer.chrome.com/docs/webstore/register), [Chrome traders](https://developer.chrome.com/docs/webstore/program-policies/trader-disclosure), [Firefox source code](https://extensionworkshop.com/documentation/publish/source-code-submission/), [Firefox data consent](https://extensionworkshop.com/documentation/develop/firefox-builtin-data-consent/).
