//! The app core, shared by macOS (Apple silicon and Intel) and Windows.

mod assistant;
mod navigation;
mod saved;

use serde::Serialize;
use tauri::WebviewWindowBuilder;

/// Mirrored by `AppInfo` in `desktop/src/native.ts`.
#[derive(Serialize)]
struct AppInfo {
    version: String,
    os: &'static str,
    arch: &'static str,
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
        .invoke_handler(tauri::generate_handler![
            app_info,
            saved::saved_problems,
            saved::set_saved,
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
