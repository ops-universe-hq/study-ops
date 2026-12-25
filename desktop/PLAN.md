# Desktop app plan

One app for macOS (Apple silicon and Intel) and Windows, built in Rust with Tauri 2.

## Framework

| Option | For | Against |
| --- | --- | --- |
| **Tauri 2 (chosen)** | Rust core, reuses the React website, uses the system webview so installers stay small, permissions are opt-in | Two webviews to test: WKWebView on macOS, WebView2 on Windows |
| Electron | Same Chromium everywhere, largest ecosystem | Ships a whole browser with every install. Ruled out |
| Flutter, or SwiftUI plus WinUI | Closer to native | Shares nothing with the website; native means two apps |

We use the stable 2.x line. Tauri 3 is still in alpha.

## What the app does

| Stage | Scope |
| --- | --- |
| **1. Library (built)** | Browse, search, filter, save and read solutions offline. Light, dark and system theme. Outside links open in the default browser |
| 2. Full library | Load the write-ups the importer produces, and refresh them without an app update |
| 3. AI assistant (paid) | Bring your own key and pick a model. The key lives in macOS Keychain or Windows Credential Manager, and calls to the provider go through Rust so the key never reaches the page. It can also use AI tools already on the computer and local models. It shows solutions and **never submits** |
| 4. Updates | Signed in-app updates |

GitHub sync stays in the browser extensions, because that is where submissions happen.

## One shared code layer

```
website/src/          data, search, filters, theme, components, styles.css
      ^ imported as @site
desktop/src/          the three panes, command palette, shortcuts, website links
desktop/src-tauri/    Rust core, the same source for all three targets
  tauri.conf.json           shared settings
  tauri.macos.conf.json     macOS packaging only
  tauri.windows.conf.json   Windows packaging only
```

- **Design:** the app imports the website's `styles.css` and components, so a colour or card change reaches both. `desktop/src/desktop.css` holds only the app's own layout.
- **Rust:** no per-OS modules today. The one platform attribute is in `main.rs`, which stops Windows opening a console window. If OS-specific Rust is ever needed it goes in a single `platform` module, never inline.
- **Boundary:** the desktop app never edits `website/`. If the website moves a file the app imports, `npm run typecheck` here fails. When both settle, the shared parts can move to their own package.

## Builds

| Download | Rust target | Installer | Built on |
| --- | --- | --- | --- |
| macOS, Apple silicon | `aarch64-apple-darwin` | `.dmg` | macOS |
| macOS, Intel | `x86_64-apple-darwin` | `.dmg` | macOS |
| Windows 10 and 11, 64-bit | `x86_64-pc-windows-msvc` | NSIS `.exe`, plus `.msi` | Windows |

- **Separate macOS builds** are the default: they match the two cards on the Downloads page and are smaller. `npm run build:mac-universal` makes one binary for both, a good fallback because Safari does not tell the page which chip a Mac has.
- **NSIS is the main Windows download**: it installs per user, without administrator rights. The MSI is for managed computers.
- **Next:** a GitHub Actions workflow with one job per row, attaching installers to a draft release. MSI files can only be built on Windows.

## Signing

Local builds are not signed for distribution. Before the Downloads page links to anything:

- **macOS:** an Apple Developer Program membership, a Developer ID Application certificate, and notarization. Without them Gatekeeper blocks the download.
- **Windows:** a code-signing certificate or Microsoft's cloud signing service. Without one SmartScreen warns people. A new certificate can still trigger warnings until it builds reputation.
- **Updates:** a separate Tauri updater key. Losing it means installed apps can no longer update, so back it up.

All of these belong in GitHub Actions secrets, never in the repository.

## Decisions for the project owner

1. Who holds the Apple and Windows signing accounts: a person or an organization?
2. ~~How is a paid AI plan checked in the app?~~ With a licence key, no account; see [README.md](README.md#licence-keys).
3. ~~Which AI providers come first?~~ All the major ones; see the assistant section of [README.md](README.md).
4. Before release: do the terms of each installed tool (Claude Code, Codex, Antigravity, Grok Build) allow a paid app to run it for the user?
