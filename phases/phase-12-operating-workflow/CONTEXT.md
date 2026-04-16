# Phase 12 Context

Status: completed
Phase: `Phase 12 - Operating Workflow V0`
Started: 2026-04-15
Completed: 2026-04-15
Linked Requirements: `R5`, `R9`, `R11`, `R12`, `R14`, `R16`, `R18`

## Purpose

Implement the first useful daily operating workflows inside the private chat while preserving the markdown owner model and avoiding external notifications or calendar mutation.

## Starting Point

Phase 10 created the private browser chat surface. Phase 11 added capability records, governed local markdown writeback, proposals, action-audit logs, snapshots, and continuity checks. Phase 12 builds on those controls to run daily operating workflows over local markdown artifacts.

## Scope

Phase 12 implements:

- start-of-day sync;
- priority review;
- reminder review;
- task and plan update proposals;
- end-of-day review;
- CLI workflow commands;
- token-gated chat API workflow commands;
- local operating surfaces under `04-operating/` and `05-system/indexes/`.

## Boundaries

- External notifications are omitted.
- External calendar mutation is omitted.
- Schedule outlook is local markdown context, not a calendar sync.
- Active priorities remain visibility indexes, not hidden owner truth.
- Task and plan updates are proposed unless the owner and transition are explicit and safe.
