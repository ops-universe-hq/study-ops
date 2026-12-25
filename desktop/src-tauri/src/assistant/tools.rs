//! AI programs already on this computer. Each runs as its maker ships it, under the student's own
//! sign-in, which this app never sees. It gets the question, an empty folder and no permissions.

use std::{
    env,
    ffi::OsString,
    fs,
    path::{Path, PathBuf},
    process::Stdio,
};

use serde_json::Value;
use tokio::{
    io::{AsyncBufReadExt, AsyncReadExt, AsyncWriteExt, BufReader},
    process::Command,
};

use super::{Answer, Question, Role, INSTRUCTIONS};

pub enum Tool {
    Claude,
    Codex,
    Antigravity,
    Grok,
}

impl Tool {
    fn program(&self) -> &'static str {
        match self {
            Tool::Claude => "claude",
            Tool::Codex => "codex",
            Tool::Antigravity => "agy",
            Tool::Grok => "grok",
        }
    }

    /// Arguments that ask for an answer as JSON lines, with the program's own tools, settings and
    /// history switched off as far as it allows.
    fn arguments(&self, prompt: &str) -> Vec<String> {
        let list = |items: &[&str]| items.iter().map(|item| (*item).to_owned()).collect::<Vec<_>>();
        match self {
            Tool::Claude => list(&[
                "-p", "--safe-mode", "--tools", "", "--strict-mcp-config", "--disable-slash-commands", "--no-session-persistence",
                "--system-prompt", INSTRUCTIONS, "--output-format", "stream-json", "--include-partial-messages", "--verbose",
            ]),
            Tool::Codex => {
                let mut arguments = list(&[
                    "exec", "--json", "--ephemeral", "--ignore-user-config", "--ignore-rules", "--skip-git-repo-check",
                    "--sandbox", "read-only", "--color", "never",
                ]);
                for feature in ["shell_tool", "unified_exec", "apps", "plugins", "hooks", "browser_use", "computer_use", "image_generation"] {
                    arguments.extend(list(&["--disable", feature]));
                }
                arguments.push("-".into());
                arguments
            }
            Tool::Antigravity => list(&["-p", prompt, "--sandbox", "--output-format", "stream-json"]),
            Tool::Grok => {
                let mut arguments = list(&["-p", prompt, "--verbatim", "--no-auto-update", "--output-format", "streaming-json"]);
                for action in ["Bash", "Edit", "Write", "Read", "Grep", "WebFetch", "MCPTool"] {
                    arguments.extend(["--deny".into(), format!("{action}(*)")]);
                }
                arguments
            }
        }
    }

    fn reads_prompt_from_input(&self) -> bool {
        matches!(self, Tool::Claude | Tool::Codex)
    }

    fn read_event(&self, event: &Value) -> Event {
        let text = |value: &Value| value.as_str().filter(|text| !text.is_empty()).map(|text| Event::Text(text.into()));
        let failed = |value: &Value| Event::Failed(value.as_str().unwrap_or("no reason given").into());
        let kind = event["type"].as_str().unwrap_or_default();
        match (self, kind) {
            (Tool::Claude, "stream_event") => text(&event["event"]["delta"]["text"]).unwrap_or(Event::Nothing),
            (Tool::Claude, "result") if event["is_error"] == true => failed(&event["result"]),
            (Tool::Claude, "result") => Event::Done,
            // Whole messages, not pieces, so each is its own paragraph.
            (Tool::Codex, "item.completed") if event["item"]["type"] == "agent_message" => {
                event["item"]["text"].as_str().map_or(Event::Nothing, |text| Event::Text(format!("{text}\n\n")))
            }
            (Tool::Codex, "turn.failed") => failed(&event["error"]["message"]),
            (Tool::Codex, "turn.completed") => Event::Done,
            (Tool::Antigravity, "step_update") if event["step_type"] == "agent_response" => text(&event["text_delta"]).unwrap_or(Event::Nothing),
            (Tool::Antigravity, "result") if !event["error"].is_null() => {
                failed(if event["error"].is_string() { &event["error"] } else { &event["error"]["message"] })
            }
            (Tool::Antigravity, "result") => Event::Done,
            (Tool::Grok, "text") => text(&event["data"]).unwrap_or(Event::Nothing),
            (Tool::Grok, "error") => failed(&event["message"]),
            (Tool::Grok, "end") => Event::Done,
            _ => Event::Nothing,
        }
    }
}

