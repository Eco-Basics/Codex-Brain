from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
import json
from pathlib import Path
import re
from typing import Any

from .config import RuntimeConfig
from .markdown import resolve_vault_path


PROPOSAL_DIR = "05-system/proposals"
GITHUB_EVIDENCE_DIR = "05-system/github"


@dataclass(frozen=True)
class Phase14Result:
    workflow: str
    status: str
    message: str
    artifacts: tuple[str, ...] = field(default_factory=tuple)
    blockers: tuple[str, ...] = field(default_factory=tuple)
    evidence: dict[str, Any] = field(default_factory=dict)
    omissions: tuple[str, ...] = field(default_factory=tuple)

    def as_dict(self) -> dict[str, Any]:
        return {
            "workflow": self.workflow,
            "status": self.status,
            "message": self.message,
            "artifacts": list(self.artifacts),
            "blockers": list(self.blockers),
            "evidence": self.evidence,
            "omissions": list(self.omissions),
        }


def deployment_readiness(config: RuntimeConfig) -> Phase14Result:
    blockers: list[str] = []
    artifacts = (
        "deploy/README.md",
        "deploy/codex-brain.service.example",
        "deploy/codex-brain.env.example",
        config.logs_dir,
    )
    if not config.chat.get("access_token") or config.chat.get("access_token") == "local-dev-token":
        blockers.append("production chat token is not configured; current token is local development only")
    if not resolve_vault_path(config.vault_root, config.logs_dir).exists():
        blockers.append(f"logs directory does not exist: {config.logs_dir}")
    for path in artifacts[:3]:
        if not resolve_vault_path(config.vault_root, path).exists():
            blockers.append(f"deployment artifact missing: {path}")

    status = "ready" if not blockers else "blocked"
    return Phase14Result(
        workflow="deployment_readiness",
        status=status,
        message="Private deployment readiness checked locally.",
        artifacts=artifacts,
        blockers=tuple(blockers),
        evidence={
            "host": config.chat.get("host"),
            "port": config.chat.get("port"),
            "token_configured": bool(config.chat.get("access_token")),
            "external_side_effects_enabled": config.external_side_effects_enabled,
        },
        omissions=("no SSH, VPS, DNS, service manager, or firewall mutation executed",),
    )


def refreshed_provider_registry() -> dict[str, Any]:
    return {
        "last_verified": "2026-04-15",
        "verification_basis": (
            "runtime session capability list and official OpenAI model documentation checked during Phase 14; "
            "provider calls are still not invoked by the local runtime"
        ),
        "routes": [
            {
                "tier": "local-rules",
                "provider": "local-runtime",
                "model": "deterministic-rules",
                "context_limit": None,
                "tool_support": "local-code-only",
                "structured_output": "high",
                "privacy": "local only",
                "cost_class": "none",
                "latency_class": "low",
                "availability": "available",
                "fallback_tier": None,
            },
            {
                "tier": "economy",
                "provider": "openai",
                "model": "gpt-5.4-nano",
                "context_limit": None,
                "tool_support": "configured-provider-route-not-invoked",
                "structured_output": "high",
                "privacy": "do not send sensitive vault context without explicit approval",
                "cost_class": "low",
                "latency_class": "medium",
                "availability": "configured",
                "fallback_tier": "standard",
            },
            {
                "tier": "standard",
                "provider": "openai",
                "model": "gpt-5.4-mini",
                "context_limit": None,
                "tool_support": "configured-provider-route-not-invoked",
                "structured_output": "high",
                "privacy": "do not send sensitive vault context without explicit approval",
                "cost_class": "medium",
                "latency_class": "medium",
                "availability": "configured",
                "fallback_tier": "strong",
            },
            {
                "tier": "strong",
                "provider": "openai",
                "model": "gpt-5.4",
                "context_limit": 1000000,
                "tool_support": "configured-provider-route-not-invoked",
                "structured_output": "high",
                "privacy": "requires explicit approval before sensitive vault context",
                "cost_class": "high",
                "latency_class": "medium",
                "availability": "configured",
                "fallback_tier": "frontier",
            },
            {
                "tier": "frontier",
                "provider": "openai",
                "model": "gpt-5.4",
                "context_limit": 1000000,
                "tool_support": "configured-provider-route-not-invoked",
                "structured_output": "high",
                "privacy": "requires explicit approval before sensitive vault context",
                "cost_class": "high",
                "latency_class": "high",
                "availability": "configured",
                "fallback_tier": None,
            },
            {
                "tier": "second-pass",
                "provider": "openai",
                "model": "gpt-5.4",
                "context_limit": 1000000,
                "tool_support": "configured-provider-route-not-invoked",
                "structured_output": "high",
                "privacy": "use for review of high-risk local changes; provider call still requires explicit runtime path",
                "cost_class": "high",
                "latency_class": "high",
                "availability": "configured",
                "fallback_tier": None,
            },
        ],
    }


