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

Set up once, from `src-tauri/`. Back the private key file up: if it is lost, no new licences can be made for released apps, and if it leaks, anyone can make them.

```sh
cargo run --example licence -- new-keys ~/study-ops-licence.key   # prints the PUBLIC_KEY line for licence.rs
```

Then, for each customer (keep your own record of which number is whose):

```sh
cargo run --example licence -- issue ~/study-ops-licence.key 1001 2027-12-31
```

- Release builds stop with an error until `PUBLIC_KEY` is set.
- Debug builds also accept test keys: `cargo run --example licence -- test 2027-12-31`.
- A renewal is a new key with a later date. A key works through its last day.
- With no server, a key cannot be cancelled early or limited to one computer, and turning the computer's clock back extends it. The code is open source too, so someone can build a copy without the check.

## Releases

1. Set the version in `package.json`, and make sure `PUBLIC_KEY` is set (see above). Merge to `main`.
2. Tag that commit and push the tag:

   ```sh
   git tag desktop-v0.1.0 && git push origin desktop-v0.1.0
   ```

3. GitHub Actions builds the macOS Apple silicon, macOS Intel and Windows installers, and attaches them to a **draft** release with the text in `RELEASE_NOTES.md`.
4. Try the installers, then publish the draft. The Downloads page updates itself to link to it.

To build without releasing, run the "Desktop app release" workflow by hand. The builds are not signed yet; see [PLAN.md](PLAN.md#signing).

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
