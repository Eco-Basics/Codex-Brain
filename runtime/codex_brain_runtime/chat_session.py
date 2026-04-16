from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
import secrets
from typing import Any

from .config import RuntimeConfig
from .context_packet import build_context_packet
from .markdown import resolve_vault_path
from .response import build_response_shell
from .routing import choose_route
from .routing_log import append_routing_log


@dataclass(frozen=True)
class ChatTurn:
    trace_id: str
    user_message: str
    response: dict[str, Any]
    session_log: str


def handle_chat_message(config: RuntimeConfig, message: str, *, log_route: bool = True) -> ChatTurn:
    trace_id = "chat-" + datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ") + "-" + secrets.token_hex(3)
    packet = build_context_packet(config, message)
    route = choose_route(config, packet)
    routing_log = append_routing_log(config, packet, route) if log_route else None
    response = build_response_shell(packet, route, log_path=routing_log)
    response["trace_id"] = trace_id
    session_log = append_chat_session_log(config, trace_id, message, response)
    return ChatTurn(trace_id=trace_id, user_message=message, response=response, session_log=session_log)


def append_chat_session_log(config: RuntimeConfig, trace_id: str, message: str, response: dict[str, Any]) -> str:
    now = datetime.now(timezone.utc).replace(microsecond=0)
    log_dir = str(config.chat.get("session_log_dir", config.logs_dir))
    relative_path = f"{log_dir}/{now.date().isoformat()} Chat Session Log.md"
    path = resolve_vault_path(config.vault_root, relative_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    artifact_links = ", ".join(str(item) for item in response.get("artifact_links", [])) or "none"
    confirmation_prompts = "; ".join(str(item) for item in response.get("confirmation_prompts", [])) or "none"

    entry = (
        f"\n## Turn {now.isoformat()}\n\n"
        f"- trace_id: `{trace_id}`\n"
        f"- request_class: `{response.get('request_class')}`\n"
        f"- selected_tier: `{response.get('selected_route', {}).get('selected_tier')}`\n"
        f"- reasoning_effort: `{response.get('selected_route', {}).get('reasoning_effort')}`\n"
        f"- routing_log: `{response.get('routing_log')}`\n"
        f"- artifact_links: {artifact_links}\n"
        f"- confirmation_prompts: {confirmation_prompts}\n"
        f"- external_side_effect: none\n"
        f"- user_message: {message}\n"
    )

    if path.exists():
        text = path.read_text(encoding="utf-8").rstrip() + "\n" + entry
    else:
        text = f"# Chat Session Log - {now.date().isoformat()}\n\nStatus: active\n" + entry
    path.write_text(text, encoding="utf-8")
    return relative_path
