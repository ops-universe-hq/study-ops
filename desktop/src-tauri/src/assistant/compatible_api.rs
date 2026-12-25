//! Services that follow OpenAI's API: OpenAI, Grok, Gemini and others, and local model servers.

use std::{sync::OnceLock, time::Duration};

use reqwest::{redirect, Client, RequestBuilder, Response};
use serde_json::{json, Value};

use super::{declined, explain, providers::{Endpoint, Format}, Answer, Model, Question, Role, CUT_SHORT, INSTRUCTIONS};

fn client() -> &'static Client {
    static CLIENT: OnceLock<Client> = OnceLock::new();
    CLIENT.get_or_init(|| {
        Client::builder()
            .connect_timeout(Duration::from_secs(10))
            // Between two pieces of an answer. A local model can take minutes to load.
            .read_timeout(Duration::from_secs(300))
            // A key must not follow a redirect to another address.
            .redirect(redirect::Policy::none())
            .build()
            .expect("the system's TLS library is missing")
    })
}

pub async fn is_running(base: &str) -> bool {
    let reply = client().get(format!("{base}/models")).timeout(Duration::from_secs(1)).send().await;
    reply.is_ok_and(|reply| reply.status().is_success())
}

/// What a service said went wrong. Most send `{"error": {"message": …}}`; some send a plain
/// string, or wrap it in a list.
fn said(body: &Value) -> Option<&str> {
    let body = if body.is_array() { &body[0] } else { body };
    let error = &body["error"];
    error["message"].as_str().or_else(|| error.as_str()).or_else(|| body["message"].as_str())
}

async fn send(at: &Endpoint, mut request: RequestBuilder) -> Result<Response, String> {
    if let Some(key) = &at.key {
        request = request.bearer_auth(key);
    }
    let reply = request.send().await.map_err(|error| {
        if error.is_timeout() {
            format!("{} took too long to reply. Try again.", at.name)
        } else {
            let check = if at.base.starts_with("https:") { "your internet connection" } else { "that it is running" };
            format!("{} could not be reached. Check {check}.", at.name)
        }
    })?;
    let status = reply.status();
    if status.is_success() {
        return Ok(reply);
    }
    let text = reply.text().await.unwrap_or_default();
    let body: Value = serde_json::from_str(&text).unwrap_or_default();
    Err(explain(at.name, status.as_u16(), said(&body)))
}

/// Lists also name models for pictures, speech and search, which cannot hold a conversation.
fn can_chat(id: &str) -> bool {
    const OTHER: [&str; 18] = [
        "audio", "babbage", "dall-e", "davinci", "embed", "image", "imagen", "live", "lyria", "moderation", "ocr",
        "realtime", "rerank", "sora", "transcribe", "tts", "veo", "whisper",
    ];
    let id = id.to_lowercase();
    !OTHER.iter().any(|word| id.split(['-', '/', ':', '.', '_']).any(|part| part.starts_with(word)) || id.contains("dall-e"))
}

pub async fn models(at: &Endpoint) -> Result<Vec<Model>, String> {
    let request = client().get(format!("{}/models", at.base)).timeout(Duration::from_secs(20));
    let body: Value = send(at, request)
        .await?
        .json()
        .await
        .map_err(|_| format!("{} did not send a list of models.", at.name))?;
    let mut list: Vec<&Value> = body["data"].as_array().into_iter().flatten().collect();
    list.sort_by_key(|model| std::cmp::Reverse(model["created"].as_i64())); // newest first, where given
    Ok(list
        .into_iter()
        .filter_map(|model| model["id"].as_str())
        .map(|id| id.strip_prefix("models/").unwrap_or(id)) // Gemini adds this
        .filter(|id| can_chat(id))
        .map(|id| Model { id: id.into(), name: id.into() })
        .collect())
}

fn body(format: Format, model: &str, question: &Question) -> Value {
    let turns = question.turns.iter().map(|turn| {
        json!({ "role": if turn.role == Role::User { "user" } else { "assistant" }, "content": turn.text })
    });
    match format {
        // `store: false`: the service should not keep the conversation for later requests.
        Format::Responses => json!({
            "model": model, "instructions": INSTRUCTIONS, "input": turns.collect::<Vec<_>>(), "stream": true, "store": false,
        }),
        Format::Chat => {
            let system = std::iter::once(json!({ "role": "system", "content": INSTRUCTIONS }));
            json!({ "model": model, "messages": system.chain(turns).collect::<Vec<_>>(), "stream": true })
        }
    }
}

