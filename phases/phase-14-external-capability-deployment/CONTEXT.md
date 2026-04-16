# Phase 14 Context

Status: completed
Phase: `Phase 14 - External Capability Pilot And Deployment Hardening`
Started: 2026-04-15
Completed: 2026-04-16
Linked Requirements: `R7`, `R8`, `R10`, `R11`, `R12`, `R14`, `R17`, `R19`

## Purpose

Deploy the runtime privately and run one approved external-capability pilot after standalone capability records exist.

## Starting Point

Phase 13 completed safe ingestion workflows. The runtime can now classify requests, build context packets, serve private chat, perform governed local writeback, run operating workflows, and ingest direct text or markdown into the vault.

## Scope

Phase 14 should implement:

- private chat runtime deployment;
- provider registry refresh;
- GitHub read/triage integration;
- draft-only GitHub pilot;
- optional draft-PR publish pilot only with explicit approval and audit evidence.

## Boundaries

- Deployment must preserve private access and persistent logs.
- Provider registry refresh must keep exact provider/model names in runtime configuration, not durable policy.
- GitHub read/triage is read-only.
- Draft-only GitHub pilot creates local draft/proposal output without posting.
- Draft-PR publishing is optional and requires explicit approval, target identity, verification, and rollback/correction path.
