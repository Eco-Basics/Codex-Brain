from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Any

from .classification import RequestClassification, classify_request
from .config import RuntimeConfig
from .discovery import build_context_manifest


@dataclass(frozen=True)
class ContextPacket:
    packet_id: str
    request: dict[str, Any]
    classification: dict[str, Any]
    runtime_contract: dict[str, Any]
    active_artifacts: list[dict[str, Any]]
    owners: list[dict[str, str]]
    evidence: list[dict[str, str]]
    omissions: list[str]

    def as_dict(self) -> dict[str, Any]:
        return {
            "packet_id": self.packet_id,
            "request": self.request,
            "classification": self.classification,
            "runtime_contract": self.runtime_contract,
            "active_artifacts": self.active_artifacts,
            "owners": self.owners,
            "evidence": self.evidence,
            "omissions": self.omissions,
        }


def build_context_packet(config: RuntimeConfig, request_text: str) -> ContextPacket:
    classification = classify_request(request_text)
    manifest = build_context_manifest(config)
    generated_at = datetime.now(timezone.utc).replace(microsecond=0).isoformat()
    packet_id = "packet-" + generated_at.replace(":", "").replace("+", "Z").replace("-", "")

    active_artifacts = _select_active_artifacts(manifest, classification)
    owners = _owners_for(classification)
    evidence = _evidence_for(manifest, active_artifacts)
    omissions = _omissions_for(classification)

    return ContextPacket(
        packet_id=packet_id,
        request={
            "text": request_text,
            "received_utc": generated_at,
        },
        classification=classification.as_dict(),
        runtime_contract={
            "durable_truth_source": "markdown_artifacts",
            "external_side_effects_reachable": False,
            "chat_transcript_is_not_durable_truth": True,
            "model_names_are_runtime_config_not_policy": True,
            "phase": config.active_phase_dir,
        },
        active_artifacts=active_artifacts,
        owners=owners,
        evidence=evidence,
        omissions=omissions,
    )


def _select_active_artifacts(manifest: dict[str, Any], classification: RequestClassification) -> list[dict[str, Any]]:
    root_records = manifest.get("root_artifacts", [])
    phase_records = manifest.get("active_phase_artifacts", [])
    log_records = manifest.get("runtime_logs", [])

    selected: list[dict[str, Any]] = []
    selected.extend(_records_named(root_records, {"HANDOFF.md", "STATE.md", "ROADMAP.md", "REQUIREMENTS.md"}))

    if classification.request_class in {"runtime_admin", "decision_support"}:
        selected.extend(phase_records)
        selected.extend(log_records[-3:])
    elif classification.request_class in {"daily_sync", "priority_review", "task_update"}:
        selected.extend(_records_named(root_records, {"STATE.md", "SESSION-LOG.md"}))
        selected.extend(log_records[-2:])
    elif classification.request_class == "capture":
        selected.extend(_records_named(root_records, {"REQUIREMENTS.md"}))

    return _dedupe_records(selected)


def _records_named(records: list[dict[str, Any]], names: set[str]) -> list[dict[str, Any]]:
    return [record for record in records if record.get("path") in names]


def _dedupe_records(records: list[dict[str, Any]]) -> list[dict[str, Any]]:
    seen: set[str] = set()
    deduped: list[dict[str, Any]] = []
    for record in records:
        path = str(record.get("path"))
        if path not in seen:
            seen.add(path)
            deduped.append(record)
    return deduped


def _owners_for(classification: RequestClassification) -> list[dict[str, str]]:
    common = [{"owner": "runtime_contract", "path": "phases/phase-5-runtime/SUMMARY.md"}]
    by_class = {
        "capture": [{"owner": "capture_rules", "path": "phases/phase-3-ingestion/SUMMARY.md"}],
        "daily_sync": [{"owner": "daily_operating_rules", "path": "phases/phase-4-daily-sync/SUMMARY.md"}],
        "priority_review": [{"owner": "active_priorities_rules", "path": "phases/phase-4-daily-sync/SUMMARY.md"}],
        "task_update": [{"owner": "task_state_rules", "path": "phases/phase-4-daily-sync/SUMMARY.md"}],
        "decision_support": [{"owner": "decision_rules", "path": "phases/phase-2-knowledge-model/SUMMARY.md"}],
        "runtime_admin": [{"owner": "current_state", "path": "STATE.md"}],
        "general_conversation": [{"owner": "project_context", "path": "PROJECT.md"}],
    }
    return common + by_class.get(classification.request_class, [])


def _evidence_for(manifest: dict[str, Any], active_artifacts: list[dict[str, Any]]) -> list[dict[str, str]]:
    return [
        {
            "kind": "manifest",
            "path": "codex-brain-runtime.json",
            "detail": f"{len(active_artifacts)} active artifact records selected from bounded manifest",
        },
        {
            "kind": "side_effect_boundary",
            "path": "codex-brain-runtime.json",
            "detail": f"external_side_effects_reachable={manifest.get('external_side_effects_reachable')}",
        },
    ]


def _omissions_for(classification: RequestClassification) -> list[str]:
    omissions = [
        "full artifact bodies omitted from Phase 9 packet",
        "no model provider was called",
        "external side-effect capabilities omitted",
    ]
    if classification.request_class in {"daily_sync", "priority_review", "task_update"}:
        omissions.append("individual task, daily, and priority owner discovery is deferred to later workflow phases")
    return omissions
