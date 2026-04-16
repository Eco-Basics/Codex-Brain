from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
import re
from typing import Any

from .config import RuntimeConfig
from .governed_writeback import GovernedWriteResult, governed_markdown_write
from .markdown import resolve_vault_path, split_frontmatter


CAPTURE_DIR = "01-captures"
SOURCE_DIR = "02-sources"
REVIEW_DIR = "00-inbox/review"
UNCLASSIFIED_DIR = "00-inbox/unclassified"
PROPOSAL_DIR = "05-system/proposals"


@dataclass(frozen=True)
class IngestionResult:
    workflow: str
    message: str
    classification: str
    owner_links: tuple[str, ...]
    writes: tuple[dict[str, Any], ...] = field(default_factory=tuple)
    proposals: tuple[str, ...] = field(default_factory=tuple)
    ambiguity: tuple[str, ...] = field(default_factory=tuple)
    omissions: tuple[str, ...] = field(default_factory=tuple)

    def as_dict(self) -> dict[str, Any]:
        return {
            "workflow": self.workflow,
            "message": self.message,
            "classification": self.classification,
            "owner_links": list(self.owner_links),
            "writes": list(self.writes),
            "proposals": list(self.proposals),
            "ambiguity": list(self.ambiguity),
            "omissions": list(self.omissions),
        }


def ingest_direct_text(
    config: RuntimeConfig,
    text: str,
    *,
    title: str | None = None,
    route: str = "capture",
    review_reason: str | None = None,
    classification_candidates: tuple[str, ...] = ("capture", "decision"),
    day: date | None = None,
) -> IngestionResult:
    raw = _require_non_empty(text, "text")
    current_day = day or datetime.now(timezone.utc).date()
    normalized_route = _validate_route(route, allowed=("capture", "review", "unclassified"))
    note_title = _title_from_text(title, raw)

    if normalized_route == "capture":
        relative_path = _unique_path(config, CAPTURE_DIR, f"{current_day.isoformat()} {_slug(note_title)}.md")
        body = _direct_capture_note(note_title, raw, current_day)
        message = "Direct text preserved as a raw capture."
        ambiguity: tuple[str, ...] = ()
    elif normalized_route == "review":
        relative_path = _unique_path(config, REVIEW_DIR, f"{current_day.isoformat()} {_slug(note_title)}.md")
        reason = review_reason or "Needs cleanup, splitting, or provenance review before promotion."
        body = _direct_review_note(note_title, raw, current_day, reason)
        message = "Direct text routed to inbox review with raw input preserved."
        ambiguity = (reason,)
    else:
        relative_path = _unique_path(config, UNCLASSIFIED_DIR, f"{current_day.isoformat()} {_slug(note_title)}.md")
        candidates = classification_candidates or ("capture", "decision")
        body = _unclassified_note(
            note_title,
            raw,
            current_day,
            "direct text",
            candidates,
            "Which canonical type should own this intake?",
            source_ref=None,
        )
        message = "Direct text routed to unclassified inbox because classification is consequential."
        ambiguity = tuple(candidates)

    write = _apply_ingestion_write(config, relative_path, body, "Phase 13 direct text ingestion")
    return IngestionResult(
        workflow="direct_text",
        message=message,
        classification=normalized_route,
        owner_links=(relative_path,),
        writes=(write.as_dict(),),
        ambiguity=ambiguity,
        omissions=("normalization and promotion omitted until proposal/review",),
    )