#[derive(Debug, PartialEq)]
enum Event {
    Text(String),
    Done,
    Failed(String),
    Nothing,
}

fn home() -> PathBuf {
    env::home_dir().unwrap_or_default()
}

/// Where programs are kept. An app opened from the Dock is not given the terminal's PATH, so the
/// usual install folders are added.
fn folders() -> Vec<PathBuf> {
    let home = home();
    let mut folders: Vec<PathBuf> = env::var_os("PATH").map(|path| env::split_paths(&path).collect()).unwrap_or_default();
    folders.extend([".local/bin", ".claude/local", ".grok/bin", ".bun/bin", ".volta/bin", ".npm-global/bin", ".cargo/bin"].map(|folder| home.join(folder)));
    if cfg!(windows) {
        folders.extend(env::var_os("APPDATA").map(|data| PathBuf::from(data).join("npm")));
    } else {
        folders.extend(["/opt/homebrew/bin", "/usr/local/bin"].map(PathBuf::from));
        // Node versions installed with nvm.
        let versions = fs::read_dir(home.join(".nvm/versions/node")).into_iter().flatten().flatten();
        folders.extend(versions.map(|version| version.path().join("bin")));
        // The ChatGPT app brings its own copy of Codex.
        for apps in [PathBuf::from("/Applications"), home.join("Applications")] {
            folders.push(apps.join("ChatGPT.app/Contents/Resources/codex-cli/bin"));
        }
    }
    folders
}

fn find_in(folders: &[PathBuf], program: &str) -> Option<PathBuf> {
    let endings: &[&str] = if cfg!(windows) { &[".exe", ".cmd"] } else { &[""] };
    // A relative folder in PATH would depend on where the app was started.
    folders
        .iter()
        .filter(|folder| folder.is_absolute())
        .flat_map(|folder| endings.iter().map(move |ending| folder.join(format!("{program}{ending}"))))
        .find(|path| path.is_file())
}

pub fn find(tool: &Tool) -> Option<PathBuf> {
    find_in(&folders(), tool.program())
}

pub fn has_claude_app() -> bool {
    if cfg!(windows) {
        env::var_os("LOCALAPPDATA").is_some_and(|data| Path::new(&data).join("AnthropicClaude").is_dir())
    } else {
        Path::new("/Applications/Claude.app").is_dir() || home().join("Applications/Claude.app").is_dir()
    }
}

/// These programs take one message, so a longer conversation is written out in full.
fn prompt(tool: &Tool, question: &Question) -> String {
    let mut text = match tool {
        Tool::Claude => String::new(), // has its own place for instructions
        _ => format!("{INSTRUCTIONS}\n\nAnswer directly, without using any tools or files.\n\n"),
    };
    match question.turns.as_slice() {
        [only] => text.push_str(&only.text),
        turns => {
            text.push_str("The conversation so far:\n\n");
            for turn in turns {
                let who = if turn.role == Role::User { "student" } else { "you" };
                text.push_str(&format!("<{who}>\n{}\n</{who}>\n\n", turn.text));
            }
            text.push_str("Reply to the student's last message.");
        }
    }
    text
}

