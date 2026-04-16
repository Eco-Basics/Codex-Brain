# Pre-Phase 4 Alignment

Status: completed
Created: 2026-04-13
Related Requirements: `R5`, `R12`, `R13`, `R14`, `R16`, `R17`, `R19`
Related Phases: Phase 4, Phase 5, Phase 6, Phase 7

## Why This Exists

Before starting Phase 4, Mithun added several rough ideas that sharpen Codex Brain's intended evolution:

- apply the `/intent` idea-capture framework inside Codex Brain
- capture feedback about Codex Brain from inside the project and use it for self-improvement
- support scoped self-improvement research runs against qualified sources such as X or GitHub
- learn and profile Mithun's preferences over time
- support model-agnostic runtime behavior, defaulting to capable free models when appropriate and escalating to frontier models when explicitly requested or justified by task risk

This alignment checkpoint records how those ideas fit the current project contracts before Phase 4 daily-sync work begins.

## Alignment Decision

The ideas are consistent with the intent, but they must be routed through the existing memory, governance, and runtime contracts.

Codex Brain should become self-improving in a visible, proposal-driven way. It should not mutate its roadmap, memory model, or operating behavior invisibly.

Codex Brain may use multiple models, but durable behavior should be governed by documented project contracts, schemas, evidence links, verification checks, and explicit decisions, not by a specific model's implicit personality or memory.

## Decisions Captured

- `/intent` inside Codex Brain should be a workflow, not a new durable note type.
- Raw idea intake should still begin as `capture` unless it clearly routes through an existing canonical type.
- Project feedback should enter as captured evidence and normalize into evaluator notes, proposed upgrades, decisions, backlog items, or tasks.
- Self-evolution should follow: `feedback -> capture -> evaluation -> proposal -> decision/backlog/upgrade/task -> approved change`.
- Self-improvement research should be scoped to qualified source sets, not general web scraping by default.
- GitHub and X are acceptable candidate sources when explicitly scoped for a research run.
- X should be treated as weak signal or practitioner signal, not authority by itself.
- GitHub repositories, issues, discussions, docs, and release notes are stronger implementation evidence, but still require context and review.
- Preference learning should distinguish observed signals, inferred preferences, and confirmed preferences.
- Stable profile updates should require repeated evidence or explicit Mithun confirmation when consequential.
- Multiple-model routing should be resolved later through Phase 5 runtime design and Phase 6 capability governance.
- The default runtime direction may prefer capable free models through OpenRouter or similar services for low-risk work, with explicit frontier escalation for high-risk, ambiguous, high-blast-radius, or user-requested work.

## New Or Updated Artifacts

- `threads/self-evolution-and-feedback-loop.md`
- `threads/runtime-reasoning-and-capability-risk-routing.md`
- `threads/personal-operating-value-pilot.md`
- `backlog/scoped-self-improvement-research-runs.md`
- `phases/phase-4-daily-sync/CONTEXT.md`

## Phase 4 Implications

Phase 4 should treat the daily note as a daily operating surface, not merely a planner. `P4-T1` should consider sections or flows for:

- daily context
- priorities
- open loops
- internal schedule-like planning
- project feedback
- friction signals
- preference or profile candidates
- captures that may later normalize into tasks, decisions, profile updates, research, or synthesis

Daily notes should not silently update stable profile truth. They can surface candidate signals that later normalize through the Phase 3 post-ingestion workflow.

## Deferred Work

- Phase 5 should define model routing policy, including free-model defaults, frontier escalation, model-selection logs, and model-agnostic output contracts.
- Phase 6 should define capability records for self-improvement research runs and any side-effectful evaluator workflows.
- Phase 7 should pilot one real feedback/improvement loop only after the daily operating layer is usable.

## Not Changing Yet

- No new canonical note type is added.
- No new requirement is added yet; current requirements are sufficient for now.
- No external calendar integration is added.
- No general autonomous web scraping is approved.
- No hidden self-modification is allowed.
