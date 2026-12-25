//! For the maintainer: makes the signing keys, and licence keys for customers.

use std::{env, fs::OpenOptions, io::Write, process::ExitCode};

use study_ops_desktop::licence::{issue, public_key};

const HELP: &str = "\
cargo run --example licence -- new-keys <private key file>
cargo run --example licence -- issue <private key file> <licence number> <last day, YYYY-MM-DD>
cargo run --example licence -- test <last day, YYYY-MM-DD>    (works in debug builds only)";

fn hex(bytes: &[u8]) -> String {
    bytes.iter().map(|byte| format!("{byte:02x}")).collect()
}

fn read_private_key(path: &str) -> Result<[u8; 32], String> {
    let text = std::fs::read_to_string(path).map_err(|error| format!("{path}: {error}"))?;
    let text = text.trim();
    let bytes: Option<Vec<u8>> = (0..text.len()).step_by(2).map(|at| u8::from_str_radix(text.get(at..at + 2)?, 16).ok()).collect();
    bytes.and_then(|bytes| bytes.try_into().ok()).ok_or_else(|| format!("{path} is not a private key file."))
}

fn new_keys(path: &str) -> Result<String, String> {
    let mut private_key = [0; 32];
    getrandom::fill(&mut private_key).map_err(|error| error.to_string())?;
    let mut options = OpenOptions::new();
    options.write(true).create_new(true); // never over an existing key: its licences would stop working
    #[cfg(unix)]
    std::os::unix::fs::OpenOptionsExt::mode(&mut options, 0o600);
    let mut file = options.open(path).map_err(|error| format!("{path}: {error}"))?;
    writeln!(file, "{}", hex(&private_key)).map_err(|error| format!("{path}: {error}"))?;
    Ok(format!(
        "The private key is in {path}. Back it up, and keep it out of the repository.\nPut this in src/licence.rs:\n\nconst PUBLIC_KEY: Option<&str> = Some(\"{}\");",
        public_key(&private_key)
    ))
}

fn run(arguments: &[&str]) -> Result<String, String> {
    match arguments {
        ["new-keys", path] => new_keys(path),
        ["issue", path, number, until] => {
            let number = number.parse().map_err(|_| "The licence number must be a whole number.")?;
            issue(&read_private_key(path)?, number, until)
        }
        #[cfg(debug_assertions)]
        ["test", until] => issue(&study_ops_desktop::licence::TEST_PRIVATE_KEY, 0, until),
        _ => Err(HELP.into()),
    }
}

fn main() -> ExitCode {
    let arguments: Vec<String> = env::args().skip(1).collect();
    match run(&arguments.iter().map(String::as_str).collect::<Vec<_>>()) {
        Ok(text) => {
            println!("{text}");
            ExitCode::SUCCESS
        }
        Err(error) => {
            eprintln!("{error}");
            ExitCode::FAILURE
        }
    }
}
