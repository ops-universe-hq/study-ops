//! Every AI the assistant can use. To add one that follows OpenAI's API, add a row.

use std::net::IpAddr;

use serde::{Deserialize, Serialize};
use tauri::Url;

use crate::{blocking, keys};

use super::{compatible_api, tools::{self, Tool}};

/// Which of OpenAI's two request formats a service follows.
#[derive(Clone, Copy, Debug, PartialEq)]
pub enum Format {
    Responses,
    Chat,
}

pub enum Kind {
    Anthropic,
    Api { base: &'static str, format: Format },
    /// A model server on this computer, at its usual address.
    Local { base: &'static str },
    /// Any other compatible server, at an address the student gives.
    Server,
    /// A program already installed and signed in on this computer.
    Tool(Tool),
}

pub struct Provider {
    pub id: &'static str,
    pub name: &'static str,
    pub kind: Kind,
    /// Where to get a key, or the program.
    get: &'static str,
}

const fn row(id: &'static str, name: &'static str, kind: Kind, get: &'static str) -> Provider {
    Provider { id, name, kind, get }
}
const fn api(base: &'static str, format: Format) -> Kind {
    Kind::Api { base, format }
}

static PROVIDERS: [Provider; 14] = [
    row("claude-code", "Claude Code", Kind::Tool(Tool::Claude), "https://code.claude.com/docs/en/setup"),
    row("codex", "Codex (ChatGPT)", Kind::Tool(Tool::Codex), "https://developers.openai.com/codex/cli"),
    row("antigravity", "Antigravity CLI", Kind::Tool(Tool::Antigravity), "https://antigravity.google/docs"),
    row("grok-build", "Grok Build CLI", Kind::Tool(Tool::Grok), "https://x.ai/cli"),
    row("ollama", "Ollama", Kind::Local { base: "http://127.0.0.1:11434/v1" }, "https://ollama.com/download"),
    row("lm-studio", "LM Studio", Kind::Local { base: "http://127.0.0.1:1234/v1" }, "https://lmstudio.ai/download"),
    row("server", "Another server", Kind::Server, ""),
    row("anthropic", "Anthropic", Kind::Anthropic, "https://platform.claude.com/settings/keys"),
    row("openai", "OpenAI", api("https://api.openai.com/v1", Format::Responses), "https://platform.openai.com/api-keys"),
    row("gemini", "Google Gemini", api("https://generativelanguage.googleapis.com/v1beta/openai", Format::Chat), "https://aistudio.google.com/apikey"),
    row("xai", "Grok (xAI)", api("https://api.x.ai/v1", Format::Responses), "https://console.x.ai"),
    row("mistral", "Mistral", api("https://api.mistral.ai/v1", Format::Chat), "https://console.mistral.ai/api-keys"),
    row("deepseek", "DeepSeek", api("https://api.deepseek.com/v1", Format::Chat), "https://platform.deepseek.com/api_keys"),
    row("openrouter", "OpenRouter", api("https://openrouter.ai/api/v1", Format::Chat), "https://openrouter.ai/settings/keys"),
];

pub fn find(id: &str) -> Result<&'static Provider, String> {
    PROVIDERS.iter().find(|provider| provider.id == id).ok_or_else(|| "That AI is not one the app knows.".into())
}

/// Where a compatible service is, and how to talk to it.
pub struct Endpoint {
    pub name: &'static str,
    pub base: String,
    pub key: Option<String>,
    pub format: Format,
}

/// In debug builds only, so tests can stand in for the real services. A release build has no way
/// to send a key anywhere but the addresses above.
pub fn address(real: &str) -> String {
    #[cfg(debug_assertions)]
    if let Ok(test) = std::env::var("STUDY_OPS_TEST_API") {
        return test;
    }
    real.to_owned()
}

impl Provider {
    pub fn needs_secret(&self) -> bool {
        matches!(self.kind, Kind::Anthropic | Kind::Api { .. } | Kind::Server)
    }

