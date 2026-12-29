//! A newer copy of the library, downloaded from the study-ops website when the user asks for it.
//! It is kept in the app's data folder and used until an app update brings a newer one.

use std::{collections::HashMap, fs, path::Path, time::Duration};

use reqwest::{Client, Response};
use serde::{
    de::{DeserializeOwned, Error},
    Deserialize, Deserializer, Serialize,
};
use serde_json::Value;
use tauri::{AppHandle, Manager};

use crate::saved;

const SITE: &str = "https://ops-universe-hq.github.io/study-ops/library";
/// Raised with FORMAT in `desktop/scripts/library.mjs`.
const FORMAT: u32 = 1;
const MAX_BYTES: usize = 64 * 1024 * 1024;
const PLATFORMS: [&str; 6] = ["leetcode", "gfg", "hackerrank", "codeforces", "codechef", "hackerearth"];
const LANGS: [&str; 6] = ["cpp", "py", "js", "java", "sql", "sh"];
const DAMAGED: &str = "The downloaded library was damaged, so the one you have was kept. Try again later.";

/// Which copy of the library this is. Mirrored in `desktop/src/native.ts`.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct Stamp {
    format: u32,
    /// When its solutions last changed, in Unix seconds.
    made: u64,
    hash: String,
}

impl Stamp {
    fn newer_than(&self, other: &Stamp) -> bool {
        self.hash != other.hash && self.made > other.made
    }
}

/// What the website publishes in version.json.
#[derive(Deserialize)]
struct Published {
    #[serde(flatten)]
    library: Stamp,
    /// The newest released version of the app, once there is one.
    app: Option<String>,
}

/// Mirrored by `News` in `desktop/src/native.ts`.
#[derive(Debug, Default, PartialEq, Serialize)]
pub struct News {
    /// How many problems the library has, if a newer one was downloaded.
    problems: Option<usize>,
    /// The app version to update to, if there is a newer one.
    app: Option<String>,
}

fn version(text: &str) -> Option<[u32; 3]> {
    let parts: Option<Vec<u32>> = text.split('.').map(|part| part.parse().ok()).collect();
    parts?.try_into().ok()
}

/// The start of `Row` in `website/src/data/problems.ts`. The website may add parts at the end, which are ignored.
#[allow(dead_code)] // read only to check that every part is there
struct Row(String, Option<u32>, String, i8, Vec<String>, String, Vec<String>, String, String, Link, String);

impl<'de> Deserialize<'de> for Row {
    fn deserialize<D: Deserializer<'de>>(from: D) -> Result<Self, D::Error> {
        let mut parts = Vec::<Value>::deserialize(from)?.into_iter();
        let mut next = || parts.next().ok_or_else(|| D::Error::custom("a problem has parts missing"));
        fn read<T: DeserializeOwned, E: Error>(value: Value) -> Result<T, E> {
            serde_json::from_value(value).map_err(E::custom)
        }
        Ok(Row(
            read(next()?)?,
            read(next()?)?,
            read(next()?)?,
            read(next()?)?,
            read(next()?)?,
            read(next()?)?,
            read(next()?)?,
            read(next()?)?,
            read(next()?)?,
            read(next()?)?,
            read(next()?)?,
        ))
    }
}

#[derive(Deserialize)]
#[serde(untagged)]
enum Link {
    /// 0 for none, 1 when it follows from the id.
    Known(u8),
    Web(String),
}

#[derive(Deserialize)]
struct Page {
    solutions: Vec<Solution>,
}

#[derive(Deserialize)]
#[allow(dead_code)]
struct Solution {
    lang: String,
    code: String,
}

#[derive(Deserialize)]
struct Library {
    problems: Vec<Row>,
    pages: HashMap<String, Page>,
}

