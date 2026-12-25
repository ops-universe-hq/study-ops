# study-ops desktop

The study-ops desktop app for macOS and Windows: Rust and Tauri 2, sharing its interface with `website/`. See [PLAN.md](PLAN.md) for scope, builds and signing.

## Run it

You need Node 24 or later, Rust, and the [Tauri prerequisites](https://v2.tauri.app/start/prerequisites/) for your system.

```bash
cd desktop
npm install
npm run app        # opens the app window with live reload
```

`website/` does not need its own install: shared code uses the packages installed here.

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