def refresh_provider_registry(config: RuntimeConfig, *, apply: bool = False) -> Phase14Result:
    registry = refreshed_provider_registry()
    artifacts: tuple[str, ...] = ()
    if apply:
        if config.config_path is None:
            raise ValueError("provider registry refresh requires a real config file")
        raw = json.loads(config.config_path.read_text(encoding="utf-8"))
        raw["model_registry"] = registry
        config.config_path.write_text(json.dumps(raw, indent=2) + "\n", encoding="utf-8")
        artifacts = (str(config.config_path.relative_to(config.vault_root)),)
    return Phase14Result(
        workflow="provider_registry_refresh",
        status="applied" if apply else "preview",
        message="Provider registry refreshed as runtime configuration; no provider call was made.",
        artifacts=artifacts,
        evidence={"model_registry": registry},
        omissions=("no model/provider API call executed", "durable routing policy unchanged"),
    )


def github_read_triage(
    config: RuntimeConfig,
    *,
    repo: str,
    repo_metadata: dict[str, Any],
    issues: list[dict[str, Any]] | None = None,
    prs: list[dict[str, Any]] | None = None,
) -> Phase14Result:
    if not repo.strip():
        raise ValueError("repo is required")
    issues = issues or []
    prs = prs or []
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    relative_path = f"{GITHUB_EVIDENCE_DIR}/triage-{stamp}-{_slug(repo)}.md"
    path = resolve_vault_path(config.vault_root, relative_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    body = (
        "---\n"
        "type: log\n"
        "status: active\n"
        "capability_id: github-read-triage\n"
        "---\n"
        f"# GitHub Read Triage - {repo}\n\n"
        f"- Repository: `{repo}`\n"
        "- Capability: `github-read-triage`\n"
        "- External mutation: none\n"
        f"- Issues returned: {len(issues)}\n"
        f"- Pull requests returned: {len(prs)}\n\n"
        "## Repository Metadata\n\n"
        "```json\n"
        f"{json.dumps(repo_metadata, indent=2, sort_keys=True)}\n"
        "```\n\n"
        "## Issue Summary\n\n"
        + _numbered_items(issues)
        + "\n## Pull Request Summary\n\n"
        + _numbered_items(prs)
        + "\n## Local Finding\n\n"
        "- Read-only triage completed from connector/local evidence.\n"
        "- No labels, comments, branches, commits, PRs, settings, or CI state were changed.\n"
    )
    path.write_text(body, encoding="utf-8")
    return Phase14Result(
        workflow="github_read_triage",
        status="completed",
        message="GitHub read/triage evidence captured locally without mutation.",
        artifacts=(relative_path,),
        evidence={
            "repo": repo,
            "issue_count": len(issues),
            "pr_count": len(prs),
            "default_branch": repo_metadata.get("default_branch"),
            "visibility": repo_metadata.get("visibility"),
        },
        omissions=("no GitHub mutation executed",),
    )


def github_draft_only_pilot(config: RuntimeConfig, *, target: str, evidence_path: str, draft_text: str) -> Phase14Result:
    if not target.strip():
        raise ValueError("target is required")
    if not evidence_path.strip():
        raise ValueError("evidence_path is required")
    if not draft_text.strip():
        raise ValueError("draft_text is required")
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    relative_path = f"{PROPOSAL_DIR}/github-draft-{stamp}-{_slug(target)}.md"
    path = resolve_vault_path(config.vault_root, relative_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        "---\n"
        "type: proposal\n"
        "status: pending-confirmation\n"
        "capability_id: github-draft-output\n"
        "---\n"
        f"# GitHub Draft Only Pilot - {target}\n\n"
        f"- Target: `{target}`\n"
        f"- Evidence: `{evidence_path}`\n"
        "- Capability: `github-draft-output`\n"
        "- External mutation: none\n"
        "- Confirmation needed before posting, committing, pushing, or opening a PR.\n\n"
        "## Draft\n\n"
        f"{draft_text.rstrip()}\n",
        encoding="utf-8",
    )
    return Phase14Result(
        workflow="github_draft_only_pilot",
        status="completed",
        message="Draft-only GitHub pilot captured as a local proposal without posting.",
        artifacts=(relative_path,),
        evidence={"target": target, "evidence_path": evidence_path},
        omissions=("no GitHub post, commit, push, branch, PR, label, reaction, or CI mutation executed",),
    )


def _numbered_items(items: list[dict[str, Any]]) -> str:
    if not items:
        return "- None returned.\n"
    lines: list[str] = []
    for item in items:
        title = item.get("title") or item.get("name") or item.get("number") or "item"
        state = item.get("state") or item.get("status") or "unknown"
        url = item.get("html_url") or item.get("url") or ""
        lines.append(f"- {title} ({state}) {url}".rstrip())
    return "\n".join(lines) + "\n"


def _slug(value: str) -> str:
    return re.sub(r"[^A-Za-z0-9._-]+", "-", value).strip("-")[:90] or "target"
