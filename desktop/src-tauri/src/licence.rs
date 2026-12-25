//! The licence key that unlocks the assistant. A key is a licence number and an end date, signed
//! by study-ops, so the app can check it without an account, a server or a connection.

use base64::{prelude::BASE64_URL_SAFE_NO_PAD as BASE64, Engine};
use ed25519_dalek::{Signature, Signer, SigningKey, VerifyingKey};
use serde::Serialize;
use time::{Date, Duration, Month, OffsetDateTime};

use crate::{blocking, keys};

/// Made with `cargo run --example licence -- new-keys <file>`. Its private half signs licences and
/// must never be in this repository.
const PUBLIC_KEY: Option<&str> = Some("HyHX1FiACX5l_qQXjVS0WgkHpZo8NzCjJxeUpVBgIeQ");

#[cfg(not(debug_assertions))]
const _: () = assert!(PUBLIC_KEY.is_some(), "Set PUBLIC_KEY in src/licence.rs first, or nobody could unlock the assistant. See README.md.");

/// Anyone can sign with this one, so only debug builds accept it.
#[cfg(debug_assertions)]
pub const TEST_PRIVATE_KEY: [u8; 32] = [7; 32];

const PREFIX: &str = "SO1-";
const DETAILS: usize = 8; // number and end date, 4 bytes each
const ENTRY: &str = "licence";

#[derive(Clone, Copy, Debug, PartialEq)]
struct Licence {
    number: u32,
    /// The last day it works, as in 20271231.
    until: u32,
}

fn as_number(date: Date) -> u32 {
    date.year() as u32 * 10_000 + u32::from(u8::from(date.month())) * 100 + u32::from(date.day())
}

fn as_text(date: u32) -> String {
    format!("{:04}-{:02}-{:02}", date / 10_000, date / 100 % 100, date % 100)
}

fn as_date(text: &str) -> Option<Date> {
    let mut parts = text.split('-');
    let (year, month, day) = (parts.next()?, parts.next()?.parse::<u8>().ok()?, parts.next()?.parse().ok()?);
    let date = Date::from_calendar_date(year.parse().ok()?, Month::try_from(month).ok()?, day).ok()?;
    (parts.next().is_none() && (2000..=9999).contains(&date.year())).then_some(date)
}

/// Used by `examples/licence.rs`. The app itself never signs anything.
pub fn issue(private_key: &[u8; 32], number: u32, until: &str) -> Result<String, String> {
    let until = as_date(until).ok_or("Write the end date as YYYY-MM-DD.")?;
    let mut bytes = [number.to_be_bytes(), as_number(until).to_be_bytes()].concat();
    let signature = SigningKey::from_bytes(private_key).sign(&message(&bytes));
    bytes.extend(signature.to_bytes());
    Ok(format!("{PREFIX}{}", BASE64.encode(bytes)))
}

pub fn public_key(private_key: &[u8; 32]) -> String {
    BASE64.encode(SigningKey::from_bytes(private_key).verifying_key().as_bytes())
}

/// Names what is signed, so a signature made for something else can never pass as a licence.
fn message(details: &[u8]) -> Vec<u8> {
    [b"study-ops licence 1\0", details].concat()
}

fn trusted_keys() -> Vec<VerifyingKey> {
    let real = PUBLIC_KEY.and_then(|key| VerifyingKey::from_bytes(&BASE64.decode(key).ok()?.try_into().ok()?).ok());
    #[cfg(debug_assertions)]
    let test = Some(SigningKey::from_bytes(&TEST_PRIVATE_KEY).verifying_key());
    #[cfg(not(debug_assertions))]
    let test = None;
    real.into_iter().chain(test).collect()
}

fn read(key: &str, trusted: &[VerifyingKey]) -> Option<Licence> {
    // Copying from an email can add spaces and line breaks.
    let key: String = key.split_whitespace().collect();
    let bytes = BASE64.decode(key.strip_prefix(PREFIX)?).ok()?;
    let (details, signature) = bytes.split_at_checked(DETAILS)?;
    let signature = Signature::from_slice(signature).ok()?;
    trusted.iter().find(|by| by.verify_strict(&message(details), &signature).is_ok())?;
    let part = |from: usize| Some(u32::from_be_bytes(details[from..from + 4].try_into().ok()?));
    Some(Licence { number: part(0)?, until: part(4)? })
}

/// Mirrored by `Licence` in `desktop/src/native.ts`.
#[derive(Debug, PartialEq, Serialize)]
#[serde(tag = "state", rename_all = "lowercase")]
pub enum Status {
    None,
    Active { number: u32, until: String },
    Ended { number: u32, until: String },
}

fn status(key: Option<&str>, today: u32) -> Status {
    match key.and_then(|key| read(key, &trusted_keys())) {
        None => Status::None,
        Some(Licence { number, until }) if today <= until => Status::Active { number, until: as_text(until) },
        Some(Licence { number, until }) => Status::Ended { number, until: as_text(until) },
    }
}

