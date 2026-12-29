# study-ops desktop

The study-ops desktop app for macOS and Windows: Rust and Tauri 2, sharing its interface with `website/`. See [PLAN.md](PLAN.md) for scope, builds and signing, and [DESIGN.md](DESIGN.md) for how it should look and behave.

## Run it

You need Node 24 or later, Rust, and the [Tauri prerequisites](https://v2.tauri.app/start/prerequisites/) for your system.

```bash
cd desktop
npm install
npm run app        # opens the app window with live reload
```

`website/` does not need its own install: shared code uses the packages installed here.

Test interface changes in the app window, not only a browser: macOS uses WebKit and Windows uses WebView2, and they lay some things out differently.

## Saved problems

Saved problems stay on the computer, in `saved.json` in the app's data folder:

- **macOS:** `~/Library/Application Support/io.github.ops-universe-hq.study-ops/`
- **Windows:** `%APPDATA%\io.github.ops-universe-hq.study-ops\`

If the file cannot be read as JSON, the app keeps it as `saved.damaged.json`, says so, and starts a new one.

## New solutions

The whole library is inside the app and works offline. **Check for new solutions and updates**, in the sidebar and the command palette, looks for a newer copy on the website. The app never checks by itself.

- Every website deploy publishes `library/version.json` and `library/library.json`, made by `scripts/library.mjs`. The first is tiny, so a check with nothing new costs almost nothing.
- `version.json` also names the newest desktop release. If it is newer than the app, the app says so and offers to install it; see [App updates](#app-updates).
- Rust downloads the library, checks that the app can show all of it, and keeps it as `library.json` next to `saved.json`. A bad download never replaces a good copy.
- An app update that brings newer solutions removes the downloaded copy.
- If the file's shape changes so that older apps could not read it, raise `FORMAT` in both `scripts/library.mjs` and `src-tauri/src/library.rs`. Older apps then ask for an app update.

To try it before publishing, run `npm run data && node scripts/library.mjs <folder>`, serve that folder, and start a development build with `STUDY_OPS_LIBRARY=http://127.0.0.1:<port>`. It only offers a copy whose `made` is later than the app's own.

## App updates

**Update and restart** downloads the new version, checks its signature, installs it and opens it. The app never does this without being asked.

- Updates are signed with a private key that you keep. Its public half is `plugins.updater.pubkey` in `src-tauri/tauri.conf.json`. The app refuses anything not signed with that key, for exactly the version announced.
- Back the private key file up. If it is lost, installed apps can never update themselves again, and people would have to download the next version by hand. If it leaks, someone who also controls the website or a release could send people a harmful update.
- `scripts/sign-updates.mjs` signs a release's files and writes `latest.json`, which the website publishes next to `library/version.json`.
- This signature is separate from Apple's and Microsoft's. It does not stop their warnings the first time someone opens the app.

To try it without publishing, build a newer version, sign it with `TAURI_SIGNING_PRIVATE_KEY_PATH=<key file> node scripts/sign-updates.mjs <folder> http://127.0.0.1:<port>`, and serve that folder as described above.

## Assistant

The assistant explains and shows solutions. It has no tools and never submits. It can use:

| Kind | Which | How |
| --- | --- | --- |
| Installed tools | Claude Code, Codex (also the copy inside the ChatGPT app), Antigravity CLI, Grok Build CLI | Runs the program with the user's own sign-in, which the app never reads |
| Local models | Ollama, LM Studio, or any server that follows OpenAI's API | Talks to the server on this computer |
| API keys | Anthropic, OpenAI, Google Gemini, xAI, Mistral, DeepSeek, OpenRouter | Calls the provider from Rust |

The Claude desktop app cannot answer inside another app, so study-ops can only open it with the question filled in.

Keys are kept in macOS Keychain or Windows Credential Manager. The page can save or remove a key but never read one. Conversations are kept in memory only.

The code is in `src-tauri/src/assistant/`. To add a provider that follows OpenAI's API, add a row to `providers.rs`. Debug builds send every API-key provider to `STUDY_OPS_TEST_API` when it is set, for testing against a local stand-in; release builds ignore it.

## Licence keys

The assistant is a paid add-on, unlocked by a licence key. A key holds only a number and an end date, signed with a private key that you keep. The app checks the signature with the public key in `src-tauri/src/licence.rs`, so it needs no account, server or connection. The licence is kept in the system's password store and checked in Rust for every question.

This is already set up, and `PUBLIC_KEY` is in place. Back the private key file up: if it is lost, no new licences can be made for released apps, and if it leaks, anyone can make them.

For each customer, from `src-tauri/` (keep your own record of which number is whose):

```sh
cargo run --example licence -- issue ~/study-ops-keys/licence-signing.key 1001 2027-12-31
```

- `new-keys <file>` makes a new pair. Never swap `PUBLIC_KEY` after a release: every licence already sold would stop working.
- A copy of the project without a `PUBLIC_KEY` cannot make release builds.
- Debug builds also accept test keys: `cargo run --example licence -- test 2027-12-31`.
- A renewal is a new key with a later date. A key works through its last day.
- With no server, a key cannot be cancelled early or limited to one computer, and turning the computer's clock back extends it. The code is open source too, so someone can build a copy without the check.

## Releases

1. Set the version in `package.json`, add its section to [CHANGELOG.md](CHANGELOG.md), and make sure `PUBLIC_KEY` is set (see above). Merge to `main`. The first time only, add the contents of the update signing key file as the repository secret `DESKTOP_UPDATE_KEY`.
2. Tag that commit and push the tag:

   ```sh
   git tag desktop-v0.1.0 && git push origin desktop-v0.1.0
   ```

3. GitHub Actions builds the macOS Apple silicon, macOS Intel and Windows installers, signs the updates, and attaches everything to a **draft** release with that section and [INSTALL.md](INSTALL.md) as its notes. `scripts/release-notes.mjs`, at the top of the repository, puts them together in one format for the app and the browser extension.
4. Try the installers, then publish the draft. The Downloads page updates itself to link to it, and installed apps offer it as an update.

On every push that changes `desktop/`, `website/` or the workflow itself, the "Desktop app" workflow builds all three versions and tests the Windows and Intel ones. The Apple silicon version is only built, because GitHub has no such Mac free for this repository. To try a build, open its run on GitHub and download the installer under **Artifacts** (kept for two weeks, and you need to be signed in). The builds are not signed yet; see [PLAN.md](PLAN.md#signing).

## Check and build

```bash
npm run typecheck
npm test                      # Rust tests
npm run build:mac-arm         # Apple silicon .dmg
npm run build:mac-intel       # Intel .dmg
npm run build:mac-universal   # one .dmg for both
npm run build:windows         # NSIS and MSI, run on Windows
```

Add a missing Rust target with `rustup target add <target>`. Installers land in `src-tauri/target/<target>/release/bundle/`.
