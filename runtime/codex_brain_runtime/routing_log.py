from __future__ import annotations

from datetime import datetime, timezone

from .config import RuntimeConfig
from .context_packet import ContextPacket
from .markdown import resolve_vault_path
from .routing import ModelRoute


def append_routing_log(config: RuntimeConfig, packet: ContextPacket, route: ModelRoute) -> str:
    now = datetime.now(timezone.utc).replace(microsecond=0)
    log_name = f"{now.date().isoformat()} Routing Log.md"
    relative_path = f"{config.logs_dir}/{log_name}"
    path = resolve_vault_path(config.vault_root, relative_path)
    path.parent.mkdir(parents=True, exist_ok=True)

    entry = (
        f"\n## Route {now.isoformat()}\n\n"
        f"- packet_id: `{packet.packet_id}`\n"
        f"- task_class: `{route.task_class}`\n"
        f"- risk_level: `{route.risk_level}`\n"
        f"- ambiguity_level: `{route.ambiguity_level}`\n"
        f"- blast_radius: `{route.blast_radius}`\n"
        f"- capability_class: `{route.capability_class}`\n"
        f"- selected_tier: `{route.selected_tier}`\n"
        f"- reasoning_effort: `{route.reasoning_effort}`\n"
        f"- provider: `{route.provider}`\n"
        f"- model: `{route.model}`\n"
        f"- route_available: `{route.route_available}`\n"
        f"- routing_reason: {route.routing_reason}\n"
        f"- verification_gates: {', '.join(route.verification_gates)}\n"
        f"- external_side_effect: none\n"
    )

    if path.exists():
        before = path.read_text(encoding="utf-8")
        text = before.rstrip() + "\n" + entry
    else:
        text = f"# Routing Log - {now.date().isoformat()}\n\nStatus: active\n" + entry
    path.write_text(text, encoding="utf-8")
    return relative_path
