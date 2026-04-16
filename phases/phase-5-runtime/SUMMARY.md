# Phase 5 Summary

Status: completed

## Completed

- Phase 5 artifact stubs created on 2026-04-13
- `P5-T1 - Define the first interaction surface` completed on 2026-04-14
- first interaction surface selected as a private VPS-hosted browser chat
- primary operating path now defined as `Mithun -> private VPS chat surface -> Codex Brain runtime -> markdown artifacts -> response in the same chat surface`
- channel ownership, supported first intents, reminder surfacing rules, session shape, response shape, non-primary surfaces, and anti-patterns recorded in `RESEARCH.md`
- `P5-T2 - Define the companion behavior contract` completed on 2026-04-14
- cofounder, coach, assistant, and friend are now defined as task lenses inside one companion, not separate bots, memories, personas, or permission models
- role-mode definitions, mode selection, switching rules, shared memory rules, truth-first behavior, permission consistency, preference/profile handling, persistence boundaries, model-routing boundaries, and conflict handling recorded in `RESEARCH.md`
- `P5-T3 - Define how the runtime loads active context` completed on 2026-04-14
- active context loading now uses bounded context packets rooted in runtime contracts, session anchors, explicit request context, active operating artifacts, owning notes, and evidence links
- context-loading rules, session anchors, request classes, operating-context order, link expansion, metadata filters, reminder/profile/project/research loading, session continuity, context budget rules, missing/conflicting-context handling, and anti-patterns recorded in `RESEARCH.md`
- `P5-T4 - Define how outputs are written back into the knowledge system` completed on 2026-04-14
- runtime outputs now route through three paths: ephemeral response, proposal pending confirmation, or durable writeback
- writeback classes, owner mapping, direct-write criteria, proposal and confirmation rules, evidence/provenance requirements, metadata updates, artifact-specific writeback rules, side-effect boundaries, response reporting, atomicity, and failure handling recorded in `RESEARCH.md`
- `P5-T5 - Define recurring background jobs` completed on 2026-04-14
- recurring jobs are now defined as local maintenance and candidate-generation loops, not notification infrastructure or autonomous side-effect execution
- v1 job list, triggers, allowed reads/outputs/writes, natural review boundaries, write permissions, reminder scan rules, idempotency, failure handling, and Phase 6 boundaries recorded in `RESEARCH.md`
- `P5-T6 - Define logs, traces, and inspectability artifacts` completed on 2026-04-14
- operational evidence is now owned by canonical `log` notes under `05-system/logs/`
- traces are structured entries inside log notes, not a new note type
- session logs, background run logs, failure logs, optional runtime audit indexes, trace IDs, context packet evidence, writeback evidence, proposal/confirmation evidence, reminder inspectability, restart recovery, privacy/noise rules, and Phase 6 evidence boundaries recorded in `RESEARCH.md`
- `P5-T7 - Define model and reasoning-effort routing` completed on 2026-04-14
- model routing now uses abstract tiers: `local-rules`, `economy`, `standard`, `strong`, `frontier`, and `second-pass`
- reasoning effort levels now cover `minimal`, `low`, `medium`, `high`, and `extra-high`
- routing dimensions, default routing table, escalation rules, verification gates, provider/cost policy, sensitive-context boundaries, role-mode routing, background-job routing, writeback routing, routing logs, user overrides, failure/fallback behavior, capability boundaries, and self-evolution routing recorded in `RESEARCH.md`

## Current Objective

- Phase 5 complete; prepare to continue into Phase 6 capability governance when ready

## Remaining Open

- none for Phase 5

## Current Finding

Phase 5 starts from the completed memory, ingestion, and daily operating contracts. The runtime layer should make Codex Brain available and persistent without weakening ownership boundaries, evidence links, role-mode unity, truth-first behavior, or capability governance.

`P5-T1` defines the first surface as one private VPS-hosted browser chat, reachable from desktop and mobile browsers. This is the v1 primary channel where Mithun talks to Codex Brain, asks for captures, daily syncs, priority reviews, reminder reviews, task/plan updates, decision support, and runtime status, and receives responses in the same channel.