    pub fn endpoint(&self, secret: Option<&str>) -> Result<Endpoint, String> {
        let (base, key, format) = match &self.kind {
            Kind::Api { base, format } => (address(base), secret.map(str::to_owned), *format),
            Kind::Local { base } => ((*base).to_owned(), None, Format::Chat),
            Kind::Server => {
                let server = Server::from_secret(secret.unwrap_or_default())?;
                (server.url, server.key, Format::Chat)
            }
            Kind::Anthropic | Kind::Tool(_) => return Err(format!("{} has no compatible address.", self.name)),
        };
        Ok(Endpoint { name: self.name, base, key, format })
    }
}

/// The student's own server. Its address is kept with its key, so a key only ever goes to the
/// address it was given for.
#[derive(Debug, PartialEq, Serialize, Deserialize)]
pub struct Server {
    url: String,
    key: Option<String>,
}

impl Server {
    pub fn new(url: &str, key: &str) -> Result<Self, String> {
        let bad = "Enter the server's address, such as http://localhost:8080/v1.";
        let parsed = Url::parse(url.trim()).map_err(|_| bad)?;
        let host = parsed.host_str().ok_or(bad)?;
        let here = host == "localhost" || host.trim_matches(['[', ']']).parse::<IpAddr>().is_ok_and(|ip| ip.is_loopback());
        let key = Some(key.trim()).filter(|key| !key.is_empty()).map(str::to_owned);
        match parsed.scheme() {
            "https" => {}
            "http" if here || key.is_none() => {}
            "http" => return Err("A key can only be sent to this computer or to an https address.".into()),
            _ => return Err(bad.into()),
        }
        Ok(Self { url: parsed.as_str().trim_end_matches('/').to_owned(), key })
    }

    pub fn to_secret(&self) -> String {
        serde_json::to_string(self).unwrap_or_default()
    }

    fn from_secret(secret: &str) -> Result<Self, String> {
        serde_json::from_str(secret).map_err(|_| "The saved server address could not be read. Connect it again.".into())
    }
}

/// Mirrored by `Provider` in `desktop/src/native.ts`.
#[derive(Serialize)]
pub struct Status {
    id: &'static str,
    name: &'static str,
    group: &'static str,
    ready: bool,
    /// Why it cannot be used, when that is more than not being set up.
    problem: Option<String>,
    get: &'static str,
}

async fn status(provider: &'static Provider) -> Status {
    let mut problem = None;
    let (group, ready) = match &provider.kind {
        Kind::Tool(tool) => ("tool", tools::find(tool).is_some()),
        Kind::Local { base } => ("local", compatible_api::is_running(base).await),
        kind => {
            let saved = blocking(|| keys::read(provider.id)).await.unwrap_or_else(|error| {
                problem = Some(error);
                None
            });
            (if matches!(kind, Kind::Server) { "local" } else { "key" }, saved.is_some())
        }
    };
    Status { id: provider.id, name: provider.name, group, ready, problem, get: provider.get }
}

pub async fn statuses() -> Vec<Status> {
    let checks: Vec<_> = PROVIDERS.iter().map(|provider| tauri::async_runtime::spawn(status(provider))).collect();
    let mut found = Vec::new();
    for check in checks {
        found.extend(check.await);
    }
    if tools::has_claude_app() {
        // Not an AI the app talks to: it can only hand a question over.
        found.push(Status { id: "claude-app", name: "Claude app", group: "app", ready: true, problem: None, get: "" });
    }
    found
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn keys_go_only_to_this_computer_or_over_https() {
        for url in ["http://localhost:8080/v1", "http://127.0.0.1:1/v1", "http://[::1]:1/v1", "https://ai.example.com/v1/"] {
            assert!(Server::new(url, "k").is_ok(), "{url}");
        }
        assert!(Server::new("http://192.168.1.5:8080/v1", "k").is_err());
        assert!(Server::new("http://localhost.example.com/v1", "k").is_err());
        assert!(Server::new("http://192.168.1.5:8080/v1", "").is_ok());
        for url in ["", "localhost:8080", "file:///etc/passwd", "ftp://example.com"] {
            assert!(Server::new(url, "").is_err(), "{url}");
        }
    }

    #[test]
    fn a_server_survives_being_stored() {
        let server = Server::new("https://ai.example.com/v1/", " k ").unwrap();
        assert_eq!(server.url, "https://ai.example.com/v1");
        assert_eq!(Server::from_secret(&server.to_secret()).unwrap(), server);
    }

    #[test]
    fn ids_are_unique() {
        let ids: std::collections::HashSet<_> = PROVIDERS.iter().map(|provider| provider.id).collect();
        assert_eq!(ids.len(), PROVIDERS.len());
    }
}
