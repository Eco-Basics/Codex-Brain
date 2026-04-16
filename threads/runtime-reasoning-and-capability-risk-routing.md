# Runtime Reasoning And Capability Risk Routing

Status: phase-5-resolved
Created: 2026-04-13
Linked Requirements: `R17`, `R19`
Related Phases: Phase 5, Phase 6, Phase 7
Updated: 2026-04-14

## Why This Matters

Codex Brain should not use the same model or reasoning effort for routine capture, ambiguous coaching, cofounder strategy, memory maintenance, and side-effectful capability execution.

This thread exists because the question spans runtime design and capability governance:

- Phase 5 defines model and reasoning-effort routing
- Phase 6 defines side-effectful capability records
- Phase 7 should only pilot a governed capability with an operational record

## Current Position

`P5-T7` resolved the Phase 5 runtime-routing policy in `phases/phase-5-runtime/RESEARCH.md`.

Codex Brain now routes by consequence rather than by role-label or habit. The routing contract uses abstract model tiers, reasoning effort levels, verification gates, escalation rules, sensitive-context boundaries, provider registry expectations, routing logs, fallback behavior, and capability/self-evolution boundaries.

`R19` requires runtime model and reasoning-effort routing by task risk, ambiguity, and downstream blast radius.

`R17` now requires operational capability records before side-effectful execution.

The remaining Phase 6 design question is how capability records combine routing with side-effectful action approval:

- task type
- role mode
- ambiguity
- user-facing stakes
- external side effects
- reversibility
- required approval mode

Pre-Phase-4 alignment added a model-agnostic runtime requirement in practice, without adding a new formal requirement yet:

- Codex Brain may use multiple models.
- Default low-risk work may use capable free models through OpenRouter or similar services when available.
- Mithun may explicitly request frontier models.
- The system should escalate automatically or ask for escalation when task risk, ambiguity, context length, memory mutation, or downstream blast radius justifies it.
- Durable behavior should be governed by documented project contracts, schemas, evidence links, routing policy, verification checks, and decisions, not by the implicit behavior of whichever model ran the task.
- Current model availability and "best free model" choices are unstable and should be checked at implementation time, not hardcoded as durable policy.

P5-T7 resolved this by keeping exact provider/model choices out of durable behavior policy. Implementation should maintain a runtime provider registry with tier mapping, context limits, structured-output reliability, privacy notes, cost/latency class, availability, fallback behavior, and last verified date.

## Model-Agnostic Runtime Principles

- The Obsidian vault and project artifacts are the durable source of truth.
- Model outputs are proposals until they satisfy the relevant artifact contract.
- Low-cost or free models can draft, classify, extract, summarize, and clean low-risk artifacts when outputs are checked against schemas and rules.
- Durable profile updates, project-direction changes, conflict resolution, major synthesis updates, and side-effectful actions require stronger reasoning, second-pass evaluation, Mithun confirmation, or a capability record depending on risk.
- A model switch should not change canonical note types, metadata contracts, provenance requirements, approval boundaries, or truth-first behavior.
- Routing decisions that affect durable memory or external side effects should be logged for later audit.

## Initial Routing Sketch

| Work Type | Default Direction |
| --- | --- |
| Routine capture cleanup | capable free model is acceptable |
| Simple extraction or classification | capable free model plus schema/rule checks |
| Ingestion failure triage | capable free model, escalate when provenance is unclear |
| Daily sync drafting | capable free model, unless personal profile updates are proposed |
| Durable profile update | stronger model, second pass, or Mithun confirmation |
| Project roadmap or requirement change | stronger model or explicit user approval |
| Conflict resolution | stronger model and/or Mithun confirmation |
| Self-improvement proposal | evaluator/research pass; no automatic mutation |
| Side-effectful capability execution | governed by capability record and approval mode |
| User explicitly requests frontier model | use requested frontier path when available |

## Questions To Resolve Later

- Which provider/model mappings are available at implementation time?
- Which side-effectful actions require an automatic reasoning escalation?
- Can runtime reasoning effort be selected automatically, or does the host require manual model switching?
- Which OpenRouter or similar free models are actually available and capable at implementation time?
- Which Phase 6 capability records require strong/frontier routing before execution?
- Phase 7 pilot learning: before external side-effect pilots, approved Phase 6 workflows should likely be promoted into standalone capability notes so routing, approval, evidence, and rollback expectations are inspectable without rereading phase research.
- Phase 7 pilot learning: end-of-task continuity checks should verify state/handoff/plan/summary alignment and runtime-log presence when model routing or capability boundaries affect durable behavior.

## Not Blocking

This does not block Phase 6 start.

It should be reopened during Phase 6 capability design when side-effectful action records need routing requirements.
