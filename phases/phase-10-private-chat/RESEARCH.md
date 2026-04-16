# Phase 10 Research

Status: completed
Phase: `Phase 10 - Private Chat Surface V0`

## P10-T1 Private Chat UI

The first chat UI lives under `runtime/codex_brain_runtime/static/`.

Files:

- `index.html`
- `styles.css`
- `app.js`

The UI is intentionally direct: message history, runtime status, message composer, and response details. It starts with the actual chat experience rather than a landing page.

## P10-T2 Runtime Request Loop

The server endpoint is `POST /api/chat`.

It calls `handle_chat_message()` in `chat_session.py`, which uses the Phase 9 runtime loop:

- `build_context_packet()`
- `choose_route()`
- `append_routing_log()`
- `build_response_shell()`

The browser receives trace ID, session log path, routing log path, selected route, artifact links, and confirmation prompts.

## P10-T3 Session Logging

Chat session logging is local markdown under `05-system/logs/`.

Each turn records:

- trace ID;
- request class;
- selected tier;
- reasoning effort;
- routing log path;
- artifact links;
- confirmation prompts;
- external side-effect status;
- user message.

Logs are operational evidence, not durable truth owners.

## P10-T4 VPS-Ready Configuration

The chat config lives in `codex-brain-runtime.json` under `chat`.

Configured fields:

- `host`
- `port`
- `access_token`
- `session_log_dir`
- `public_name`

Environment overrides:

- `CODEX_BRAIN_CHAT_HOST`
- `CODEX_BRAIN_CHAT_PORT`
- `CODEX_BRAIN_CHAT_TOKEN`

Default binding is local-only: `127.0.0.1:8765`.

## P10-T5 Private Access Guard

The HTTP server requires a token before serving:

- the main UI; or
- the chat API.

The token can be supplied as:

- `?token=...` for the browser entry point; or
- `X-Codex-Brain-Token` for API calls.

This is a minimum Phase 10 guard, not final production auth. Deployment hardening remains later work.

## P10 Finding

Codex Brain now has a local browser chat surface that can talk to the runtime, show response shell details, and leave local session/routing evidence without expanding side-effect authority.