The browser chat owns interaction, not truth. Durable state remains in the markdown artifacts defined by Phases 2 through 4. Obsidian is still the source of truth for long-lived memory, and chat transcripts do not replace capture, source, task, plan, project, decision, profile, log, or index notes.

Reminder and follow-up prompts now have a concrete primary channel: the private VPS browser chat. They should surface during explicit requests or natural review moments, not through unsolicited external notifications. Background checks are bounded by `P5-T5`, and external notifications or other side-effectful channels remain deferred to Phase 6 capability records.

`P5-T1` intentionally does not lock the final app stack, context-loading rules, writeback rules, background jobs, logging model, or model routing. Those are owned by `P5-T2` through `P5-T7`.

`P5-T2` defines the companion behavior contract. Codex Brain has one companion identity across role modes. Cofounder, coach, assistant, and friend are runtime task lenses that change functional emphasis, not memory context, truth standards, permission boundaries, or durable artifact ownership.

The shared contract is that every mode uses the same Obsidian-compatible markdown memory system, active-priorities model, truth-first standard, provenance expectations, confirmation rules, primary channel, and later model-routing policy. No mode may create role-specific durable memory silos, role-specific note types, role-specific permissions, or lower evidence requirements.

The role-mode defaults are now explicit: cofounder for project and strategy tradeoffs, coach for accountability and repeated friction, assistant for execution and organization, and friend for personal continuity while staying direct and truth-first. Permission remains capability-based rather than role-based, so assistant mode cannot silently execute side effects, cofounder mode cannot rewrite roadmap truth without decision discipline, coach mode cannot update profile truth from one signal, and friend mode cannot become agreement mode.

`P5-T3` defines active-context loading as a bounded packet assembled by ownership and current relevance. The runtime starts from a compact runtime contract, then loads session anchors such as today's daily note, Active Priorities, current weekly review, Schedule Outlook when relevant, and runtime logs as defined by `P5-T6`. It then expands through explicit user request context, owner notes, and evidence links only as needed.

The core loading rule is: load context by ownership and current relevance, not by broad semantic similarity alone. Active Priorities and Schedule Outlook provide visibility, but tasks, plans, projects, decisions, profile notes, research, sources, and captures own truth. Chat transcript history can help within a session, but durable recovery across sessions must come from markdown artifacts.

Context loading now has request classes for general conversation, capture, start-of-day sync, end-of-day review, priority review, reminder review, task update, plan update, project or roadmap decision, profile/preference question, research/synthesis, and runtime/admin questions. The runtime should load only what each class needs, expose important loaded basis when it affects a response, and ask when missing or conflicting context would affect a durable change.

`P5-T4` defines output persistence as a conservative three-way path: ephemeral response, proposal pending confirmation, or durable writeback. A chat response is not durable truth by itself. Durable truth exists only after the runtime creates or updates the correct markdown owner with evidence links, metadata updates, and confirmation when needed.

Direct writeback is allowed only when Mithun requested the write or the write is a low-risk consequence of the workflow, the owner is clear, required context was loaded, evidence is clear, the edit is additive or routine, and no consequential truth change is hidden in it. Consequential project, profile, runtime, capability, merge, archive, correction, deletion, or state-transition changes require confirmation or a proposal.

Writeback now has owner rules for captures, daily notes, tasks, plans, projects, decisions, profile, research, knowledge notes, indexes, capabilities, and logs. Indexes and dashboards can receive visibility updates, but they do not own truth. Daily notes can receive day-level context and review signals, but cross-day actions, stable profile facts, decisions, project truth, and synthesis must move to their canonical owners.

`P5-T5` defines recurring background jobs as bounded local maintenance and candidate-generation loops. Jobs may read markdown artifacts, prepare review candidates, initialize low-risk operating artifacts from templates, refresh visibility indexes when owners are clear, create proposals or review signals, and prepare prompts for the next primary-channel interaction. They may not send external notifications, contact people or agents, execute tools, resolve ambiguity, or change consequential durable truth.

The v1 job list includes runtime startup check, daily anchor preparation, reminder candidate scan, schedule visibility refresh, active-priorities staleness check, review-after scan, inbox triage scan, weekly review preparation, orphaned proposal scan, and runtime contract drift check. Implementation may combine jobs, but the behavioral boundaries remain.

