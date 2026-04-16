from __future__ import annotations

from dataclasses import dataclass, field
import json
from pathlib import Path
from typing import Any


DEFAULT_ARTIFACT_PATHS = (
    "HANDOFF.md",
    "STATE.md",
    "PROJECT.md",
    "ROADMAP.md",
    "REQUIREMENTS.md",
    "SESSION-LOG.md",
)


@dataclass(frozen=True)
class RuntimeConfig:
    vault_root: Path
    active_phase_dir: str
    artifact_paths: tuple[str, ...]
    logs_dir: str
    external_side_effects_enabled: bool = False
    model_registry: dict[str, Any] = field(default_factory=lambda: default_model_registry())
    chat: dict[str, Any] = field(default_factory=dict)
    config_path: Path | None = None


def load_config(config_path: str | Path = "codex-brain-runtime.json") -> RuntimeConfig:
    path = Path(config_path)
    if path.exists():
        raw = json.loads(path.read_text(encoding="utf-8"))
        base_dir = path.parent
    else:
        raw = {}
        base_dir = Path.cwd()

    vault_root_value = raw.get("vault_root", ".")
    vault_root = Path(vault_root_value)
    if not vault_root.is_absolute():
        vault_root = base_dir / vault_root

    artifact_paths = raw.get("artifact_paths", DEFAULT_ARTIFACT_PATHS)
    return RuntimeConfig(
        vault_root=vault_root.resolve(),
        active_phase_dir=str(raw.get("active_phase_dir", "phases/phase-8-v0-runtime")),
        artifact_paths=tuple(str(item) for item in artifact_paths),
        logs_dir=str(raw.get("logs_dir", "05-system/logs")),
        model_registry=dict(raw.get("model_registry", default_model_registry())),
        chat=_chat_config(raw.get("chat", {})),
        external_side_effects_enabled=bool(raw.get("external_side_effects_enabled", False)),
        config_path=path.resolve() if path.exists() else None,
    )


def config_summary(config: RuntimeConfig) -> dict[str, Any]:
    return {
        "vault_root": str(config.vault_root),
        "active_phase_dir": config.active_phase_dir,
        "artifact_paths": list(config.artifact_paths),
        "logs_dir": config.logs_dir,
        "external_side_effects_enabled": config.external_side_effects_enabled,
        "model_registry_tiers": [route.get("tier") for route in config.model_registry.get("routes", [])],
        "chat": {
            "host": config.chat.get("host"),
            "port": config.chat.get("port"),
            "session_log_dir": config.chat.get("session_log_dir"),
            "public_name": config.chat.get("public_name"),
            "access_token_configured": bool(config.chat.get("access_token")),
        },
        "config_path": str(config.config_path) if config.config_path else None,
    }


def _chat_config(raw: dict[str, Any]) -> dict[str, Any]:
    import os

    host = os.environ.get("CODEX_BRAIN_CHAT_HOST", str(raw.get("host", "127.0.0.1")))
    port = int(os.environ.get("CODEX_BRAIN_CHAT_PORT", str(raw.get("port", 8765))))
    token = os.environ.get("CODEX_BRAIN_CHAT_TOKEN", str(raw.get("access_token", "local-dev-token")))
    return {
        "host": host,
        "port": port,
        "access_token": token,
        "session_log_dir": str(raw.get("session_log_dir", "05-system/logs")),
        "public_name": str(raw.get("public_name", "Codex Brain")),
    }


def default_model_registry() -> dict[str, Any]:
    return {
        "last_verified": None,
        "routes": [
            {
                "tier": "local-rules",
                "provider": "local-runtime",
                "model": "deterministic-rules",
                "availability": "available",
                "fallback_tier": None,
            },
            {
                "tier": "standard",
                "provider": "runtime-config-placeholder",
                "model": "standard-route-not-invoked",
                "availability": "configured",
                "fallback_tier": None,
            },
        ],
    }
