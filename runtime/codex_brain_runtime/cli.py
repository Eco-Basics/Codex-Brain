from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

from .capabilities import list_capabilities
from .classification import classify_request
from .chat_server import run_server
from .config import load_config
from .continuity import check_continuity
from .context_packet import build_context_packet
from .discovery import build_context_manifest
from .governed_writeback import governed_markdown_write
from .ingestion import (
    ingest_direct_text,
    ingest_markdown_file,
    ingest_url_source_stub,
    normalization_proposal,
)
from .operating import (
    end_of_day_review,
    priority_review,
    reminder_review,
    start_of_day_sync,
    task_plan_update_proposal,
)
from .phase14 import (
    deployment_readiness,
    github_draft_only_pilot,
    github_read_triage,
    refresh_provider_registry,
)
from .response import build_response_shell
from .routing import choose_route
from .routing_log import append_routing_log
from .writeback import append_correction, preview_or_write


def _print_json(payload: dict[str, Any]) -> None:
    print(json.dumps(payload, indent=2, sort_keys=True))


def health(args: argparse.Namespace) -> int:
    config = load_config(args.config)
    phase_dir = config.vault_root / config.active_phase_dir
    payload = {
        "ok": True,
        "vault_root": str(config.vault_root),
        "config_path": str(config.config_path) if config.config_path else None,
        "active_phase_dir_exists": phase_dir.exists(),
        "external_side_effects_enabled": config.external_side_effects_enabled,
        "external_side_effects_reachable": False,
    }
    _print_json(payload)
    return 0


def manifest(args: argparse.Namespace) -> int:
    config = load_config(args.config)
    _print_json(build_context_manifest(config))
    return 0


def classify(args: argparse.Namespace) -> int:
    _print_json(classify_request(args.text).as_dict())
    return 0


def packet(args: argparse.Namespace) -> int:
    config = load_config(args.config)
    _print_json(build_context_packet(config, args.text).as_dict())
    return 0


def route(args: argparse.Namespace) -> int:
    config = load_config(args.config)
    context_packet = build_context_packet(config, args.text)
    model_route = choose_route(config, context_packet)
    log_path = append_routing_log(config, context_packet, model_route) if args.log else None
    payload = model_route.as_dict()
    payload["packet_id"] = context_packet.packet_id
    payload["routing_log"] = log_path
    _print_json(payload)
    return 0


def respond(args: argparse.Namespace) -> int:
    config = load_config(args.config)
    context_packet = build_context_packet(config, args.text)
    model_route = choose_route(config, context_packet)
    log_path = append_routing_log(config, context_packet, model_route) if args.log else None
    _print_json(build_response_shell(context_packet, model_route, log_path=log_path))
    return 0


def capabilities(args: argparse.Namespace) -> int:
    config = load_config(args.config)
    _print_json({"capabilities": [record.as_dict() for record in list_capabilities(config.vault_root)]})
    return 0


def governed_write(args: argparse.Namespace) -> int:
    config = load_config(args.config)
    result = governed_markdown_write(
        config,
        args.path,
        args.text,
        trigger=args.trigger,
        approval_basis=args.approval_basis,
        risk_level=args.risk,
        owner_clear=not args.owner_unclear,
        confirmed=args.confirmed,
        apply=args.apply,
    )
    _print_json(result.as_dict())
    return 0


def continuity_check(args: argparse.Namespace) -> int:
    config = load_config(args.config)
    result = check_continuity(config.vault_root, args.expected_phase, args.expected_task, args.phase_dir)
    _print_json(result.as_dict())
    return 0 if result.ok else 1


def operating(args: argparse.Namespace) -> int:
    config = load_config(args.config)
    if args.workflow == "start-day":
        result = start_of_day_sync(config, apply=not args.dry_run)
    elif args.workflow == "priority-review":
        result = priority_review(config, proposed_refresh=args.proposed_refresh)
    elif args.workflow == "reminder-review":
        result = reminder_review(config)
    elif args.workflow == "task-plan-proposal":
        result = task_plan_update_proposal(config, args.target_path, args.proposed_update, reason=args.reason)
    elif args.workflow == "end-day":
        result = end_of_day_review(config)
    else:
        raise ValueError(f"unknown workflow: {args.workflow}")
    _print_json(result.as_dict())
    return 0


def ingest(args: argparse.Namespace) -> int:
    config = load_config(args.config)
    if args.workflow == "text":
        result = ingest_direct_text(
            config,
            args.text,
            title=args.title,
            route=args.route,
            review_reason=args.review_reason,
            classification_candidates=tuple(args.classification_candidate or ()),
        )
    elif args.workflow == "markdown-file":
        result = ingest_markdown_file(
            config,
            args.file_path,
            title=args.title,
            classification=args.classification,
            source_kind=args.source_kind,
            source_ref=args.source_ref,
            review_reason=args.review_reason,
        )
    elif args.workflow == "url-source":
        result = ingest_url_source_stub(
            config,
            args.markdown,
            source_ref=args.source_ref,
            title=args.title,
            source_scope=args.source_scope,
        )
    elif args.workflow == "normalize-proposal":
        result = normalization_proposal(
            config,
            args.source_path,
            args.proposed_update,
            destination_type=args.destination_type,
            reason=args.reason,
        )
    else:
        raise ValueError(f"unknown ingestion workflow: {args.workflow}")
    _print_json(result.as_dict())
    return 0


