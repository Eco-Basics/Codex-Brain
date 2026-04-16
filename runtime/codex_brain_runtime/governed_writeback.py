from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
import re
from typing import Any

from .action_audit import ActionAuditEntry, append_action_audit, new_action_id
from .capabilities import require_active_capability
from .config import RuntimeConfig
from .markdown import resolve_vault_path
from .writeback import WriteResult, preview_or_write


@dataclass(frozen=True)
class GovernedWriteResult:
    outcome: str
    action_id: str
    target_path: str
    capability_id: str
    audit_log: str
    write_result: dict[str, Any] | None
    proposal_path: str | None
    snapshot_path: str | None
    reason: str

    def as_dict(self) -> dict[str, Any]:
        return {
            "outcome": self.outcome,
            "action_id": self.action_id,
            "target_path": self.target_path,
            "capability_id": self.capability_id,
            "audit_log": self.audit_log,
            "write_result": self.write_result,
            "proposal_path": self.proposal_path,
            "snapshot_path": self.snapshot_path,
            "reason": self.reason,
        }


def governed_markdown_write(
    config: RuntimeConfig,
    relative_path: str,
    new_text: str,
    *,
    trigger: str,
    approval_basis: str = "explicit user request",
    risk_level: str = "low",
    owner_clear: bool = True,
    confirmed: bool = False,
    apply: bool = False,
) -> GovernedWriteResult:
    capability_id = "local-markdown-writeback"
    capability = require_active_capability(config.vault_root, capability_id)
    action_id = new_action_id("write")
    target = resolve_vault_path(config.vault_root, relative_path)
    guard_checks = [
        "capability_record_active",
        "path_inside_vault",
        "external_side_effect_none",
    ]

    requires_confirmation = _requires_confirmation(relative_path, risk_level, owner_clear)
    if requires_confirmation and not confirmed:
        proposal_path = _write_proposal(config, action_id, relative_path, new_text, trigger, risk_level)
        audit_log = append_action_audit(
            config,
            ActionAuditEntry(
                action_id=action_id,
                trigger=trigger,
                capability_id=capability.capability_id,
                approval_basis=approval_basis,
                target_path=relative_path,
                guard_checks=tuple(guard_checks + ["confirmation_required"]),
                intended_mutation="local markdown write",
                execution_result="blocked_for_proposal",
                verification="target file not mutated",
                rollback_or_correction="proposal can be accepted, edited, or rejected",
                artifacts_read=(capability.path,),
                proposal_path=proposal_path,
            ),
        )
        return GovernedWriteResult(
            outcome="proposal_created",
            action_id=action_id,
            target_path=relative_path,
            capability_id=capability_id,
            audit_log=audit_log,
            write_result=None,
            proposal_path=proposal_path,
            snapshot_path=None,
            reason="confirmation required before durable mutation",
        )

    snapshot_path = _snapshot(config, target, relative_path, action_id) if apply and target.exists() else None
    write_result = preview_or_write(config.vault_root, relative_path, new_text, dry_run=not apply)
    audit_log = append_action_audit(
        config,
        ActionAuditEntry(
            action_id=action_id,
            trigger=trigger,
            capability_id=capability.capability_id,
            approval_basis=approval_basis if confirmed or not requires_confirmation else "missing confirmation",
            target_path=relative_path,
            guard_checks=tuple(guard_checks + (["confirmation_present"] if confirmed else ["direct_write_allowed"])),
            intended_mutation="local markdown write",
            execution_result="applied" if apply else "dry_run",
            verification=_verification(write_result, apply),
            rollback_or_correction=snapshot_path or "dry-run only; no rollback needed",
            artifacts_read=(capability.path,),
            snapshot_path=snapshot_path,
        ),
    )
    return GovernedWriteResult(
        outcome="applied" if apply else "dry_run",
        action_id=action_id,
        target_path=relative_path,
        capability_id=capability_id,
        audit_log=audit_log,
        write_result=write_result.__dict__,
        proposal_path=None,
        snapshot_path=snapshot_path,
        reason="write applied" if apply else "dry-run preview only",
    )


def _requires_confirmation(relative_path: str, risk_level: str, owner_clear: bool) -> bool:
    if not owner_clear:
        return True
    if risk_level in {"high", "critical"}:
        return True
    policy_paths = ("ROADMAP.md", "REQUIREMENTS.md", "PROJECT.md", "HANDOFF.md", "STATE.md")
    if relative_path in policy_paths and risk_level != "low":
        return True
    if relative_path.startswith("05-system/capabilities/"):
        return True
    return False


def _write_proposal(config: RuntimeConfig, action_id: str, relative_path: str, new_text: str, trigger: str, risk_level: str) -> str:
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    proposal_name = f"proposal-{stamp}-{_slug(relative_path)}.md"
    relative_proposal = f"05-system/proposals/{proposal_name}"
    path = resolve_vault_path(config.vault_root, relative_proposal)
    path.parent.mkdir(parents=True, exist_ok=True)
    body = (
        "---\n"
        "type: proposal\n"
        "status: pending-confirmation\n"
        f"action_id: {action_id}\n"
        "---\n"
        f"# Proposed Write - {relative_path}\n\n"
        f"- Trigger: {trigger}\n"
        f"- Target: `{relative_path}`\n"
        f"- Risk level: `{risk_level}`\n"
        "- Reason: confirmation required before durable mutation\n\n"
        "## Proposed Content\n\n"
        "```markdown\n"
        f"{new_text.rstrip()}\n"
        "```\n"
    )
    path.write_text(body, encoding="utf-8")
    return relative_proposal


def _snapshot(config: RuntimeConfig, target: Path, relative_path: str, action_id: str) -> str:
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    relative_snapshot = f"05-system/snapshots/{stamp}-{action_id}-{_slug(relative_path)}.md"
    snapshot = resolve_vault_path(config.vault_root, relative_snapshot)
    snapshot.parent.mkdir(parents=True, exist_ok=True)
    snapshot.write_text(target.read_text(encoding="utf-8"), encoding="utf-8")
    return relative_snapshot


def _verification(write_result: WriteResult, apply: bool) -> str:
    if apply:
        return f"local file write completed; changed={write_result.changed}"
    return f"dry-run diff generated; changed={write_result.changed}; target file not mutated"


def _slug(value: str) -> str:
    return re.sub(r"[^A-Za-z0-9._-]+", "-", value).strip("-")[:80] or "target"
