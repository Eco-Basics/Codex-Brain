# Phase 6 Context

Phase: `Phase 6 - Capability Boundary And Explicit Actions`

## Purpose

Operationalize the approved autonomy model so Codex Brain can act within clear boundaries without collapsing into vague automation.

## Inputs

- `docs/foundation/intent.md`
- `REQUIREMENTS.md`
- `ROADMAP.md`
- `phases/phase-2-knowledge-model/SUMMARY.md`
- `phases/phase-2-knowledge-model/RESEARCH.md`
- `phases/phase-3-ingestion/SUMMARY.md`
- `phases/phase-3-ingestion/RESEARCH.md`
- `phases/phase-4-daily-sync/SUMMARY.md`
- `phases/phase-4-daily-sync/RESEARCH.md`
- `phases/phase-5-runtime/SUMMARY.md`
- `phases/phase-5-runtime/RESEARCH.md`
- `threads/runtime-reasoning-and-capability-risk-routing.md`
- `threads/self-evolution-and-feedback-loop.md`

## Current Assumption

Phase 5 defined the runtime behavior layer: primary VPS browser chat, one-companion behavior, active-context loading, output writeback, recurring background jobs, logs/traces, and model/reasoning routing. Phase 6 should now define which side-effectful actions are allowed, under what approval mode, with what evidence and failure handling.

## Starting Boundary

Phase 6 should define capability records before execution.

Directionally useful automations are not operationally approved until they have written scope, trigger conditions, approval mode, evidence requirements, failure behavior, and rollback or correction expectations.

Phase 6 should preserve:

- markdown/text as durable memory
- truth-first behavior across role modes
- P5-T4 writeback rules
- P5-T6 inspectability
- P5-T7 routing by risk, ambiguity, capability class, and blast radius
- no side-effectful action without an explicit operational record
