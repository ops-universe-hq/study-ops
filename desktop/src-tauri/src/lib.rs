//! The app core, shared by macOS (Apple silicon and Intel) and Windows.

mod assistant;
mod keys;
mod library;
pub mod licence;
mod navigation;
mod saved;
mod update;

use serde::Serialize;
use tauri::WebviewWindowBuilder;

/// Mirrored by `AppInfo` in `desktop/src/native.ts`.
#[derive(Serialize)]
struct AppInfo {
    version: String,
    os: &'static str,
    arch: &'static str,
}

/// Keychain calls can wait on a system prompt, so they never run on the window's thread.
async fn blocking<T: Send + 'static>(work: impl FnOnce() -> Result<T, String> + Send + 'static) -> Result<T, String> {
    tauri::async_runtime::spawn_blocking(work).await.map_err(|error| error.to_string())?
}

#[tauri::command]
fn app_info(app: tauri::AppHandle) -> AppInfo {
    AppInfo {
        version: app.package_info().version.to_string(),
        os: std::env::consts::OS,
        arch: std::env::consts::ARCH,
    }
}

pub fn run() {
    tauri::Builder::default()
        .plugin(tauri_plugin_updater::Builder::new().build())
        .invoke_handler(tauri::generate_handler![
            app_info,
            library::downloaded_library,
            library::refresh_library,
            update::install_update,
            saved::saved_problems,
            saved::set_saved,
            licence::licence,
            licence::add_licence,
            licence::remove_licence,
            assistant::providers,
            assistant::models,
            assistant::connect,
            assistant::disconnect,
            assistant::ask,
            assistant::stop,
            assistant::open_in_claude,
        ])
        .manage(saved::Lock::default())
        .manage(assistant::Running::default())
        .setup(|app| {
            // Built here rather than from config alone so the navigation guard is attached.
            let config = app.config();
            let dev_url = if tauri::is_dev() { config.build.dev_url.clone() } else { None };
            for window in &config.app.windows {
                let dev_url = dev_url.clone();
                WebviewWindowBuilder::from_config(app.handle(), window)?
                    .on_navigation(move |url| navigation::allow(url, dev_url.as_ref()))
                    .build()?;
            }
            Ok(())
        })
        .run(tauri::generate_context!())
        .expect("study-ops could not start");
}
