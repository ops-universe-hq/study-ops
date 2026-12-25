//! Installs a newer version of the app from inside it. The updater plugin only accepts a download
//! signed with the private half of `plugins.updater.pubkey` in `tauri.conf.json`, for that exact version.

use tauri::{ipc::Channel, AppHandle};
use tauri_plugin_updater::{Error, UpdaterExt};

use crate::library;

fn explain(error: Error) -> String {
    match error {
        Error::Reqwest(_) | Error::Network(_) => "The update could not be downloaded. Check your connection and try again.".into(),
        Error::Minisign(_) | Error::Base64(_) | Error::SignatureUtf8(_) | Error::MissingSignedVersion | Error::SignedVersionMismatch { .. } => {
            "The update was not installed, because it is not signed by study-ops.".into()
        }
        error => format!("The update could not be installed: {error}"),
    }
}

/// Downloads, checks and installs the newest version, then restarts the app. Sends how much is downloaded, in percent.
#[tauri::command]
pub async fn install_update(app: AppHandle, on_progress: Channel<u64>) -> Result<(), String> {
    let mut updater = app.updater_builder();
    if let Some(site) = library::local_site() {
        let latest = format!("{site}/latest.json").parse().map_err(|_| "STUDY_OPS_LIBRARY is not an address.")?;
        updater = updater.endpoints(vec![latest]).map_err(explain)?;
    }
    let Some(update) = updater.build().map_err(explain)?.check().await.map_err(explain)? else {
        return Err("The update is not ready to install yet. Try again later.".into());
    };
    let (mut done, mut shown) = (0, None);
    let progress = |part: usize, total: Option<u64>| {
        done += part as u64;
        let percent = total.filter(|total| *total > 0).map(|total| (done * 100 / total).min(100));
        if percent.is_some() && percent != shown {
            shown = percent;
            let _ = on_progress.send(percent.unwrap_or_default());
        }
    };
    // On Windows the installer closes the app and opens the new one, so nothing after this runs.
    update.download_and_install(progress, || {}).await.map_err(explain)?;
    app.restart()
}
