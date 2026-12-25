//! Keys live in the system's own store: Keychain on macOS, Credential Manager on Windows.

use std::sync::{Arc, OnceLock};

use keyring_core::{CredentialStore, Entry, Error};

const SERVICE: &str = "io.github.ops-universe-hq.study-ops";

fn store() -> Result<&'static Arc<CredentialStore>, String> {
    static STORE: OnceLock<Result<Arc<CredentialStore>, String>> = OnceLock::new();
    let open = || -> Result<Arc<CredentialStore>, Error> {
        #[cfg(target_os = "macos")]
        return Ok(apple_native_keyring_store::keychain::Store::new()?);
        #[cfg(windows)]
        return Ok(windows_native_keyring_store::Store::new()?);
    };
    STORE.get_or_init(|| open().map_err(explain)).as_ref().map_err(Clone::clone)
}

fn explain(error: Error) -> String {
    format!("The system's password store could not be used: {error}")
}

fn entry(provider: &str) -> Result<Entry, String> {
    Entry::new_in_store(store()?, SERVICE, provider).map_err(explain)
}

pub fn read(provider: &str) -> Result<Option<String>, String> {
    match entry(provider)?.get_password() {
        Ok(secret) => Ok(Some(secret)),
        Err(Error::NoEntry) => Ok(None),
        Err(error) => Err(explain(error)),
    }
}

pub fn write(provider: &str, secret: &str) -> Result<(), String> {
    entry(provider)?.set_password(secret).map_err(explain)
}

pub fn remove(provider: &str) -> Result<(), String> {
    match entry(provider)?.delete_credential() {
        Ok(()) | Err(Error::NoEntry) => Ok(()),
        Err(error) => Err(explain(error)),
    }
}