/// The date where the day ends last, so a licence works through its last day everywhere.
fn today() -> u32 {
    as_number((OffsetDateTime::now_utc() - Duration::hours(12)).date())
}

fn check(key: &str, today: u32) -> Result<Status, String> {
    match status(Some(key), today) {
        Status::None => Err("That is not a study-ops licence key. Copy the whole key, starting with SO1-.".into()),
        Status::Ended { until, .. } => Err(format!("That licence ended on {until}. Add the key for your new one.")),
        active => Ok(active),
    }
}

async fn current() -> Result<Status, String> {
    let key = blocking(|| keys::read(ENTRY)).await?;
    Ok(status(key.as_deref(), today()))
}

/// Checked for each question, so hiding the page's lock is not enough to use the assistant.
pub async fn require() -> Result<(), String> {
    match current().await? {
        Status::Active { .. } => Ok(()),
        Status::Ended { until, .. } => Err(format!("Your licence ended on {until}. Add a new key to keep using the assistant.")),
        Status::None => Err("The assistant needs a licence key.".into()),
    }
}

#[tauri::command]
pub async fn licence() -> Result<Status, String> {
    current().await
}

#[tauri::command]
pub async fn add_licence(key: String) -> Result<Status, String> {
    let status = check(&key, today())?;
    let key: String = key.split_whitespace().collect();
    blocking(move || keys::write(ENTRY, &key)).await?;
    Ok(status)
}

#[tauri::command]
pub async fn remove_licence() -> Result<(), String> {
    blocking(|| keys::remove(ENTRY)).await
}

#[cfg(test)]
mod tests {
    use super::*;

    fn key(until: &str) -> String {
        issue(&TEST_PRIVATE_KEY, 42, until).unwrap()
    }

    #[test]
    fn works_through_its_last_day() {
        let key = key("2027-12-31");
        let until = || "2027-12-31".to_owned();
        assert_eq!(status(Some(&key), 20271231), Status::Active { number: 42, until: until() });
        assert_eq!(status(Some(&key), 20280101), Status::Ended { number: 42, until: until() });
        assert!(check(&key, 20280101).unwrap_err().contains("2027-12-31"));
        assert_eq!(status(None, 20270101), Status::None);
    }

    #[test]
    fn survives_being_copied_from_an_email() {
        let key = key("2027-12-31");
        let (start, end) = key.split_at(40);
        assert!(check(&format!("  {start}\r\n {end}\n"), 20270101).is_ok());
    }

    #[test]
    fn rejects_every_changed_or_cut_key() {
        let key = key("2027-12-31");
        let trusted = trusted_keys();
        let bytes = BASE64.decode(&key[PREFIX.len()..]).unwrap();
        for at in 0..bytes.len() {
            let mut changed = bytes.clone();
            changed[at] ^= 1;
            assert_eq!(read(&format!("{PREFIX}{}", BASE64.encode(changed)), &trusted), None, "byte {at}");
            assert_eq!(read(&format!("{PREFIX}{}", BASE64.encode(&bytes[..at])), &trusted), None, "cut at {at}");
        }
        for other in ["", "SO1-", "SO1-é", &key[PREFIX.len()..], &format!("{key}AAAA")] {
            assert_eq!(read(other, &trusted), None, "{other}");
        }
    }

    #[test]
    fn rejects_a_key_signed_by_someone_else() {
        let forged = issue(&[8; 32], 42, "2027-12-31").unwrap();
        assert_eq!(read(&forged, &trusted_keys()), None);
    }

    #[test]
    fn needs_a_real_end_date() {
        for bad in ["", "2027-02-30", "2027-13-01", "31-12-2027", "2027-12-31-1", "tomorrow"] {
            assert!(issue(&TEST_PRIVATE_KEY, 1, bad).is_err(), "{bad}");
        }
    }

    #[test]
    fn the_public_key_can_be_read() {
        if let Some(key) = PUBLIC_KEY {
            assert!(BASE64.decode(key).is_ok_and(|bytes| bytes.len() == 32));
            assert_ne!(key, public_key(&TEST_PRIVATE_KEY));
        }
    }

    /// Signed by the real private key, and long over. If this fails, PUBLIC_KEY changed and every licence sold stops working.
    #[test]
    fn still_accepts_licences_from_the_real_key() {
        let old = "SO1-AAAAAAExLWX80pypy3T9goGL-Pa6UZo8a40zDkv3Wp-1wSda5cfpk0opZIlaBS8XU2iDA_Fy4LRORc2FJj1zHW13OKpGJvsJ";
        assert_eq!(status(Some(old), 20270101), Status::Ended { number: 0, until: "2000-01-01".into() });
    }
}