def phase14(args: argparse.Namespace) -> int:
    config = load_config(args.config)
    if args.workflow == "deployment-readiness":
        result = deployment_readiness(config)
    elif args.workflow == "provider-refresh":
        result = refresh_provider_registry(config, apply=args.apply)
    elif args.workflow == "github-triage":
        result = github_read_triage(
            config,
            repo=args.repo,
            repo_metadata=json.loads(args.repo_metadata_json),
            issues=json.loads(args.issues_json),
            prs=json.loads(args.prs_json),
        )
    elif args.workflow == "github-draft":
        result = github_draft_only_pilot(
            config,
            target=args.target,
            evidence_path=args.evidence_path,
            draft_text=args.draft,
        )
    else:
        raise ValueError(f"unknown Phase 14 workflow: {args.workflow}")
    _print_json(result.as_dict())
    return 0


def serve(args: argparse.Namespace) -> int:
    run_server(args.config)
    return 0


def write_preview(args: argparse.Namespace) -> int:
    config = load_config(args.config)
    result = preview_or_write(config.vault_root, args.path, args.text, dry_run=not args.apply)
    _print_json(result.__dict__)
    return 0


def correction(args: argparse.Namespace) -> int:
    config = load_config(args.config)
    result = append_correction(config.vault_root, args.path, args.message, dry_run=not args.apply)
    _print_json(result.__dict__)
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="codex-brain")
    parser.add_argument("--config", default="codex-brain-runtime.json", help="Path to runtime JSON config.")
    subparsers = parser.add_subparsers(dest="command", required=True)

    health_parser = subparsers.add_parser("health", help="Check local runtime readiness.")
    health_parser.set_defaults(func=health)

    manifest_parser = subparsers.add_parser("manifest", help="Build a bounded context manifest.")
    manifest_parser.set_defaults(func=manifest)

    classify_parser = subparsers.add_parser("classify", help="Classify a user request.")
    classify_parser.add_argument("text", help="Request text.")
    classify_parser.set_defaults(func=classify)

    packet_parser = subparsers.add_parser("packet", help="Build a bounded context packet for a request.")
    packet_parser.add_argument("text", help="Request text.")
    packet_parser.set_defaults(func=packet)

    route_parser = subparsers.add_parser("route", help="Choose a model tier route for a request.")
    route_parser.add_argument("text", help="Request text.")
    route_parser.add_argument("--log", action="store_true", help="Append local routing evidence under the configured logs directory.")
    route_parser.set_defaults(func=route)

    respond_parser = subparsers.add_parser("respond", help="Build the Phase 9 response shell for a request.")
    respond_parser.add_argument("text", help="Request text.")
    respond_parser.add_argument("--log", action="store_true", help="Append local routing evidence under the configured logs directory.")
    respond_parser.set_defaults(func=respond)

    capabilities_parser = subparsers.add_parser("capabilities", help="List local capability records.")
    capabilities_parser.set_defaults(func=capabilities)

    governed_parser = subparsers.add_parser("governed-write", help="Preview, propose, or apply governed local markdown writeback.")
    governed_parser.add_argument("path", help="Vault-relative target path.")
    governed_parser.add_argument("--text", required=True, help="Replacement text.")
    governed_parser.add_argument("--trigger", default="manual CLI request", help="Trigger or user request that caused the write.")
    governed_parser.add_argument("--approval-basis", default="explicit user request", help="Approval evidence for the write path.")
    governed_parser.add_argument("--risk", choices=["low", "medium", "high", "critical"], default="low", help="Write risk level.")
    governed_parser.add_argument("--owner-unclear", action="store_true", help="Force proposal flow because owner is unclear.")
    governed_parser.add_argument("--confirmed", action="store_true", help="Mark required confirmation as present.")
    governed_parser.add_argument("--apply", action="store_true", help="Apply the write. Default is governed dry-run or proposal.")
    governed_parser.set_defaults(func=governed_write)

    continuity_parser = subparsers.add_parser("continuity-check", help="Check handoff/state and phase artifact continuity.")
    continuity_parser.add_argument("--expected-phase", required=True)
    continuity_parser.add_argument("--expected-task", required=True)
    continuity_parser.add_argument("--phase-dir", required=True)
    continuity_parser.set_defaults(func=continuity_check)

    operating_parser = subparsers.add_parser("operating", help="Run Phase 12 operating workflows.")
    operating_subparsers = operating_parser.add_subparsers(dest="workflow", required=True)

    start_parser = operating_subparsers.add_parser("start-day", help="Run start-of-day sync.")
    start_parser.add_argument("--dry-run", action="store_true", help="Preview initialization writes without applying them.")
    start_parser.set_defaults(func=operating)

    priority_parser = operating_subparsers.add_parser("priority-review", help="Review Active Priorities.")
    priority_parser.add_argument("--proposed-refresh", help="Create a priority refresh proposal with this content.")
    priority_parser.set_defaults(func=operating)

    reminder_parser = operating_subparsers.add_parser("reminder-review", help="Surface one to three reminder candidates.")
    reminder_parser.set_defaults(func=operating)

    task_plan_parser = operating_subparsers.add_parser("task-plan-proposal", help="Create a task/plan update proposal.")
    task_plan_parser.add_argument("target_path")
    task_plan_parser.add_argument("--proposed-update", required=True)
    task_plan_parser.add_argument("--reason", required=True)
    task_plan_parser.set_defaults(func=operating)

    end_parser = operating_subparsers.add_parser("end-day", help="Run end-of-day review.")
    end_parser.set_defaults(func=operating)

    ingest_parser = subparsers.add_parser("ingest", help="Run Phase 13 ingestion workflows.")
    ingest_subparsers = ingest_parser.add_subparsers(dest="workflow", required=True)

    text_parser = ingest_subparsers.add_parser("text", help="Ingest direct text as capture or inbox note.")
    text_parser.add_argument("--text", required=True)
    text_parser.add_argument("--title")
    text_parser.add_argument("--route", choices=["capture", "review", "unclassified"], default="capture")
    text_parser.add_argument("--review-reason")
    text_parser.add_argument("--classification-candidate", action="append")
    text_parser.set_defaults(func=ingest)

    markdown_parser = ingest_subparsers.add_parser("markdown-file", help="Import a markdown file safely.")
    markdown_parser.add_argument("file_path")
    markdown_parser.add_argument("--title")
    markdown_parser.add_argument("--classification", choices=["capture", "source", "review", "unclassified"])
    markdown_parser.add_argument("--source-kind", default="imported-markdown")
    markdown_parser.add_argument("--source-ref")
    markdown_parser.add_argument("--review-reason")
    markdown_parser.set_defaults(func=ingest)

    url_parser = ingest_subparsers.add_parser("url-source", help="Create a source from already-converted URL markdown.")
    url_parser.add_argument("--source-ref", required=True)
    url_parser.add_argument("--markdown", required=True)
    url_parser.add_argument("--title")
    url_parser.add_argument("--source-scope", default="already-converted markdown or Web Clipper output")
    url_parser.set_defaults(func=ingest)

    normalize_parser = ingest_subparsers.add_parser("normalize-proposal", help="Create a post-ingestion normalization proposal.")
    normalize_parser.add_argument("source_path")
    normalize_parser.add_argument("--destination-type", required=True)
    normalize_parser.add_argument("--proposed-update", required=True)
    normalize_parser.add_argument("--reason", default="post-ingestion normalization proposal")
    normalize_parser.set_defaults(func=ingest)

    phase14_parser = subparsers.add_parser("phase14", help="Run Phase 14 deployment and external-capability workflows.")
    phase14_subparsers = phase14_parser.add_subparsers(dest="workflow", required=True)

    deploy_parser = phase14_subparsers.add_parser("deployment-readiness", help="Check private deployment readiness.")
    deploy_parser.set_defaults(func=phase14)

    provider_parser = phase14_subparsers.add_parser("provider-refresh", help="Refresh runtime provider registry metadata.")
    provider_parser.add_argument("--apply", action="store_true", help="Write refreshed registry into the runtime config.")
    provider_parser.set_defaults(func=phase14)

    triage_parser = phase14_subparsers.add_parser("github-triage", help="Capture read-only GitHub triage evidence locally.")
    triage_parser.add_argument("--repo", required=True)
    triage_parser.add_argument("--repo-metadata-json", required=True)
    triage_parser.add_argument("--issues-json", default="[]")
    triage_parser.add_argument("--prs-json", default="[]")
    triage_parser.set_defaults(func=phase14)

    draft_parser = phase14_subparsers.add_parser("github-draft", help="Create a draft-only GitHub proposal.")
    draft_parser.add_argument("--target", required=True)
    draft_parser.add_argument("--evidence-path", required=True)
    draft_parser.add_argument("--draft", required=True)
    draft_parser.set_defaults(func=phase14)

    serve_parser = subparsers.add_parser("serve", help="Run the private local browser chat server.")
    serve_parser.set_defaults(func=serve)

    write_parser = subparsers.add_parser("write-preview", help="Preview or apply a local markdown write.")
    write_parser.add_argument("path", help="Vault-relative target path.")
    write_parser.add_argument("--text", required=True, help="Replacement text.")
    write_parser.add_argument("--apply", action="store_true", help="Apply the write. Default is dry-run preview.")
    write_parser.set_defaults(func=write_preview)

    correction_parser = subparsers.add_parser("append-correction", help="Preview or apply an append-only correction.")
    correction_parser.add_argument("path", help="Vault-relative target path.")
    correction_parser.add_argument("--message", required=True, help="Correction body.")
    correction_parser.add_argument("--apply", action="store_true", help="Apply the correction. Default is dry-run preview.")
    correction_parser.set_defaults(func=correction)

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return args.func(args)
