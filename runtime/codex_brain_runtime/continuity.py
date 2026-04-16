from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from .markdown import resolve_vault_path


REQUIRED_PHASE_FILES = ("CONTEXT.md", "RESEARCH.md", "PLAN.md", "UPGRADES.md", "VERIFICATION.md", "SUMMARY.md")


@dataclass(frozen=True)
class ContinuityCheckResult:
    ok: bool
    expected_phase: str
    expected_task: str
    checks: tuple[str, ...]
    failures: tuple[str, ...]

    def as_dict(self) -> dict[str, object]:
        return {
            "ok": self.ok,
            "expected_phase": self.expected_phase,
            "expected_task": self.expected_task,
            "checks": list(self.checks),
            "failures": list(self.failures),
        }


def check_continuity(vault_root: Path, expected_phase: str, expected_task: str, phase_dir: str) -> ContinuityCheckResult:
    checks: list[str] = []
    failures: list[str] = []

    for control_file in ("STATE.md", "HANDOFF.md"):
        path = resolve_vault_path(vault_root, control_file)
        text = path.read_text(encoding="utf-8") if path.exists() else ""
        if expected_phase in text:
            checks.append(f"{control_file} contains expected phase")
        else:
            failures.append(f"{control_file} missing expected phase `{expected_phase}`")
        if expected_task in text:
            checks.append(f"{control_file} contains expected task")
        else:
            failures.append(f"{control_file} missing expected task `{expected_task}`")

    for filename in REQUIRED_PHASE_FILES:
        relative = f"{phase_dir}/{filename}"
        path = resolve_vault_path(vault_root, relative)
        if path.exists():
            checks.append(f"{relative} exists")
        else:
            failures.append(f"{relative} missing")

    log_dir = resolve_vault_path(vault_root, "05-system/logs")
    if log_dir.exists() and list(log_dir.glob("*.md")):
        checks.append("runtime logs exist")
    else:
        failures.append("runtime logs missing")

    return ContinuityCheckResult(
        ok=not failures,
        expected_phase=expected_phase,
        expected_task=expected_task,
        checks=tuple(checks),
        failures=tuple(failures),
    )
