from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date, datetime, timezone
from pathlib import Path
import re
from typing import Any

from .config import RuntimeConfig
from .governed_writeback import GovernedWriteResult, governed_markdown_write
from .markdown import list_markdown, read_markdown, resolve_vault_path


DAILY_DIR = "04-operating/daily"
PLANS_DIR = "04-operating/plans"
TASKS_DIR = "04-operating/tasks"
INDEX_DIR = "05-system/indexes"
PROPOSAL_DIR = "05-system/proposals"


@dataclass(frozen=True)
class OperatingWorkflowResult:
    workflow: str
    message: str
    owner_links: tuple[str, ...]
    reminders: tuple[dict[str, str], ...] = field(default_factory=tuple)
    writes: tuple[dict[str, Any], ...] = field(default_factory=tuple)
    proposals: tuple[str, ...] = field(default_factory=tuple)
    omissions: tuple[str, ...] = field(default_factory=tuple)

    def as_dict(self) -> dict[str, Any]:
        return {
            "workflow": self.workflow,
            "message": self.message,
            "owner_links": list(self.owner_links),
            "reminders": list(self.reminders),
            "writes": list(self.writes),
            "proposals": list(self.proposals),
            "omissions": list(self.omissions),
        }


def start_of_day_sync(config: RuntimeConfig, day: date | None = None, *, apply: bool = True) -> OperatingWorkflowResult:
    current_day = day or datetime.now(timezone.utc).date()
    daily_path = f"{DAILY_DIR}/{current_day.isoformat()}.md"
    active_path = f"{INDEX_DIR}/Active Priorities.md"
    schedule_path = f"{INDEX_DIR}/Schedule Outlook.md"

    writes = [
        _ensure_file(config, daily_path, _daily_template(current_day), "start-of-day daily note", apply=apply),
        _ensure_file(config, active_path, _active_priorities_template(), "start-of-day active priorities", apply=apply),
        _ensure_file(config, schedule_path, _schedule_outlook_template(), "start-of-day schedule outlook", apply=apply),
    ]
    reminders = tuple(_scan_reminders(config)[:3])
    owner_links = (daily_path, active_path, schedule_path) + tuple(item["path"] for item in reminders)

    return OperatingWorkflowResult(
        workflow="start_of_day_sync",
        message="Start-of-day sync prepared daily note, active priorities, schedule outlook, and reminder candidates.",
        owner_links=_dedupe(owner_links),
        reminders=reminders,
        writes=tuple(write.as_dict() for write in writes if write is not None),
        omissions=(
            "external calendar read/write omitted",
            "external notifications omitted",
            "durable task or project truth changes omitted unless routed through governed writeback",
        ),
    )


def priority_review(config: RuntimeConfig, *, proposed_refresh: str | None = None) -> OperatingWorkflowResult:
    active_path = f"{INDEX_DIR}/Active Priorities.md"
    existing = _read_optional(config, active_path)
    writes: list[dict[str, Any]] = []
    proposals: list[str] = []
    if existing is None:
        result = _ensure_file(config, active_path, _active_priorities_template(), "priority review active priorities", apply=True)
        if result:
            writes.append(result.as_dict())
            existing = _active_priorities_template()

    if proposed_refresh is not None:
        proposal = _write_operating_proposal(
            config,
            "Active Priorities Refresh",
            active_path,
            proposed_refresh,
            "priority visibility update proposal; owner truth remains in linked task/plan/project notes",
        )
        proposals.append(proposal)

    sections = _extract_sections(existing or "", ("Now", "Next", "Waiting Or Blocked", "Proposed Priority Changes"))
    return OperatingWorkflowResult(
        workflow="priority_review",
        message="Priority review loaded Active Priorities and kept visibility separate from owner truth changes.",
        owner_links=(active_path,),
        writes=tuple(writes),
        proposals=tuple(proposals),
        omissions=tuple(f"{name}: {value}" for name, value in sections.items() if value),
    )


def reminder_review(config: RuntimeConfig, *, limit: int = 3) -> OperatingWorkflowResult:
    reminders = tuple(_scan_reminders(config)[:limit])
    return OperatingWorkflowResult(
        workflow="reminder_review",
        message=f"Reminder review surfaced {len(reminders)} local reminder candidate(s) in the primary channel.",
        owner_links=tuple(item["path"] for item in reminders),
        reminders=reminders,
        omissions=(
            "Last surfaced was not updated by review-only surfacing",
            "external notifications omitted",
        ),
    )


def task_plan_update_proposal(config: RuntimeConfig, target_path: str, proposed_update: str, *, reason: str) -> OperatingWorkflowResult:
    proposal = _write_operating_proposal(
        config,
        "Task Or Plan Update",
        target_path,
        proposed_update,
        reason,
    )
    return OperatingWorkflowResult(
        workflow="task_plan_update_proposal",
        message="Task/plan update captured as a proposal; owner truth was not changed.",
        owner_links=(target_path,),
        proposals=(proposal,),
        omissions=("direct task/plan mutation omitted until owner and transition are confirmed",),
    )


def end_of_day_review(config: RuntimeConfig, day: date | None = None) -> OperatingWorkflowResult:
    current_day = day or datetime.now(timezone.utc).date()
    daily_path = f"{DAILY_DIR}/{current_day.isoformat()}.md"
    existing = _read_optional(config, daily_path)
    writes: list[dict[str, Any]] = []
    if existing is None:
        result = _ensure_file(config, daily_path, _daily_template(current_day), "end-of-day daily note", apply=True)
        if result:
            writes.append(result.as_dict())
            existing = _daily_template(current_day)

    proposal = _write_operating_proposal(
        config,
        "End Of Day Carry Forward",
        daily_path,
        _end_of_day_proposal(existing or "", current_day),
        "daily closeout and carry-forward review signal; no owner truth changed",
    )
    return OperatingWorkflowResult(
        workflow="end_of_day_review",
        message="End-of-day review prepared a carry-forward proposal without silently changing durable truth.",
        owner_links=(daily_path,),
        writes=tuple(writes),
        proposals=(proposal,),
        omissions=("task/plan/project owner updates omitted until reviewed",),
    )