def ingest_markdown_file(
    config: RuntimeConfig,
    file_path: str | Path,
    *,
    title: str | None = None,
    classification: str | None = None,
    source_kind: str = "imported-markdown",
    source_ref: str | None = None,
    review_reason: str | None = None,
    day: date | None = None,
) -> IngestionResult:
    source_path = Path(file_path)
    if source_path.suffix.lower() not in {".md", ".markdown"}:
        raise ValueError("markdown ingestion accepts only .md or .markdown files")
    raw = _require_non_empty(source_path.read_text(encoding="utf-8"), "markdown file")
    current_day = day or datetime.now(timezone.utc).date()
    upstream_frontmatter, imported_body = split_frontmatter(raw)
    inferred_title = _title_from_markdown(title, imported_body, source_path.stem)
    final_classification = _validate_route(classification or _infer_markdown_classification(source_kind, upstream_frontmatter), allowed=("capture", "source", "review", "unclassified"))
    ref = source_ref or str(source_path)

    if final_classification == "source":
        relative_path = _unique_path(config, SOURCE_DIR, f"{_slug(inferred_title)}.md")
        body = _imported_markdown_note(
            inferred_title,
            imported_body,
            upstream_frontmatter,
            current_day,
            note_type="source",
            status="raw",
            source_kind=source_kind,
            source_ref=ref,
            review_reason=None,
        )
        message = "Markdown file imported as a source with upstream metadata preserved but not trusted."
        ambiguity: tuple[str, ...] = ()
    elif final_classification == "capture":
        relative_path = _unique_path(config, CAPTURE_DIR, f"{current_day.isoformat()} {_slug(inferred_title)}.md")
        body = _imported_markdown_note(
            inferred_title,
            imported_body,
            upstream_frontmatter,
            current_day,
            note_type="capture",
            status="raw",
            source_kind=source_kind,
            source_ref=ref,
            review_reason=None,
        )
        message = "Markdown file imported as a raw capture with upstream metadata preserved but not trusted."
        ambiguity = ()
    elif final_classification == "review":
        relative_path = _unique_path(config, REVIEW_DIR, f"{current_day.isoformat()} {_slug(inferred_title)}.md")
        reason = review_reason or "Imported markdown needs cleanup or provenance repair before promotion."
        body = _imported_markdown_note(
            inferred_title,
            imported_body,
            upstream_frontmatter,
            current_day,
            note_type="capture",
            status="needs-review",
            source_kind=source_kind,
            source_ref=ref,
            review_reason=reason,
        )
        message = "Markdown file routed to inbox review with imported content preserved."
        ambiguity = (reason,)
    else:
        relative_path = _unique_path(config, UNCLASSIFIED_DIR, f"{current_day.isoformat()} {_slug(inferred_title)}.md")
        body = _unclassified_note(
            inferred_title,
            raw,
            current_day,
            "markdown file",
            ("capture", "source"),
            "Is this Mithun-authored raw material or imported external source material?",
            source_ref=ref,
        )
        message = "Markdown file routed to unclassified inbox because capture/source ownership is ambiguous."
        ambiguity = ("capture", "source")

    write = _apply_ingestion_write(config, relative_path, body, "Phase 13 markdown file ingestion")
    return IngestionResult(
        workflow="markdown_file",
        message=message,
        classification=final_classification,
        owner_links=(relative_path,),
        writes=(write.as_dict(),),
        ambiguity=ambiguity,
        omissions=("splitting, summarization, and promotion omitted until normalization proposal",),
    )


def ingest_url_source_stub(
    config: RuntimeConfig,
    markdown_text: str,
    *,
    source_ref: str,
    title: str | None = None,
    source_scope: str = "already-converted markdown or Web Clipper output",
    day: date | None = None,
) -> IngestionResult:
    raw = _require_non_empty(markdown_text, "markdown_text")
    ref = source_ref.strip()
    if not ref:
        raise ValueError("source_ref is required")
    current_day = day or datetime.now(timezone.utc).date()
    note_title = _title_from_markdown(title, raw, "Imported Source")
    upstream_frontmatter, imported_body = split_frontmatter(raw)
    relative_path = _unique_path(config, SOURCE_DIR, f"{_slug(note_title)}.md")
    body = _url_source_note(note_title, imported_body, upstream_frontmatter, current_day, ref, source_scope)
    write = _apply_ingestion_write(config, relative_path, body, "Phase 13 URL source intake stub")
    return IngestionResult(
        workflow="url_source_stub",
        message="Converted URL markdown preserved as a source note; no network fetch was attempted.",
        classification="source",
        owner_links=(relative_path,),
        writes=(write.as_dict(),),
        omissions=("network fetch omitted", "URL conversion omitted", "normalization omitted until proposal/review"),
    )


def normalization_proposal(
    config: RuntimeConfig,
    source_path: str,
    proposed_update: str,
    *,
    destination_type: str,
    reason: str = "post-ingestion normalization proposal",
) -> IngestionResult:
    if not source_path.strip():
        raise ValueError("source_path is required")
    proposal_body = _require_non_empty(proposed_update, "proposed_update")
    proposal = _write_ingestion_proposal(config, source_path, destination_type, proposal_body, reason)
    return IngestionResult(
        workflow="normalization_proposal",
        message="Post-ingestion normalization captured as a proposal; owner truth was not changed.",
        classification=destination_type,
        owner_links=(source_path,),
        proposals=(proposal,),
        omissions=("direct promotion omitted", "source/capture note remains preserved"),
    )


