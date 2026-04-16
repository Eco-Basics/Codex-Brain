from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from .markdown import list_markdown, read_markdown, resolve_vault_path


CAPABILITY_DIR = "05-system/capabilities"


@dataclass(frozen=True)
class CapabilityRecord:
    capability_id: str
    path: str
    status: str
    title: str

    @property
    def active(self) -> bool:
        return self.status == "active"

    def as_dict(self) -> dict[str, str | bool]:
        return {
            "capability_id": self.capability_id,
            "path": self.path,
            "status": self.status,
            "title": self.title,
            "active": self.active,
        }


def list_capabilities(vault_root: Path, capability_dir: str = CAPABILITY_DIR) -> list[CapabilityRecord]:
    root = vault_root.resolve()
    records: list[CapabilityRecord] = []
    for path in list_markdown(root, capability_dir):
        relative = path.resolve().relative_to(root).as_posix()
        document = read_markdown(root, relative)
        records.append(
            CapabilityRecord(
                capability_id=_frontmatter_value(document.frontmatter, "capability_id") or path.stem,
                path=relative,
                status=_frontmatter_value(document.frontmatter, "status") or "unknown",
                title=_title(document.body, path.stem),
            )
        )
    return sorted(records, key=lambda record: record.capability_id)


def get_capability(vault_root: Path, capability_id: str, capability_dir: str = CAPABILITY_DIR) -> CapabilityRecord | None:
    for record in list_capabilities(vault_root, capability_dir):
        if record.capability_id == capability_id:
            return record
    return None


def require_active_capability(vault_root: Path, capability_id: str, capability_dir: str = CAPABILITY_DIR) -> CapabilityRecord:
    record = get_capability(vault_root, capability_id, capability_dir)
    if record is None:
        raise PermissionError(f"missing capability record: {capability_id}")
    if not record.active:
        raise PermissionError(f"capability is not active: {capability_id}")
    resolve_vault_path(vault_root, record.path)
    return record


def _frontmatter_value(frontmatter: str, key: str) -> str | None:
    prefix = f"{key}:"
    for line in frontmatter.splitlines():
        if line.startswith(prefix):
            return line[len(prefix) :].strip().strip('"')
    return None


def _title(body: str, fallback: str) -> str:
    for line in body.splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return fallback