#[derive(Debug, PartialEq)]
enum Event<'a> {
    Text(&'a str),
    Done,
    CutShort,
    Declined,
    Failed(&'a str),
    Nothing,
}

fn read_event(format: Format, event: &Value) -> Event<'_> {
    if let Some(error) = said(event).filter(|_| !event["error"].is_null()) {
        return Event::Failed(error);
    }
    match format {
        Format::Chat => {
            let choice = &event["choices"][0];
            match (choice["delta"]["content"].as_str(), choice["finish_reason"].as_str()) {
                (Some(text), None) if !text.is_empty() => Event::Text(text),
                (_, Some("length")) => Event::CutShort,
                (_, Some("content_filter")) => Event::Declined,
                (Some(text), Some(_)) if !text.is_empty() => Event::Text(text), // all in one piece
                (_, Some(_)) => Event::Done,
                _ => Event::Nothing,
            }
        }
        Format::Responses => match event["type"].as_str().unwrap_or_default() {
            "response.output_text.delta" | "response.refusal.delta" => event["delta"].as_str().map_or(Event::Nothing, Event::Text),
            "response.completed" => Event::Done,
            "response.incomplete" if event["response"]["incomplete_details"]["reason"] == "content_filter" => Event::Declined,
            "response.incomplete" => Event::CutShort,
            "response.failed" => Event::Failed(said(&event["response"]).unwrap_or("no reason given")),
            "error" => Event::Failed(event["message"].as_str().unwrap_or("no reason given")),
            _ => Event::Nothing,
        },
    }
}

pub async fn ask(at: &Endpoint, question: Question, on_text: impl Fn(&str)) -> Result<Answer, String> {
    let model = question.model.as_deref().ok_or("Pick a model first.")?;
    let path = if at.format == Format::Responses { "responses" } else { "chat/completions" };
    let request = client().post(format!("{}/{path}", at.base)).json(&body(at.format, model, &question));
    let mut reply = send(at, request).await?;

    let mut waiting: Vec<u8> = Vec::new();
    let mut answer = None;
    let mut wrote = false;
    while let Some(piece) = reply.chunk().await.map_err(|_| format!("The connection to {} was lost part way.", at.name))? {
        waiting.extend_from_slice(&piece);
        // Whole lines only, so a letter split between two pieces stays in one.
        while let Some(end) = waiting.iter().position(|byte| *byte == b'\n') {
            let line: Vec<u8> = waiting.drain(..=end).collect();
            let line = String::from_utf8_lossy(&line);
            let Some(data) = line.strip_prefix("data:").map(str::trim) else { continue };
            if data == "[DONE]" {
                answer.get_or_insert_with(Answer::default);
                continue;
            }
            let Ok(event) = serde_json::from_str::<Value>(data) else { continue };
            match read_event(at.format, &event) {
                Event::Text(text) => {
                    wrote = true;
                    on_text(text);
                }
                Event::Done => answer = Some(Answer::default()),
                Event::CutShort => answer = Some(Answer { note: Some(CUT_SHORT.into()) }),
                Event::Declined => return Err(declined(at.name)),
                Event::Failed(error) => return Err(format!("{} stopped part way: {error}", at.name)),
                Event::Nothing => {}
            }
        }
    }
    match answer {
        Some(answer) if wrote || answer.note.is_some() => Ok(answer),
        Some(_) => Err(format!("{} sent an empty answer. Try again, or pick another model.", at.name)),
        // Some servers just close the connection when they are done.
        None if wrote => Ok(Answer { note: Some("The answer ended without saying it was finished, so it may be incomplete.".into()) }),
        None => Err(format!("{} did not send an answer.", at.name)),
    }
}

#[cfg(test)]
mod tests {
    use std::cell::RefCell;

    use tokio::{
        io::{AsyncReadExt, AsyncWriteExt},
        net::TcpListener,
    };

    use super::*;
    use crate::assistant::Turn;