Recurring jobs inherit P5-T4 writeback rules. Direct job writes are limited to low-risk cases such as blank daily/weekly templates, safe visibility refreshes, obvious review reasons, and daily review signals. Jobs prepare work for natural review moments; they do not replace start-of-day sync, end-of-day review, weekly review, profile confirmation, project decisions, model-routing policy, or Phase 6 capability governance.

`P5-T6` defines logs, traces, and inspectability artifacts. Operational evidence lives in canonical `log` notes under `05-system/logs/`. Traces are structured entries inside those logs, not a new durable note type, and optional audit dashboards are `index` notes that own visibility only.

The required evidence model now covers session logs, background run logs, failure logs, trace IDs, context packet summaries, artifact reads, writeback traces, proposal and confirmation status, reminder surfacing and suppression, partial-write recovery, restart recovery, privacy/noise rules, and routing-evidence fields used by `P5-T7`.

Logs explain what the runtime did, what context it loaded, what it wrote or proposed, what it suppressed, and what needs review. They do not replace chat transcripts, task/project/profile/decision owners, or capability records. Durable truth still belongs to the canonical owner notes defined in Phases 2 through 4.

`P5-T7` defines model and reasoning-effort routing. The runtime routes by consequence rather than by role-label or habit: routine preparation can use local rules and low-cost models when verification gates pass, while ambiguous, sensitive, multi-artifact, durable-truth-changing, runtime-shaping, profile-shaping, project-shaping, or capability-adjacent work escalates to stronger reasoning, second-pass review, proposal flow, or Mithun confirmation.

Exact provider and model names are not durable policy. The runtime should maintain a provider registry with tier mapping, context limits, structured-output reliability, privacy notes, cost/latency class, availability, fallback behavior, and last verified date. A model being free or cheap is not enough; it must satisfy the relevant artifact contract.

Routing must be logged when it materially affects behavior, especially for consequential writes, proposals, escalations, failures, sensitive-context routing, and capability-boundary encounters. Model choice never changes memory ownership, truth-first behavior, role-mode unity, writeback rules, confirmation requirements, or capability governance.

Phase 5 is now complete. The runtime layer has a primary interaction surface, one-companion behavior contract, context-loading rules, writeback rules, recurring-job boundaries, inspectability model, and model/reasoning routing policy.

## Intent-Level Task Summaries

- `P5-T1`: The first interaction surface exists to turn Codex Brain from a set of memory contracts into one usable companion path; Mithun talks to a private VPS-hosted browser chat, while durable truth stays in markdown and all later runtime behavior remains governed by explicit context, persistence, logging, and routing rules.
- `P5-T2`: The companion behavior contract exists to preserve one coherent companion across cofounder, coach, assistant, and friend modes; role modes change emphasis, not identity, memory, truth-first behavior, permission boundaries, confirmation rules, or durable artifact ownership.
- `P5-T3`: Active-context loading exists to make the private VPS chat continuous without relying on transcript memory or broad vault dumps; the runtime loads bounded context packets from session anchors, current operating artifacts, owning notes, metadata filters, and evidence links.
- `P5-T4`: Output persistence exists to turn useful runtime outputs into durable markdown without creating hidden memory drift; outputs either stay ephemeral, become proposals, or write to canonical owners with evidence, metadata, confirmation rules, and explicit reporting.
- `P5-T5`: Recurring background jobs exist to keep Codex Brain prepared without making it noisy or autonomous; jobs create local context, candidates, proposals, and safe visibility updates while leaving decisions, notifications, and side effects to governed review or later capability records.
- `P5-T6`: Logs, traces, and inspectability exist to make runtime behavior auditable across sessions and restarts; canonical log notes record context, reads, writes, proposals, jobs, reminders, suppressions, failures, and recovery state without becoming the source of durable truth.
- `P5-T7`: Model and reasoning-effort routing exists to match cost and depth to consequence; routine work can stay cheap when verified, while ambiguous, sensitive, durable, project-shaping, profile-shaping, runtime-shaping, or capability-adjacent work escalates and is logged.
