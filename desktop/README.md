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