pub async fn ask(tool: &Tool, name: &str, folder: &Path, question: Question, send: impl Fn(&str)) -> Result<Answer, String> {
    let folders = folders();
    let program = find_in(&folders, tool.program()).ok_or_else(|| format!("{name} is not installed on this computer."))?;
    let not_started = |error: std::io::Error| format!("{name} could not be started: {error}");
    fs::create_dir_all(folder).map_err(not_started)?;
    let prompt = prompt(tool, &question);
    let path: OsString = env::join_paths(folders).unwrap_or_default();

    let mut command = Command::new(program);
    command
        .args(tool.arguments(&prompt))
        .current_dir(folder)
        .env("PATH", path) // some are scripts that need to find Node
        .stdin(Stdio::piped())
        .stdout(Stdio::piped())
        .stderr(Stdio::piped())
        .kill_on_drop(true);
    #[cfg(windows)]
    command.creation_flags(0x0800_0000); // no console window
    let mut child = command.spawn().map_err(not_started)?;

    let input = child.stdin.take();
    let write = async {
        if let Some(mut input) = input {
            if tool.reads_prompt_from_input() {
                let _ = input.write_all(prompt.as_bytes()).await; // if it quit early, its own error says why
            }
        }
    };
    let errors = child.stderr.take();
    let read_errors = async {
        let mut text = Vec::new();
        if let Some(mut errors) = errors {
            let _ = errors.read_to_end(&mut text).await;
        }
        String::from_utf8_lossy(&text).into_owned()
    };
    let output = child.stdout.take();
    let read = async {
        let (mut wrote, mut end) = (false, None);
        if let Some(output) = output {
            let mut lines = BufReader::new(output).lines();
            while let Ok(Some(line)) = lines.next_line().await {
                let Ok(event) = serde_json::from_str::<Value>(&line) else { continue };
                match tool.read_event(&event) {
                    Event::Text(text) => {
                        wrote = true;
                        send(&text);
                    }
                    Event::Done => end = Some(Ok(())),
                    Event::Failed(error) => end = Some(Err(error)),
                    Event::Nothing => {}
                }
            }
        }
        (wrote, end)
    };
    let ((), errors, (wrote, end)) = tokio::join!(write, read_errors, read);
    let status = child.wait().await.map_err(not_started)?;

    match end {
        Some(Err(error)) => Err(format!("{name} could not answer: {error}\nIf it needs you to sign in, open it once and sign in there.")),
        Some(Ok(())) if wrote => Ok(Answer::default()),
        _ if wrote && status.success() => Ok(Answer::default()),
        _ => {
            let last = errors.lines().rev().find(|line| !line.trim().is_empty()).unwrap_or("it did not say why");
            Err(format!("{name} stopped without an answer: {last}\nIf it needs you to sign in, open it once and sign in there."))
        }
    }
}

#[cfg(test)]
mod tests {
    use serde_json::json;

    use super::*;
    use crate::assistant::Turn;

    #[test]
    fn reads_each_program() {
        let text = |text: &str| Event::Text(text.into());
        let cases = [
            (Tool::Claude, json!({"type":"stream_event","event":{"type":"content_block_delta","delta":{"type":"text_delta","text":"ok"}}}), text("ok")),
            (Tool::Claude, json!({"type":"stream_event","event":{"delta":{"type":"thinking_delta","thinking":"hm"}}}), Event::Nothing),
            (Tool::Claude, json!({"type":"result","is_error":true,"result":"Please run /login"}), Event::Failed("Please run /login".into())),
            (Tool::Codex, json!({"type":"item.completed","item":{"type":"agent_message","text":"ok"}}), text("ok\n\n")),
            (Tool::Codex, json!({"type":"item.completed","item":{"type":"reasoning","text":"hm"}}), Event::Nothing),
            (Tool::Codex, json!({"type":"turn.failed","error":{"message":"no"}}), Event::Failed("no".into())),
            (Tool::Antigravity, json!({"type":"step_update","step_type":"agent_response","text_delta":"ok"}), text("ok")),
            (Tool::Antigravity, json!({"type":"step_update","step_type":"tool","text_delta":"x"}), Event::Nothing),
            (Tool::Grok, json!({"type":"text","data":"ok"}), text("ok")),
            (Tool::Grok, json!({"type":"thought","data":"hm"}), Event::Nothing),
        ];
        for (tool, event, expected) in cases {
            assert_eq!(tool.read_event(&event), expected, "{event}");
        }
    }

    #[test]
    fn writes_out_a_longer_conversation() {
        let turn = |role, text: &str| Turn { role, text: text.into() };
        let turns = vec![turn(Role::User, "Hint?"), turn(Role::Assistant, "Map."), turn(Role::User, "Why?")];
        let text = prompt(&Tool::Claude, &Question::new(None, "Two Sum", turns).unwrap());
        assert!(text.contains("<you>\nMap.\n</you>") && text.ends_with("last message."));
    }

    #[test]
    fn ignores_relative_folders() {
        assert_eq!(find_in(&[PathBuf::from("."), PathBuf::from("src")], "main.rs"), None);
    }
}
