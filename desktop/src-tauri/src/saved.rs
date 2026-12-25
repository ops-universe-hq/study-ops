//! Saved problems: a small JSON file in the app's data folder on this computer.

use std::{
    fs, io,
    path::{Path, PathBuf},
    sync::Mutex,
};

use serde::{Deserialize, Serialize};
use tauri::{AppHandle, Manager, State};

#[derive(Default, Serialize, Deserialize)]
struct File {
    /// Problem ids, oldest first. Ids the library no longer has are kept, in case they return.
    problems: Vec<String>,
}

/// Held for each read and write, so two changes can never overwrite each other.
#[derive(Default)]
pub struct Lock(Mutex<()>);

fn load(path: &Path) -> Result<File, String> {
    let text = match fs::read_to_string(path) {
        Ok(text) => text,
        Err(error) if error.kind() == io::ErrorKind::NotFound => return Ok(File::default()),
        Err(error) => return Err(format!("Saved problems could not be read: {error}")),
    };
    serde_json::from_str(&text).or_else(|_| {
        // Set the damaged file aside instead of writing over it.
        let aside = path.with_extension("damaged.json");
        fs::rename(path, &aside).map_err(|error| format!("Saved problems could not be read: {error}"))?;
        Err(format!("The saved problems file was damaged. It was kept as {}, and a new one was started.", aside.display()))
    })
}

fn store(path: &Path, file: &File) -> io::Result<()> {
    write(path, &serde_json::to_vec_pretty(file)?)
}

pub fn write(path: &Path, contents: &[u8]) -> io::Result<()> {
    if let Some(folder) = path.parent() {
        fs::create_dir_all(folder)?;
    }
    // Write next to the real file, then swap, so a crash cannot leave half a file.
    let draft = path.with_extension("tmp");
    fs::write(&draft, contents)?;
    fs::rename(draft, path)
}

fn set(path: &Path, id: String, saved: bool) -> Result<(), String> {
    let mut file = load(path)?;
    let had = file.problems.contains(&id);
    if had == saved {
        return Ok(());
    }
    if saved {
        file.problems.push(id);
    } else {
        file.problems.retain(|other| *other != id);
    }
    store(path, &file).map_err(|error| format!("Your change to saved problems was not kept: {error}"))
}

fn path(app: &AppHandle) -> Result<PathBuf, String> {
    let folder = app.path().app_data_dir().map_err(|error| error.to_string())?;
    Ok(folder.join("saved.json"))
}

#[tauri::command]
pub fn saved_problems(app: AppHandle, lock: State<Lock>) -> Result<Vec<String>, String> {
    let _held = lock.0.lock().unwrap_or_else(|error| error.into_inner());
    Ok(load(&path(&app)?)?.problems)
}

#[tauri::command]
pub fn set_saved(app: AppHandle, lock: State<Lock>, id: String, saved: bool) -> Result<(), String> {
    let _held = lock.0.lock().unwrap_or_else(|error| error.into_inner());
    set(&path(&app)?, id, saved)
}

#[cfg(test)]
mod tests {
    use super::*;

    /// A path in a fresh folder that is removed when the test ends.
    struct Temp(PathBuf);
    impl Temp {
        fn new(name: &str) -> Self {
            let folder = std::env::temp_dir().join(format!("study-ops-{}-{name}", std::process::id()));
            let _ = fs::remove_dir_all(&folder);
            Temp(folder)
        }
        fn file(&self) -> PathBuf {
            self.0.join("saved.json")
        }
    }
    impl Drop for Temp {
        fn drop(&mut self) {
            let _ = fs::remove_dir_all(&self.0);
        }
    }

    #[test]
    fn starts_empty_and_makes_no_file() {
        let temp = Temp::new("empty");
        assert!(load(&temp.file()).unwrap().problems.is_empty());
        set(&temp.file(), "p-1".into(), false).unwrap();
        assert!(!temp.file().exists());
    }

    #[test]
    fn keeps_problems_in_the_order_saved_without_repeats() {
        let temp = Temp::new("order");
        for id in ["p-2", "p-1", "p-2"] {
            set(&temp.file(), id.into(), true).unwrap();
        }
        assert_eq!(load(&temp.file()).unwrap().problems, ["p-2", "p-1"]);
        set(&temp.file(), "p-2".into(), false).unwrap();
        assert_eq!(load(&temp.file()).unwrap().problems, ["p-1"]);
        assert!(!temp.file().with_extension("tmp").exists());
    }

    #[test]
    fn sets_a_damaged_file_aside_and_recovers() {
        let temp = Temp::new("damaged");
        fs::create_dir_all(&temp.0).unwrap();
        fs::write(temp.file(), "{ not json").unwrap();
        assert!(load(&temp.file()).is_err());
        assert_eq!(fs::read_to_string(temp.file().with_extension("damaged.json")).unwrap(), "{ not json");
        set(&temp.file(), "p-1".into(), true).unwrap();
        assert_eq!(load(&temp.file()).unwrap().problems, ["p-1"]);
    }
}
