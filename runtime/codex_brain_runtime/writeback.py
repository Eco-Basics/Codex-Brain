from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
import difflib
from pathlib import Path

from .markdown import resolve_vault_path


@dataclass(frozen=True)
class WriteResult:
    path: str
    dry_run: bool
    changed: bool
    bytes_before: int
    bytes_after: int
    diff: str
    side_effect: str = "local-filesystem-only"


def _read_existing(path: Path) -> str:
    if path.exists():
        return path.read_text(encoding="utf-8")
    return ""


def _diff(relative_path: str, before: str, after: str) -> str:
    return "".join(
        difflib.unified_diff(
            before.splitlines(keepends=True),
            after.splitlines(keepends=True),
            fromfile=f"a/{relative_path}",
            tofile=f"b/{relative_path}",
        )
    )


def preview_or_write(vault_root: Path, relative_path: str, new_text: str, *, dry_run: bool = True) -> WriteResult:
    path = resolve_vault_path(vault_root, relative_path)
    before = _read_existing(path)
    changed = before != new_text
    diff = _diff(relative_path, before, new_text) if changed else ""

    if changed and not dry_run:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(new_text, encoding="utf-8")

    return WriteResult(
        path=relative_path,
        dry_run=dry_run,
        changed=changed,
        bytes_before=len(before.encode("utf-8")),
        bytes_after=len(new_text.encode("utf-8")),
        diff=diff,
    )


def append_correction(vault_root: Path, relative_path: str, message: str, *, dry_run: bool = True) -> WriteResult:
    path = resolve_vault_path(vault_root, relative_path)
    before = _read_existing(path)
    stamp = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
    separator = "" if before.endswith("\n") or not before else "\n"
    after = f"{before}{separator}\n## Correction - {stamp}\n\n{message.rstrip()}\n"
    return preview_or_write(vault_root, relative_path, after, dry_run=dry_run)
