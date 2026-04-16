from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from .config import RuntimeConfig, config_summary
from .markdown import list_markdown, resolve_vault_path


@dataclass(frozen=True)
class ArtifactRecord:
    path: str
    exists: bool
    bytes: int | None
    modified_utc: str | None


def artifact_record(vault_root: Path, relative_path: str) -> ArtifactRecord:
    path = resolve_vault_path(vault_root, relative_path)
    if not path.exists():
        return ArtifactRecord(path=relative_path, exists=False, bytes=None, modified_utc=None)
    stat = path.stat()
    modified = datetime.fromtimestamp(stat.st_mtime, tz=timezone.utc).isoformat()
    return ArtifactRecord(path=relative_path, exists=True, bytes=stat.st_size, modified_utc=modified)


def relative_records(vault_root: Path, files: list[Path]) -> list[ArtifactRecord]:
    records: list[ArtifactRecord] = []
    for file_path in files:
        relative = file_path.resolve().relative_to(vault_root.resolve()).as_posix()
        records.append(artifact_record(vault_root, relative))
    return records


def build_context_manifest(config: RuntimeConfig) -> dict[str, Any]:
    vault_root = config.vault_root
    active_phase_files = list_markdown(vault_root, config.active_phase_dir)
    log_files = list_markdown(vault_root, config.logs_dir)

    return {
        "generated_by": "codex-brain-runtime",
        "config": config_summary(config),
        "external_side_effects_reachable": False,
        "root_artifacts": [record.__dict__ for record in map(lambda path: artifact_record(vault_root, path), config.artifact_paths)],
        "active_phase_artifacts": [record.__dict__ for record in relative_records(vault_root, active_phase_files)],
        "runtime_logs": [record.__dict__ for record in relative_records(vault_root, log_files)],
    }