def _apply_ingestion_write(config: RuntimeConfig, relative_path: str, body: str, trigger: str) -> GovernedWriteResult:
    return governed_markdown_write(
        config,
        relative_path,
        body,
        trigger=trigger,
        approval_basis="Phase 13 safe ingestion workflow",
        risk_level="low",
        owner_clear=True,
        apply=True,
    )


def _direct_capture_note(title: str, raw: str, day: date) -> str:
    return (
        _frontmatter(
            {
                "type": "capture",
                "status": "raw",
                "created": day.isoformat(),
                "updated": day.isoformat(),
                "source_kind": "self",
                "captured": day.isoformat(),
                "recency": "current",
                "review_after": (day + timedelta(days=7)).isoformat(),
                "priority": "normal",
                "confidence": "high",
            }
        )
        + f"# {title}\n\n"
        "## Capture\n\n"
        f"{raw.rstrip()}\n\n"
        "## Context\n\n"
        "- Intake path: direct text\n\n"
        "## Outputs\n\n"
        "- None yet.\n"
    )


def _direct_review_note(title: str, raw: str, day: date, reason: str) -> str:
    return (
        _frontmatter(
            {
                "type": "capture",
                "status": "needs-review",
                "created": day.isoformat(),
                "updated": day.isoformat(),
                "source_kind": "self",
                "captured": day.isoformat(),
                "recency": "current",
                "review_after": (day + timedelta(days=7)).isoformat(),
                "priority": "normal",
                "confidence": "medium",
                "review_reason": reason,
            }
        )
        + f"# {title}\n\n"
        "## Raw Input\n\n"
        f"{raw.rstrip()}\n\n"
        "## Context\n\n"
        "- Intake path: direct text\n\n"
        "## Outputs\n\n"
        "- None yet.\n"
    )


def _imported_markdown_note(
    title: str,
    imported_body: str,
    upstream_frontmatter: str,
    day: date,
    *,
    note_type: str,
    status: str,
    source_kind: str,
    source_ref: str,
    review_reason: str | None,
) -> str:
    metadata = {
        "type": note_type,
        "status": status,
        "created": day.isoformat(),
        "updated": day.isoformat(),
        "source_kind": source_kind,
        "source_ref": source_ref,
        "captured": day.isoformat(),
        "recency": "current" if status == "raw" else "unknown",
        "review_after": (day + timedelta(days=7)).isoformat(),
        "priority": "normal",
        "confidence": "medium",
    }
    if review_reason:
        metadata["review_reason"] = review_reason
    sections = [
        _frontmatter(metadata),
        f"# {title}\n\n",
        "## Context\n\n",
        "- Intake path: markdown file\n",
        f"- Original file: {source_ref}\n\n",
    ]
    if upstream_frontmatter:
        sections.extend(("## Imported Frontmatter\n\n```yaml\n", _strip_frontmatter_markers(upstream_frontmatter), "\n```\n\n"))
    sections.extend(("## Imported Markdown\n\n", imported_body.rstrip(), "\n\n## Outputs\n\n- None yet.\n"))
    return "".join(sections)


def _url_source_note(title: str, imported_body: str, upstream_frontmatter: str, day: date, source_ref: str, source_scope: str) -> str:
    sections = [
        _frontmatter(
            {
                "type": "source",
                "status": "raw",
                "created": day.isoformat(),
                "updated": day.isoformat(),
                "source_kind": "web-clipper-markdown",
                "source_ref": source_ref,
                "captured": day.isoformat(),
                "recency": "time-bound",
                "review_after": (day + timedelta(days=30)).isoformat(),
                "priority": "normal",
                "confidence": "medium",
            }
        ),
        f"# {title}\n\n",
        "## Context\n\n",
        "- Intake path: supported URL source intake stub\n",
        f"- Source ref: {source_ref}\n",
        f"- Source scope: {source_scope}\n\n",
    ]
    if upstream_frontmatter:
        sections.extend(("## Imported Frontmatter\n\n```yaml\n", _strip_frontmatter_markers(upstream_frontmatter), "\n```\n\n"))
    sections.extend(("## Imported Markdown\n\n", imported_body.rstrip(), "\n\n## Outputs\n\n- None yet.\n"))
    return "".join(sections)