/// Checks that the page can show everything in the file. Returns its stamp and number of problems.
fn check(text: &str) -> Result<(Stamp, usize), String> {
    let damaged = |_| DAMAGED.to_string();
    let stamp: Stamp = serde_json::from_str(text).map_err(damaged)?;
    readable(&stamp)?;
    let library: Library = serde_json::from_str(text).map_err(damaged)?;
    let known = |lang: &String| LANGS.contains(&lang.as_str());
    let good = |Row(id, _, _, difficulty, _, _, langs, _, _, link, _): &Row| {
        id.strip_prefix("p-").and_then(|rest| rest.split_once('-')).is_some_and(|(platform, _)| PLATFORMS.contains(&platform))
            && (-1..=2).contains(difficulty)
            && langs.iter().all(known)
            && match link {
                Link::Known(kind) => *kind <= 1,
                Link::Web(url) => url.starts_with("https://"),
            }
            && library.pages.get(id).is_some_and(|page| page.solutions.iter().all(|solution| known(&solution.lang)))
    };
    if library.problems.is_empty() || !library.problems.iter().all(good) {
        return Err(DAMAGED.into());
    }
    Ok((stamp, library.problems.len()))
}

fn readable(stamp: &Stamp) -> Result<(), String> {
    if stamp.format == FORMAT {
        Ok(())
    } else {
        Err("The new solutions need a newer version of study-ops. Update the app to get them.".into())
    }
}

/// The downloaded copy, if it is newer than the one inside the app. Any other copy is of no use, so it is removed.
fn open(path: &Path, bundled: &Stamp) -> Option<String> {
    let text = fs::read(path).ok()?;
    let text = String::from_utf8(text).ok().filter(|text| check(text).is_ok_and(|(stamp, _)| stamp.newer_than(bundled)));
    if text.is_none() {
        let _ = fs::remove_file(path);
    }
    text
}

async fn get(client: &Client, url: String) -> Result<String, String> {
    let offline = |_| "The study-ops website could not be reached. Check your connection and try again.".to_string();
    let mut response: Response = client.get(url).send().await.map_err(offline)?;
    if !response.status().is_success() {
        return Err("The study-ops website has no library to download right now. Try again later.".into());
    }
    let mut body = Vec::new();
    while let Some(part) = response.chunk().await.map_err(offline)? {
        if body.len() + part.len() > MAX_BYTES {
            return Err(DAMAGED.into());
        }
        body.extend_from_slice(&part);
    }
    String::from_utf8(body).map_err(|_| DAMAGED.into())
}

/// Looks for a newer app, and downloads the published library if it is newer than `current`.
async fn refresh(site: &str, path: &Path, current: &Stamp, running: &str) -> Result<News, String> {
    let client = Client::builder()
        .https_only(!cfg!(debug_assertions)) // tests and development use a local server
        .connect_timeout(Duration::from_secs(15))
        .read_timeout(Duration::from_secs(30))
        .build()
        .map_err(|error| error.to_string())?;
    // A small file first, so checking costs next to nothing when there is nothing new.
    let published: Published = serde_json::from_str(&get(&client, format!("{site}/version.json")).await?).map_err(|_| DAMAGED.to_string())?;
    let app = published.app.filter(|app| version(app) > version(running)); // text that is not a version counts as oldest
    if !published.library.newer_than(current) {
        return Ok(News { problems: None, app });
    }
    if app.is_some() && readable(&published.library).is_err() {
        return Ok(News { problems: None, app }); // the update brings them
    }
    readable(&published.library)?;
    let text = get(&client, format!("{site}/library.json")).await?;
    let (stamp, problems) = check(&text)?;
    if !stamp.newer_than(current) {
        return Ok(News { problems: None, app }); // the website was being updated between the two downloads
    }
    saved::write(path, text.as_bytes()).map_err(|error| format!("The new solutions could not be kept: {error}"))?;
    Ok(News { problems: Some(problems), app })
}

/// Development builds can try a copy that is not published yet.
pub fn local_site() -> Option<String> {
    if cfg!(debug_assertions) { std::env::var("STUDY_OPS_LIBRARY").ok() } else { None }
}

fn path(app: &AppHandle) -> Result<std::path::PathBuf, String> {
    let folder = app.path().app_data_dir().map_err(|error| error.to_string())?;
    Ok(folder.join("library.json"))
}

#[tauri::command]
pub async fn downloaded_library(app: AppHandle, bundled: Stamp) -> Result<Option<String>, String> {
    let path = path(&app)?;
    crate::blocking(move || Ok(open(&path, &bundled))).await
}