def _ensure_file(config: RuntimeConfig, relative_path: str, text: str, trigger: str, *, apply: bool) -> GovernedWriteResult | None:
    path = resolve_vault_path(config.vault_root, relative_path)
    if path.exists():
        return None
    return governed_markdown_write(
        config,
        relative_path,
        text,
        trigger=trigger,
        approval_basis="Phase 12 safe operating surface initialization",
        risk_level="low",
        owner_clear=True,
        apply=apply,
    )


def _read_optional(config: RuntimeConfig, relative_path: str) -> str | None:
    path = resolve_vault_path(config.vault_root, relative_path)
    if not path.exists():
        return None
    return path.read_text(encoding="utf-8")


def _scan_reminders(config: RuntimeConfig) -> list[dict[str, str]]:
    candidates: list[dict[str, str]] = []
    roots = [DAILY_DIR, PLANS_DIR, TASKS_DIR, INDEX_DIR]
    for root in roots:
        for path in list_markdown(config.vault_root, root):
            relative = path.resolve().relative_to(config.vault_root.resolve()).as_posix()
            text = path.read_text(encoding="utf-8")
            for line in text.splitlines():
                lowered = line.lower()
                if "last surfaced:" in lowered:
                    continue
                if any(marker in lowered for marker in ("reminder:", "review after:", "follow up", "follow-up", "waiting on", "due:")):
                    candidates.append({"path": relative, "reason": line.strip()[:180]})
                    break
    return candidates


def _write_operating_proposal(config: RuntimeConfig, title: str, target_path: str, proposed_update: str, reason: str) -> str:
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    name = re.sub(r"[^A-Za-z0-9._-]+", "-", f"{title}-{target_path}").strip("-")[:90]
    relative_path = f"{PROPOSAL_DIR}/operating-{stamp}-{name}.md"
    path = resolve_vault_path(config.vault_root, relative_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    body = (
        "---\n"
        "type: proposal\n"
        "status: pending-confirmation\n"
        "---\n"
        f"# {title}\n\n"
        f"- Target: `{target_path}`\n"
        f"- Reason: {reason}\n"
        "- External side effect: none\n\n"
        "## Proposed Update\n\n"
        "```markdown\n"
        f"{proposed_update.rstrip()}\n"
        "\n```\n"
    )
    path.write_text(body, encoding="utf-8")
    return relative_path


def _daily_template(day: date) -> str:
    return (
        "---\n"
        "type: daily\n"
        "status: active\n"
        "recency: time-bound\n"
        f"date: {day.isoformat()}\n"
        "---\n"
        f"# Daily - {day.isoformat()}\n\n"
        "## Start Of Day\n\n"
        "- Top context:\n"
        "- Active priorities:\n"
        "- Schedule notes:\n\n"
        "## Open Loops\n\n"
        "- \n\n"
        "## Review Signals\n\n"
        "- \n\n"
        "## End Of Day\n\n"
        "- Completed:\n"
        "- Carry forward:\n"
        "- Follow up:\n"
    )


def _active_priorities_template() -> str:
    return (
        "---\n"
        "type: index\n"
        "status: active\n"
        "recency: current\n"
        "---\n"
        "# Active Priorities\n\n"
        "## Now\n\n"
        "- \n\n"
        "## Next\n\n"
        "- \n\n"
        "## Waiting Or Blocked\n\n"
        "- \n\n"
        "## Proposed Priority Changes\n\n"
        "- \n\n"
        "## Review Links\n\n"
        "- \n"
    )


def _schedule_outlook_template() -> str:
    return (
        "---\n"
        "type: index\n"
        "status: active\n"
        "recency: current\n"
        "---\n"
        "# Schedule Outlook\n\n"
        "## Today\n\n"
        "- \n\n"
        "## This Week\n\n"
        "- \n\n"
        "## Waiting Dates\n\n"
        "- \n\n"
        "## Conflicts Or Risks\n\n"
        "- \n"
    )


def _extract_sections(text: str, names: tuple[str, ...]) -> dict[str, str]:
    sections: dict[str, str] = {}
    for index, name in enumerate(names):
        pattern = rf"^## {re.escape(name)}\n(?P<body>.*?)(?=^## |\Z)"
        match = re.search(pattern, text, flags=re.MULTILINE | re.DOTALL)
        if match:
            sections[name] = match.group("body").strip()
    return sections


def _end_of_day_proposal(existing_daily: str, day: date) -> str:
    sections = _extract_sections(existing_daily, ("Open Loops", "Review Signals", "End Of Day"))
    open_loops = sections.get("Open Loops", "- ")
    review_signals = sections.get("Review Signals", "- ")
    return (
        f"## End Of Day Review - {day.isoformat()}\n\n"
        "### Open Loops To Review\n\n"
        f"{open_loops}\n\n"
        "### Review Signals To Normalize\n\n"
        f"{review_signals}\n\n"
        "### Proposed Carry Forward\n\n"
        "- Review open loops and convert cross-day work into task/plan owner updates.\n"
    )


def _dedupe(values: tuple[str, ...]) -> tuple[str, ...]:
    seen: set[str] = set()
    result: list[str] = []
    for value in values:
        if value and value not in seen:
            seen.add(value)
            result.append(value)
    return tuple(result)
