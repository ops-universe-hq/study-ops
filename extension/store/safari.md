# What Safari needs

Safari comes last, once Chrome and Firefox are solid. Nothing here has been tried yet: this Mac has no Xcode, and there is no Safari build.

## To publish

- **Apple Developer Program membership**, a yearly fee (US$99 at the time of writing).
- **A Mac app around the extension.** Safari extensions are sold and updated through the App Store as part of an app. There are two ways to get one:
  - **Xcode's converter** makes an Xcode project from the built folder. Apple also calls it the packager, so check the name in your Xcode version. This is the way to test on a Mac:

    ```bash
    xcrun safari-web-extension-converter dist/chrome --project-location ../study-ops-safari --macos-only
    ```
  - **App Store Connect** can turn an uploaded ZIP into the app, without Xcode. See [Apple's overview](https://developer.apple.com/safari/extensions/).
- **App Store listing:** a bundle ID such as `io.github.ops-universe-hq.study-ops-sync` (permanent), a 1024×1024 icon, Mac screenshots, App Privacy answers and the same privacy policy link. App Review also checks the app itself, which has to explain how to turn the extension on.

## To check in Safari first

| What | Why |
| --- | --- |
| Noticing submissions | The content script watches the page's own requests through `PerformanceObserver`. If Safari doesn't show it those requests, nothing is saved. Test this first |
| Site access | Safari asks people to allow each site, and may allow it for one day only. The "Allow access" message in Settings has to work there |
| Signing in | `github.com/login` doesn't allow requests from other sites, so sign-in works only if Safari applies the extension's site access to it |
| Reloading itself | Settings reloads the extension when its permissions are out of date. Safari may not reopen the page |
| Saved solutions | Check that they survive an app update, that nothing is lost at the storage limit, and that **Download my solutions** works |
| Appearance | The pages use the CSS `light-dark()` function, which needs Safari 17.5 or later |
| Background worker | Safari stops it often. A sync that is cut off should finish next time |

## Changes to expect in the code

- A `safari` target in `scripts/build.mjs` and `scripts/manifest.mjs`, with its own minimum version and without `minimum_chrome_version`.
- A Mac app folder, if we use the Xcode project instead of the ZIP upload.
- iPhone and iPad are left out at first: people rarely submit solutions there, and the pages would need testing on small screens.