#[tauri::command]
pub async fn refresh_library(app: AppHandle, current: Stamp) -> Result<News, String> {
    refresh(local_site().as_deref().unwrap_or(SITE), &path(&app)?, &current, &app.package_info().version.to_string()).await
}

#[cfg(test)]
mod tests {
    use super::*;
    use std::{
        io::{Read, Write},
        net::TcpListener,
        path::PathBuf,
        thread,
    };

    fn stamp(made: u64, hash: &str) -> Stamp {
        Stamp { format: FORMAT, made, hash: hash.into() }
    }

    fn library(made: u64, hash: &str) -> String {
        format!(
            r#"{{"format":1,"made":{made},"hash":"{hash}",
            "problems":[["p-leetcode-two-sum",1,"Two Sum",0,["Arrays"],"Hashing",["cpp"],"O(n)","",1,"0001-two-sum"]],
            "pages":{{"p-leetcode-two-sum":{{"solutions":[{{"lang":"cpp","code":"int x;","origin":"manual"}}]}}}}}}"#
        )
    }

    struct Temp(PathBuf);
    impl Temp {
        fn new(name: &str) -> Self {
            let folder = std::env::temp_dir().join(format!("study-ops-library-{}-{name}", std::process::id()));
            let _ = fs::remove_dir_all(&folder);
            fs::create_dir_all(&folder).unwrap();
            Temp(folder)
        }
        fn file(&self) -> PathBuf {
            self.0.join("library.json")
        }
    }
    impl Drop for Temp {
        fn drop(&mut self) {
            let _ = fs::remove_dir_all(&self.0);
        }
    }

    /// Answers one request per item, in order, checking the path asked for.
    fn serve(answers: Vec<(&'static str, u16, String)>) -> (String, thread::JoinHandle<()>) {
        let server = TcpListener::bind("127.0.0.1:0").unwrap();
        let site = format!("http://{}", server.local_addr().unwrap());
        let done = thread::spawn(move || {
            for (path, status, body) in answers {
                let (mut stream, _) = server.accept().unwrap();
                let mut request = [0; 2048];
                let n = stream.read(&mut request).unwrap();
                assert!(String::from_utf8_lossy(&request[..n]).starts_with(&format!("GET {path} ")));
                write!(stream, "HTTP/1.1 {status} X\r\nContent-Length: {}\r\nConnection: close\r\n\r\n{body}", body.len()).unwrap();
            }
        });
        (site, done)
    }

    fn run(site: &str, path: &Path, current: &Stamp) -> Result<News, String> {
        tauri::async_runtime::block_on(refresh(site, path, current, "0.9.0"))
    }

    fn published(made: u64, hash: &str) -> String {
        serde_json::to_string(&stamp(made, hash)).unwrap()
    }

    #[test]
    fn downloads_a_newer_library_and_opens_it() {
        let temp = Temp::new("newer");
        let (site, done) = serve(vec![("/version.json", 200, published(20, "b")), ("/library.json", 200, library(20, "b"))]);
        assert_eq!(run(&site, &temp.file(), &stamp(10, "a")), Ok(News { problems: Some(1), app: None }));
        done.join().unwrap();
        assert_eq!(open(&temp.file(), &stamp(10, "a")), Some(library(20, "b")));
    }

    #[test]
    fn downloads_nothing_when_there_is_nothing_new() {
        let temp = Temp::new("same");
        for body in [published(20, "a"), published(5, "b")] {
            let (site, done) = serve(vec![("/version.json", 200, body)]);
            assert_eq!(run(&site, &temp.file(), &stamp(10, "a")), Ok(News::default()));
            done.join().unwrap();
        }
        assert!(!temp.file().exists());
    }

    #[test]
    fn says_when_a_newer_app_is_out() {
        let temp = Temp::new("app");
        let with_app = |made, format: u32, app: &str| format!(r#"{{"format":{format},"made":{made},"hash":"b","app":"{app}"}}"#);
        for (body, app) in [
            (with_app(5, 1, "0.10.0"), Some("0.10.0")),
            (with_app(5, 1, "0.9.0"), None),
            (with_app(5, 1, "0.8.9"), None),
            (with_app(5, 1, "soon"), None),
            (with_app(20, 2, "1.0.0"), Some("1.0.0")), // solutions this version cannot read
        ] {
            let (site, done) = serve(vec![("/version.json", 200, body)]);
            assert_eq!(run(&site, &temp.file(), &stamp(10, "a")), Ok(News { problems: None, app: app.map(Into::into) }));
            done.join().unwrap();
        }
        let (site, done) = serve(vec![("/version.json", 200, with_app(20, 2, "0.9.0"))]);
        assert!(run(&site, &temp.file(), &stamp(10, "a")).unwrap_err().contains("newer version"));
        done.join().unwrap();
    }

    #[test]
    fn a_bad_download_keeps_the_copy_you_have() {
        let temp = Temp::new("bad");
        fs::write(temp.file(), library(10, "a")).unwrap();
        let cut = library(20, "b")[..200].to_string();
        for (status, body) in [(200, cut), (404, String::new())] {
            let (site, done) = serve(vec![("/version.json", 200, published(20, "b")), ("/library.json", status, body)]);
            assert!(run(&site, &temp.file(), &stamp(10, "a")).is_err());
            done.join().unwrap();
        }
        assert_eq!(fs::read_to_string(temp.file()).unwrap(), library(10, "a"));
    }

    #[test]
    fn refuses_what_the_app_could_not_show() {
        assert!(check(&library(1, "a")).is_ok());
        for (from, to) in [
            (r#""format":1"#, r#""format":2"#),
            (r#""lang":"cpp""#, r#""lang":"cobol""#),
            (r#"["cpp"]"#, r#"["cobol"]"#),
            (r#""",1,"#, r#""","http://example.com","#),
            (r#"["p-leetcode-two-sum""#, r#"["p-other-two-sum""#),
            (r#"{"p-leetcode-two-sum""#, r#"{"p-leetcode-three-sum""#),
        ] {
            let changed = library(1, "a").replace(from, to);
            assert_ne!(changed, library(1, "a"), "{from}");
            assert!(check(&changed).is_err(), "{to}");
        }
    }

    #[test]
    fn accepts_parts_added_later_but_not_missing_ones() {
        let end = r#""0001-two-sum"]"#;
        assert!(check(&library(1, "a").replace(end, r#""0001-two-sum",1,{"new":true}]"#)).is_ok());
        assert!(check(&library(1, "a").replace(&format!(",{end}"), "]")).is_err());
    }

    #[test]
    fn accepts_every_site_the_library_covers() {
        for platform in PLATFORMS {
            let id = format!("p-{platform}-two-sum");
            assert!(check(&library(1, "a").replace("p-leetcode-two-sum", &id)).is_ok(), "{platform}");
        }
    }

    /// Fails when the website changes its data in a way installed apps could not read. Needs `npm run data`.
    #[test]
    fn can_read_what_the_website_publishes_now() {
        let site = Path::new(env!("CARGO_MANIFEST_DIR")).join("../../website");
        let read = |path: PathBuf| fs::read_to_string(&path).unwrap_or_else(|error| panic!("{}: {error}", path.display()));
        let problems = read(site.join("src/data/generated/problems.json"));
        let rows: Vec<Value> = serde_json::from_str(&problems).unwrap();
        let ids = rows.iter().map(|row| row[0].as_str().unwrap());
        let pages: Vec<String> = ids.map(|id| format!("\"{id}\":{}", read(site.join(format!("public/code/{id}.json"))))).collect();
        let text = format!(r#"{{"format":1,"made":1,"hash":"a","problems":{problems},"pages":{{{}}}}}"#, pages.join(","));
        assert_eq!(check(&text).map(|(_, count)| count), Ok(rows.len()));
    }

    #[test]
    fn an_app_update_with_a_newer_library_replaces_the_download() {
        let temp = Temp::new("update");
        fs::write(temp.file(), library(10, "a")).unwrap();
        assert_eq!(open(&temp.file(), &stamp(20, "b")), None);
        assert!(!temp.file().exists());
    }
}
