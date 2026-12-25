//! Anthropic, through its official Rust SDK.

use anthropic::{
    error::StreamError,
    types::{
        beta::messages::{BetaFallbacksParam, BetaMessageParam, BetaStopReason, MessageCreateParams},
        models::{ModelInfoLifecycle, ModelListParams},
    },
    CallError, Client, ClientBuilder,
};

use super::{declined, explain, providers::address, Answer, Model, Question, Role, CUT_SHORT, INSTRUCTIONS};

const NAME: &str = "Anthropic";
/// Room for long worked solutions. Models that allow less are left out of the list.
const MAX_TOKENS: i64 = 64_000;

fn client(key: &str) -> Result<Client, String> {
    // Not `from_env`: a variable on the computer must not change where the key goes.
    ClientBuilder::new()
        .api_key(key)
        .base_url(address("https://api.anthropic.com"))
        .build()
        .map_err(|_| "That does not look like an Anthropic key.".into())
}

fn call_error(error: CallError) -> String {
    match error {
        CallError::Api(error) => explain(NAME, error.status().as_u16(), error.message()),
        CallError::Timeout(_) => format!("{NAME} took too long to reply. Try again."),
        CallError::Connection(_) => format!("{NAME} could not be reached. Check your internet connection."),
        error => format!("{NAME} could not answer: {error}"),
    }
}

fn stream_error(error: StreamError) -> String {
    match error {
        StreamError::Event(error) => format!("{NAME} stopped part way: {}", error.message().unwrap_or("no reason given")),
        StreamError::Timeout(_) | StreamError::Connection(_) => format!("The connection to {NAME} was lost part way."),
        error => format!("{NAME} stopped part way: {error}"),
    }
}

pub async fn models(key: &str) -> Result<Vec<Model>, String> {
    let client = client(key)?;
    let mut pages = client.models().list(ModelListParams::new()).auto_pager();
    let mut found = Vec::new();
    while let Some(model) = pages.try_next().await.map_err(call_error)? {
        let fits = model.max_tokens.is_none_or(|most| most >= MAX_TOKENS);
        if fits && model.lifecycle != ModelInfoLifecycle::Retired {
            found.push(Model { id: model.id, name: model.display_name });
        }
    }
    Ok(found)
}

/// Models whose safety checks can decline a harmless question, and that let another Claude model
/// take over when that happens.
fn has_fallback(model: &str) -> bool {
    ["claude-fable-5-", "claude-opus-5", "claude-sonnet-5-"].iter().any(|start| model.starts_with(start))
}

pub async fn ask(key: &str, question: Question, send: impl Fn(&str)) -> Result<Answer, String> {
    let model = question.model.ok_or("Pick a model first.")?;
    let turns: Vec<_> = question
        .turns
        .into_iter()
        .map(|turn| match turn.role {
            Role::User => BetaMessageParam::user(turn.text),
            Role::Assistant => BetaMessageParam::assistant(turn.text),
        })
        .collect();
    let mut params = MessageCreateParams::new(model.as_str(), turns, MAX_TOKENS).system(INSTRUCTIONS);
    if has_fallback(&model) {
        params = params.add_beta("server-side-fallback-2026-07-01").fallbacks(BetaFallbacksParam::Default);
    }

    let client = client(key)?;
    let mut stream = client.beta().messages().create_stream(params).accumulate().await.map_err(call_error)?;
    while let Some(event) = stream.try_next().await.map_err(stream_error)? {
        if let Some(text) = event.text_delta() {
            send(text);
        }
    }
    let message = stream.final_message().await.map_err(stream_error)?;
    match message.stop_reason {
        Some(BetaStopReason::Refusal) => Err(declined("Claude")),
        Some(BetaStopReason::MaxTokens) => Ok(Answer { note: Some(CUT_SHORT.into()) }),
        _ => Ok(Answer::default()),
    }
}
