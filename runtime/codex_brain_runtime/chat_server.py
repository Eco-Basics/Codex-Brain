from __future__ import annotations

from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path
from typing import Any
from urllib.parse import parse_qs, urlparse

from .chat_session import handle_chat_message
from .config import RuntimeConfig, load_config
from .governed_writeback import governed_markdown_write
from .ingestion import (
    ingest_direct_text,
    ingest_markdown_file,
    ingest_url_source_stub,
    normalization_proposal,
)
from .operating import (
    end_of_day_review,
    priority_review,
    reminder_review,
    start_of_day_sync,
    task_plan_update_proposal,
)
from .phase14 import (
    deployment_readiness,
    github_draft_only_pilot,
    github_read_triage,
    refresh_provider_registry,
)


STATIC_DIR = Path(__file__).parent / "static"


class ChatServer(ThreadingHTTPServer):
    def __init__(self, server_address: tuple[str, int], handler_class: type[BaseHTTPRequestHandler], config: RuntimeConfig):
        super().__init__(server_address, handler_class)
        self.config = config


class ChatHandler(BaseHTTPRequestHandler):
    server: ChatServer

    def do_GET(self) -> None:
        parsed = urlparse(self.path)
        if parsed.path in {"/", "/index.html"}:
            if not self._authorized(parsed):
                self._send_text(HTTPStatus.UNAUTHORIZED, "Unauthorized. Add ?token=... or send X-Codex-Brain-Token.")
                return
            self._send_file(STATIC_DIR / "index.html", "text/html; charset=utf-8")
            return
        if parsed.path == "/styles.css":
            self._send_file(STATIC_DIR / "styles.css", "text/css; charset=utf-8")
            return
        if parsed.path == "/app.js":
            self._send_file(STATIC_DIR / "app.js", "application/javascript; charset=utf-8")
            return
        if parsed.path == "/health":
            self._send_json(
                HTTPStatus.OK,
                {
                    "ok": True,
                    "private_access_required": True,
                    "external_side_effects_reachable": False,
                    "public_name": self.server.config.chat.get("public_name", "Codex Brain"),
                },
            )
            return
        self._send_text(HTTPStatus.NOT_FOUND, "Not found.")

    def do_POST(self) -> None:
        parsed = urlparse(self.path)
        if parsed.path not in {"/api/chat", "/api/writeback", "/api/operating", "/api/ingest", "/api/phase14"}:
            self._send_text(HTTPStatus.NOT_FOUND, "Not found.")
            return
        if not self._authorized(parsed):
            self._send_json(HTTPStatus.UNAUTHORIZED, {"error": "unauthorized"})
            return

        try:
            payload = self._read_json()
            if parsed.path == "/api/writeback":
                self._handle_writeback(payload)
                return
            if parsed.path == "/api/operating":
                self._handle_operating(payload)
                return
            if parsed.path == "/api/ingest":
                self._handle_ingest(payload)
                return
            if parsed.path == "/api/phase14":
                self._handle_phase14(payload)
                return
            message = str(payload.get("message", "")).strip()
            if not message:
                self._send_json(HTTPStatus.BAD_REQUEST, {"error": "message is required"})
                return
            turn = handle_chat_message(self.server.config, message, log_route=True)
            self._send_json(
                HTTPStatus.OK,
                {
                    "trace_id": turn.trace_id,
                    "session_log": turn.session_log,
                    "response": turn.response,
                },
            )
        except json.JSONDecodeError:
            self._send_json(HTTPStatus.BAD_REQUEST, {"error": "invalid json"})
        except ValueError as error:
            self._send_json(HTTPStatus.BAD_REQUEST, {"error": str(error)})

    def _handle_writeback(self, payload: dict[str, Any]) -> None:
        target_path = str(payload.get("path", "")).strip()
        text = str(payload.get("text", ""))
        if not target_path:
            self._send_json(HTTPStatus.BAD_REQUEST, {"error": "path is required"})
            return
        result = governed_markdown_write(
            self.server.config,
            target_path,
            text,
            trigger=str(payload.get("trigger", "chat writeback request")),
            approval_basis=str(payload.get("approval_basis", "chat request")),
            risk_level=str(payload.get("risk", "low")),
            owner_clear=bool(payload.get("owner_clear", True)),
            confirmed=bool(payload.get("confirmed", False)),
            apply=bool(payload.get("apply", False)),
        )
        self._send_json(HTTPStatus.OK, result.as_dict())

    def _handle_operating(self, payload: dict[str, Any]) -> None:
        workflow = str(payload.get("workflow", "")).strip()
        if workflow == "start-day":
            result = start_of_day_sync(self.server.config)
        elif workflow == "priority-review":
            result = priority_review(self.server.config, proposed_refresh=payload.get("proposed_refresh"))
        elif workflow == "reminder-review":
            result = reminder_review(self.server.config)
        elif workflow == "task-plan-proposal":
            result = task_plan_update_proposal(
                self.server.config,
                str(payload.get("target_path", "")).strip(),
                str(payload.get("proposed_update", "")),
                reason=str(payload.get("reason", "chat operating proposal")),
            )
        elif workflow == "end-day":
            result = end_of_day_review(self.server.config)
        else:
            self._send_json(HTTPStatus.BAD_REQUEST, {"error": "unknown workflow"})
            return
        self._send_json(HTTPStatus.OK, result.as_dict())

    def _handle_ingest(self, payload: dict[str, Any]) -> None:
        workflow = str(payload.get("workflow", "")).strip()
        if workflow == "text":
            result = ingest_direct_text(
                self.server.config,
                str(payload.get("text", "")),
                title=payload.get("title"),
                route=str(payload.get("route", "capture")),
                review_reason=payload.get("review_reason"),
                classification_candidates=tuple(payload.get("classification_candidates", ()) or ()),
            )
        elif workflow == "markdown-file":
            result = ingest_markdown_file(
                self.server.config,
                str(payload.get("file_path", "")),
                title=payload.get("title"),
                classification=payload.get("classification"),
                source_kind=str(payload.get("source_kind", "imported-markdown")),
                source_ref=payload.get("source_ref"),
                review_reason=payload.get("review_reason"),
            )
        elif workflow == "url-source":
            result = ingest_url_source_stub(
                self.server.config,
                str(payload.get("markdown", "")),
                source_ref=str(payload.get("source_ref", "")),
                title=payload.get("title"),
                source_scope=str(payload.get("source_scope", "already-converted markdown or Web Clipper output")),
            )
        elif workflow == "normalize-proposal":
            result = normalization_proposal(
                self.server.config,
                str(payload.get("source_path", "")),
                str(payload.get("proposed_update", "")),
                destination_type=str(payload.get("destination_type", "")),
                reason=str(payload.get("reason", "post-ingestion normalization proposal")),
            )
        else:
            self._send_json(HTTPStatus.BAD_REQUEST, {"error": "unknown workflow"})
            return
        self._send_json(HTTPStatus.OK, result.as_dict())

    def _handle_phase14(self, payload: dict[str, Any]) -> None:
        workflow = str(payload.get("workflow", "")).strip()
        if workflow == "deployment-readiness":
            result = deployment_readiness(self.server.config)
        elif workflow == "provider-refresh":
            result = refresh_provider_registry(self.server.config, apply=bool(payload.get("apply", False)))
        elif workflow == "github-triage":
            result = github_read_triage(
                self.server.config,
                repo=str(payload.get("repo", "")),
                repo_metadata=dict(payload.get("repo_metadata", {}) or {}),
                issues=list(payload.get("issues", []) or []),
                prs=list(payload.get("prs", []) or []),
            )
        elif workflow == "github-draft":
            result = github_draft_only_pilot(
                self.server.config,
                target=str(payload.get("target", "")),
                evidence_path=str(payload.get("evidence_path", "")),
                draft_text=str(payload.get("draft", "")),
            )
        else:
            self._send_json(HTTPStatus.BAD_REQUEST, {"error": "unknown workflow"})
            return
        self._send_json(HTTPStatus.OK, result.as_dict())

    def log_message(self, format: str, *args: Any) -> None:
        return

    def _authorized(self, parsed: Any) -> bool:
        expected = str(self.server.config.chat.get("access_token", ""))
        if not expected:
            return False
        query_token = parse_qs(parsed.query).get("token", [None])[0]
        header_token = self.headers.get("X-Codex-Brain-Token")
        return query_token == expected or header_token == expected

    def _read_json(self) -> dict[str, Any]:
        length = int(self.headers.get("Content-Length", "0"))
        raw = self.rfile.read(length)
        return json.loads(raw.decode("utf-8"))

    def _send_file(self, path: Path, content_type: str) -> None:
        data = path.read_bytes()
        self.send_response(HTTPStatus.OK)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(data)

    def _send_json(self, status: HTTPStatus, payload: dict[str, Any]) -> None:
        data = json.dumps(payload, indent=2, sort_keys=True).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(data)

    def _send_text(self, status: HTTPStatus, text: str) -> None:
        data = text.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(data)


def run_server(config_path: str = "codex-brain-runtime.json") -> None:
    config = load_config(config_path)
    host = str(config.chat.get("host", "127.0.0.1"))
    port = int(config.chat.get("port", 8765))
    server = ChatServer((host, port), ChatHandler, config)
    print(f"Codex Brain chat listening on http://{host}:{port}/", flush=True)
    server.serve_forever()