def _unclassified_note(
    title: str,
    raw: str,
    day: date,
    intake_path: str,
    candidates: tuple[str, ...],
    question: str,
    *,
    source_ref: str | None,
) -> str:
    metadata = {
        "status": "needs-classification",
        "created": day.isoformat(),
        "updated": day.isoformat(),
        "source_kind": "self" if intake_path == "direct text" else "imported-markdown",
        "captured": day.isoformat(),
        "priority": "normal",
        "confidence": "low",
        "classification_question": question,
    }
    if source_ref:
        metadata["source_ref"] = source_ref
    return (
        _frontmatter(metadata, classification_candidates=candidates)
        + f"# {title}\n\n"
        "## Raw Input\n\n"
        f"{raw.rstrip()}\n\n"
        "## Context\n\n"
        f"- Intake path: {intake_path}\n\n"
        "## Outputs\n\n"
        "- None yet.\n"
    )


def _write_ingestion_proposal(config: RuntimeConfig, source_path: str, destination_type: str, proposed_update: str, reason: str) -> str:
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    relative_path = f"{PROPOSAL_DIR}/ingestion-{stamp}-{_slug(source_path)}-{_slug(destination_type)}.md"
    path = resolve_vault_path(config.vault_root, relative_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        "---\n"
        "type: proposal\n"
        "status: pending-confirmation\n"
        "---\n"
        f"# Ingestion Normalization - {destination_type}\n\n"
        f"- Source: `{source_path}`\n"
        f"- Destination type: `{destination_type}`\n"
        f"- Reason: {reason}\n"
        "- External side effect: none\n\n"
        "## Proposed Update\n\n"
        "```markdown\n"
        f"{proposed_update.rstrip()}\n"
        "\n```\n",
        encoding="utf-8",
    )
    return relative_path


def _frontmatter(values: dict[str, str], *, classification_candidates: tuple[str, ...] = ()) -> str:
    lines = ["---"]
    for key, value in values.items():
        lines.append(f"{key}: {_yaml_scalar(value)}")
    if classification_candidates:
        lines.append("classification_candidates:")
        for candidate in classification_candidates:
            lines.append(f"  - {candidate}")
    lines.append("---")
    return "\n".join(lines) + "\n"


def _yaml_scalar(value: str) -> str:
    if re.fullmatch(r"[A-Za-z0-9._/-]+", value):
        return value
    return '"' + value.replace("\\", "\\\\").replace('"', '\\"') + '"'


def _strip_frontmatter_markers(frontmatter: str) -> str:
    lines = frontmatter.splitlines()
    if lines and lines[0].strip() == "---":
        lines = lines[1:]
    if lines and lines[-1].strip() in {"---", "..."}:
        lines = lines[:-1]
    return "\n".join(lines).rstrip()


def _require_non_empty(value: str, label: str) -> str:
    if not value or not value.strip():
        raise ValueError(f"{label} is required")
    return value.strip()


def _validate_route(value: str, *, allowed: tuple[str, ...]) -> str:
    normalized = value.strip().lower()
    if normalized not in allowed:
        raise ValueError(f"route must be one of: {', '.join(allowed)}")
    return normalized


def _infer_markdown_classification(source_kind: str, upstream_frontmatter: str) -> str:
    lowered = f"{source_kind}\n{upstream_frontmatter}".lower()
    if any(marker in lowered for marker in ("url:", "source_url:", "web", "article", "external", "clipper")):
        return "source"
    return "capture"


def _title_from_text(title: str | None, text: str) -> str:
    if title and title.strip():
        return _clean_title(title)
    for line in text.splitlines():
        cleaned = _clean_title(line)
        if cleaned:
            return cleaned[:80]
    return "Untitled Capture"


def _title_from_markdown(title: str | None, text: str, fallback: str) -> str:
    if title and title.strip():
        return _clean_title(title)
    for line in text.splitlines():
        stripped = line.strip()
        if stripped.startswith("#"):
            cleaned = _clean_title(stripped.lstrip("#").strip())
            if cleaned:
                return cleaned[:80]
    return _clean_title(fallback) or "Imported Markdown"


def _clean_title(value: str) -> str:
    cleaned = re.sub(r"\s+", " ", value.strip().strip("#").strip())
    cleaned = re.sub(r"^[*-]\s+", "", cleaned)
    return cleaned[:80].strip() or "Untitled"


def _slug(value: str) -> str:
    slug = re.sub(r"[^A-Za-z0-9]+", "-", value).strip("-").lower()
    return slug[:70] or "untitled"


def _unique_path(config: RuntimeConfig, relative_dir: str, filename: str) -> str:
    base = Path(filename).stem
    suffix = Path(filename).suffix or ".md"
    candidate = f"{relative_dir}/{base}{suffix}"
    index = 2
    while resolve_vault_path(config.vault_root, candidate).exists():
        candidate = f"{relative_dir}/{base}-{index}{suffix}"
        index += 1
    return candidate
