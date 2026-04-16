from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
import secrets
from typing import Any

from .config import RuntimeConfig
from .markdown import resolve_vault_path


@dataclass(frozen=True)
class ActionAuditEntry:
    action_id: str
    trigger: str
    capability_id: str
    approval_basis: str
    target_path: str
    guard_checks: tuple[str, ...]
    intended_mutation: str
    execution_result: str
    verification: str
    rollback_or_correction: str
    external_side_effect: str = "none"
    artifacts_read: tuple[str, ...] = field(default_factory=tuple)
    proposal_path: str | None = None
    snapshot_path: str | None = None

    def as_dict(self) -> dict[str, Any]:
        return {
            "action_id": self.action_id,
            "trigger": self.trigger,
            "capability_id": self.capability_id,
            "approval_basis": self.approval_basis,
            "target_path": self.target_path,
            "guard_checks": list(self.guard_checks),
            "intended_mutation": self.intended_mutation,
            "execution_result": self.execution_result,
            "verification": self.verification,
            "rollback_or_correction": self.rollback_or_correction,
            "external_side_effect": self.external_side_effect,
            "artifacts_read": list(self.artifacts_read),
            "proposal_path": self.proposal_path,
            "snapshot_path": self.snapshot_path,
        }


def new_action_id(prefix: str = "action") -> str:
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    return f"{prefix}-{stamp}-{secrets.token_hex(3)}"


def append_action_audit(config: RuntimeConfig, entry: ActionAuditEntry) -> str:
    now = datetime.now(timezone.utc).replace(microsecond=0)
    relative_path = f"{config.logs_dir}/{now.date().isoformat()} Action Audit.md"
    path = resolve_vault_path(config.vault_root, relative_path)
    path.parent.mkdir(parents=True, exist_ok=True)

    text_entry = (
        f"\n## Action {entry.action_id}\n\n"
        f"- timestamp: `{now.isoformat()}`\n"
        f"- trigger: {entry.trigger}\n"
        f"- capability_id: `{entry.capability_id}`\n"
        f"- approval_basis: {entry.approval_basis}\n"
        f"- target_path: `{entry.target_path}`\n"
        f"- guard_checks: {', '.join(entry.guard_checks)}\n"
        f"- intended_mutation: {entry.intended_mutation}\n"
        f"- execution_result: {entry.execution_result}\n"
        f"- verification: {entry.verification}\n"
        f"- rollback_or_correction: {entry.rollback_or_correction}\n"
        f"- proposal_path: `{entry.proposal_path or 'none'}`\n"
        f"- snapshot_path: `{entry.snapshot_path or 'none'}`\n"
        f"- external_side_effect: {entry.external_side_effect}\n"
        f"- artifacts_read: {', '.join(entry.artifacts_read) or 'none'}\n"
    )

    if path.exists():
        text = path.read_text(encoding="utf-8").rstrip() + "\n" + text_entry
    else:
        text = f"# Action Audit - {now.date().isoformat()}\n\nStatus: active\n" + text_entry
    path.write_text(text, encoding="utf-8")
    return relative_path
