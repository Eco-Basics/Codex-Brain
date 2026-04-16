# Phase 4 Context

Phase: `Phase 4 - Daily Sync, Planning, And Priority`

## Purpose

Make Codex Brain useful in day-to-day operation by keeping daily notes, plans, priorities, open loops, and internal schedule-like context current without adding external calendar integration in v1.

## Inputs

- `docs/foundation/intent.md`
- `REQUIREMENTS.md`
- `ROADMAP.md`
- `phases/phase-2-knowledge-model/SUMMARY.md`
- `phases/phase-2-knowledge-model/RESEARCH.md`
- `phases/phase-3-ingestion/SUMMARY.md`
- `phases/phase-3-ingestion/RESEARCH.md`
- `threads/pre-phase-4-alignment.md`
- `threads/self-evolution-and-feedback-loop.md`
- `threads/personal-operating-value-pilot.md`
- `threads/runtime-reasoning-and-capability-risk-routing.md`
- `backlog/external-calendar-integration.md`
- `backlog/scoped-self-improvement-research-runs.md`

## Current Assumption

Phase 3 defined how evidence enters, is named, is linked, and is normalized into the knowledge model. Phase 4 should now define the operating layer that makes that memory useful day to day: daily-note structure, weekly review, active priorities, task and plan state transitions, internal calendar-like planning artifacts, and reminder/follow-up behavior.

## Starting Boundary

Phase 4 does not add external calendar integration. It should preserve `R9`: v1 calendar support is internal planning and artifact management.

Phase 4 should also preserve the Phase 2 and Phase 3 contracts:

- daily notes surface day-level context but do not become the permanent home for durable facts
- tasks own executable actions and state
- plans own execution structure
- profile, project, concept, entity, synthesis, decision, and research notes own their respective durable truths
- captures and sources remain evidence, not automatic synthesis
- downstream updates should link back to evidence when claims depend on evidence

## Pre-Phase-4 Alignment Update

Before starting `P4-T1`, Mithun added several design ideas that are now recorded in `threads/pre-phase-4-alignment.md`:

- apply the `/intent` idea-capture framework inside Codex Brain
- support project feedback from inside the project and route it into a visible evaluator/self-improvement loop
- support later scoped self-improvement research runs against qualified sources such as GitHub or X
- learn and profile Mithun's preferences over time
- support model-agnostic runtime behavior with capable free-model defaults where appropriate and explicit frontier escalation when requested or justified

Phase 4 should not solve all of that. It should make room for the daily operating surface to capture the right signals:

- feedback about Codex Brain
- friction signals
- profile or preference candidates
- ideas that may run through `/intent`-style capture
- possible evaluator inputs

Daily notes may surface those signals, but they should not silently mutate project truth, profile truth, runtime routing, or capability boundaries. Those changes still normalize through the Phase 2 and Phase 3 contracts.
