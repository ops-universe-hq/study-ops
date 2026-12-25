//! Keeps the window on the app's own pages and hands web links to the default browser.

use tauri::Url;

#[derive(Debug, PartialEq)]
enum Target {
    App,
    Browser,
    Blocked,
}

fn classify(url: &Url, dev_url: Option<&Url>) -> Target {
    // Bundled pages are tauri://localhost on macOS and http(s)://tauri.localhost on Windows.
    let bundled = match url.scheme() {
        "tauri" => url.host_str() == Some("localhost"),
        "http" | "https" => url.host_str() == Some("tauri.localhost"),
        _ => false,
    };
    if bundled || dev_url.is_some_and(|dev| dev.origin() == url.origin()) {
        Target::App
    } else if url.scheme() == "https" {
        Target::Browser
    } else {
        Target::Blocked
    }
}

/// Returns whether the window itself may load `url`.
pub fn allow(url: &Url, dev_url: Option<&Url>) -> bool {
    match classify(url, dev_url) {
        Target::App => true,
        Target::Browser => {
            if let Err(error) = tauri_plugin_opener::open_url(url.as_str(), None::<&str>) {
                eprintln!("could not open {url} in the browser: {error}");
            }
            false
        }
        Target::Blocked => false,
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    fn check(url: &str, dev: Option<&str>) -> Target {
        let dev = dev.map(|d| Url::parse(d).unwrap());
        classify(&Url::parse(url).unwrap(), dev.as_ref())
    }

    #[test]
    fn bundled_pages_stay_in_the_app() {
        assert_eq!(check("tauri://localhost/#solutions", None), Target::App);
        assert_eq!(check("http://tauri.localhost/", None), Target::App);
    }

    #[test]
    fn dev_server_is_the_app_only_in_development() {
        let dev = "http://localhost:1430";
        assert_eq!(check("http://localhost:1430/#p-1", Some(dev)), Target::App);
        assert_eq!(check("http://localhost:1430/", None), Target::Blocked);
        assert_eq!(check("http://localhost:9999/", Some(dev)), Target::Blocked);
    }

    #[test]
    fn web_links_go_to_the_browser() {
        assert_eq!(check("https://leetcode.com/problems/two-sum/", None), Target::Browser);
        assert_eq!(check("https://tauri.localhost.evil.com/", None), Target::Browser);
    }

    #[test]
    fn everything_else_is_blocked() {
        for url in ["file:///etc/passwd", "http://example.com/", "javascript:alert(1)"] {
            assert_eq!(check(url, None), Target::Blocked);
        }
    }
}