    /// Answers one request with `reply`, in small pieces, and returns what was asked.
    async fn serve(reply: String) -> (Endpoint, tokio::task::JoinHandle<String>) {
        let listener = TcpListener::bind("127.0.0.1:0").await.unwrap();
        let base = format!("http://{}", listener.local_addr().unwrap());
        let asked = tokio::spawn(async move {
            let (mut socket, _) = listener.accept().await.unwrap();
            let mut request = vec![0; 65536];
            let mut size = 0;
            loop {
                size += socket.read(&mut request[size..]).await.unwrap();
                let text = String::from_utf8_lossy(&request[..size]).into_owned();
                let Some((head, body)) = text.split_once("\r\n\r\n") else { continue };
                let length = head.lines().find_map(|line| line.to_lowercase().strip_prefix("content-length: ")?.parse().ok());
                if body.len() >= length.unwrap_or(0) {
                    for piece in reply.as_bytes().chunks(7) {
                        socket.write_all(piece).await.unwrap();
                        socket.flush().await.unwrap();
                    }
                    return text;
                }
            }
        });
        (Endpoint { name: "Test", base, key: Some("test-key".into()), format: Format::Chat }, asked)
    }

    fn http(status: &str, body: &str) -> String {
        format!("HTTP/1.1 {status}\r\nconnection: close\r\ncontent-length: {}\r\n\r\n{body}", body.len())
    }

    fn question() -> Question {
        let turns = vec![Turn { role: Role::User, text: "Hint?".into() }];
        Question::new(Some("m".into()), "Two Sum", turns).unwrap()
    }

    async fn run(format: Format, reply: String) -> (Result<Answer, String>, String, String) {
        let (mut at, asked) = serve(reply).await;
        at.format = format;
        let text = RefCell::new(String::new());
        let result = ask(&at, question(), |piece| text.borrow_mut().push_str(piece)).await;
        (result, text.into_inner(), asked.await.unwrap())
    }

    #[tokio::test]
    async fn streams_a_chat_answer_with_split_letters() {
        let events = "data: {\"choices\":[{\"delta\":{\"content\":\"Naïve → \"}}]}\n\ndata: {\"choices\":[{\"delta\":{\"content\":\"map\"}}]}\n\ndata: {\"choices\":[{\"delta\":{},\"finish_reason\":\"stop\"}]}\n\ndata: [DONE]\n\n";
        let (result, text, asked) = run(Format::Chat, http("200 OK", events)).await;
        assert_eq!((result, text.as_str()), (Ok(Answer::default()), "Naïve → map"));
        assert!(asked.starts_with("POST /chat/completions") && asked.contains("Bearer test-key") && asked.contains("Two Sum"));
    }

    #[tokio::test]
    async fn streams_a_responses_answer_and_says_when_it_was_cut() {
        let events = "event: x\ndata: {\"type\":\"response.output_text.delta\",\"delta\":\"Hi\"}\n\ndata: {\"type\":\"response.incomplete\",\"response\":{\"error\":null,\"incomplete_details\":{\"reason\":\"max_output_tokens\"}}}\n\n";
        let (result, text, asked) = run(Format::Responses, http("200 OK", events)).await;
        assert_eq!((result.unwrap().note.as_deref(), text.as_str()), (Some(CUT_SHORT), "Hi"));
        assert!(asked.starts_with("POST /responses") && asked.contains("\"store\":false"));
    }

    #[tokio::test]
    async fn explains_errors() {
        let (result, ..) = run(Format::Chat, http("401 Unauthorized", r#"{"error":{"message":"bad key"}}"#)).await;
        assert!(result.unwrap_err().ends_with("Test said: bad key"));
        let (result, ..) = run(Format::Chat, http("400 Bad Request", r#"[{"error":{"message":"listed"}}]"#)).await;
        assert!(result.unwrap_err().ends_with("Test said: listed"));
        let (result, ..) = run(Format::Chat, http("200 OK", "data: {\"error\":{\"message\":\"overloaded\"}}\n\n")).await;
        assert_eq!(result.unwrap_err(), "Test stopped part way: overloaded");
        let (result, ..) = run(Format::Chat, http("302 Found", "")).await;
        assert!(result.is_err());
    }

    #[tokio::test]
    async fn lists_only_models_that_can_chat() {
        let list = r#"{"data":[{"id":"old","created":1},{"id":"models/new","created":9},{"id":"text-embedding-3","created":5},{"id":"nomic-embed-text:latest"},{"id":"dall-e-3"},{"id":"gpt-realtime"},{"id":"olive-7b"}]}"#;
        let (at, _asked) = serve(http("200 OK", list)).await;
        let ids: Vec<_> = models(&at).await.unwrap().into_iter().map(|model| model.id).collect();
        assert_eq!(ids, ["new", "old", "olive-7b"]);
    }
}
