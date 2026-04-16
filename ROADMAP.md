# Intent 2 Project Init

Status: Active `/project-init`
Created: 2026-04-11
Source Intent: [docs/foundation/intent.md](docs/foundation/intent.md)
Framework Reference: [docs/foundation/framework-reference.md](docs/foundation/framework-reference.md)

## Purpose

Turn Intent 2 into a concrete project roadmap that can guide real implementation work.

This roadmap borrows a few useful ideas from GSD:

- separate project vision, requirements, roadmap, and current state
- keep a persistent state artifact for session continuity
- trace requirements into phases
- make each phase produce its own context, plan, verification, and summary artifacts

It does not borrow the full GSD command system or heavy workflow machinery.

## Done When

`/project-init` for Intent 2 is complete when:

- the project has a clear artifact model
- the roadmap is broken into executable phases
- each phase has atomic tasks and exit criteria
- requirement-to-phase traceability is explicit
- the next phase can start without reopening core intent questions

## Initial Project Truth

- the durable memory boundary is Obsidian-compatible markdown plus plain text
- URL sources are upstream conversion inputs and should become markdown before entering durable memory
- truth-first interaction applies across all functional roles
- role changes affect task emphasis, not tone
- autonomy is capability-based, not simply internal-versus-external
- calendar support in v1 is internal planning and artifact management, not external calendar integration
- the companion should become operational through staged slices rather than one large build
- role modes are one-companion perspectives, not separate memory, persona, or permission systems
- side-effectful actions are not operationally ready until their capability records exist

## GSD-Inspired Artifact Model

When the actual project repo or VPS workspace is created, use this top-level shape:

- `PROJECT.md`
  - short project vision and intent summary
- `REQUIREMENTS.md`
  - numbered requirements and constraints
- `ROADMAP.md`
  - current phased roadmap and sequencing
- `STATE.md`
  - current position, active phase, active task, blockers, and next action
- `SESSION-LOG.md`
  - chronological record of sessions, outcomes, artifacts touched, and next-step movement
- `HANDOFF.md`
  - latest resume packet for picking the project back up cleanly in the next session
- `backlog/`
  - ideas that are real but not yet scheduled
- `threads/`
  - investigations or workstreams that span multiple sessions
- `phases/`
  - one folder per roadmap phase

Reference templates for the control artifacts are owned by the framework workspace:

- `C:\Codex Documentation Home\templates\roadmap-artifacts\STATE.template.md`
- `C:\Codex Documentation Home\templates\roadmap-artifacts\SESSION-LOG.template.md`
- `C:\Codex Documentation Home\templates\roadmap-artifacts\HANDOFF.template.md`
- `C:\Codex Documentation Home\templates\roadmap-artifacts\UPGRADES.template.md`

Codex Brain owns the instantiated project artifacts, not the generic templates.

Each phase folder should contain:

- `CONTEXT.md`
  - local decisions, assumptions, and constraints for the phase
- `RESEARCH.md`
  - findings, options considered, and chosen direction
- `PLAN.md`
  - atomic tasks, dependencies, outputs, done-when
- `UPGRADES.md`
  - low-effort, high-value additions discovered during the phase, expressed as intent-linked upgrades with concrete project scenarios
- `VERIFICATION.md`
  - tests, checks, walkthrough expectations, and demo steps
- `SUMMARY.md`
  - what changed, what was learned, what remains open

## Requirement Set

Use these IDs in the project repo so phases and tasks stay traceable.

- `R1`: durable memory must remain markdown/text-only
- `R2`: Obsidian is the source of truth for long-lived memory
- `R3`: URL-based content must be converted into markdown before durable ingestion
- `R4`: the system must support direct text and markdown ingestion first
- `R5`: the companion must stay in sync with daily activities, schedules, priorities, and active context
- `R6`: interaction style is truth-first across all modes
- `R7`: the system must be VPS-hosted and operationally persistent
- `R8`: autonomy must be defined by explicit capability classes
- `R9`: v1 calendar support is internal planning and artifact management, not external calendar integration
- `R10`: tool and agent integrations must remain subordinate to the companion product
- `R11`: every meaningful slice must have execution evidence, verification evidence, and a walkthrough/demo path
- `R12`: the system should reduce friction in workflow and roadmap management over time
- `R13`: the knowledge base should operate at the edge of Mithun's topics, work, and curiosity
- `R14`: the project must support explicit cross-session continuity through session logs and handoff artifacts
- `R15`: Codex Brain must reference the operating-model framework in `C:\Codex Documentation Home` without owning or duplicating framework truth
- `R16`: long-lived memory updates must follow explicit invariants for provenance, recency, merge behavior, correction, archival, and conflict handling
- `R17`: side-effectful capabilities must have operational capability records before execution, including scope, approval mode, evidence requirements, and failure or rollback behavior
- `R18`: role modes must preserve one companion identity, shared memory context, stable permission boundaries, and truth-first interaction unless a later explicit design decision changes that
- `R19`: runtime design should route model and reasoning effort by task risk, ambiguity, and downstream blast radius

## Roadmap Rules

- every phase starts by creating or updating `CONTEXT.md`, `RESEARCH.md`, and `PLAN.md`
- every atomic task must include an explicit output and done-when condition
- every phase should capture low-effort, high-value additions in `UPGRADES.md`
- every upgrade entry must include:
  - the intent or requirement it strengthens
  - a concrete project scenario the upgrade improves
  - the proposed improvement
  - expected value
  - expected effort
  - whether it should be pulled into the current phase or deferred
- every phase must define its test and verification plan before implementation begins
- every phase ends with `SUMMARY.md` plus a demo, walkthrough, or handhold guide
- `/project-init` includes a deliberate second-pass intent review before execution-heavy phases begin
- every substantive session should end with updates to `STATE.md`, `SESSION-LOG.md`, and `HANDOFF.md`
- tasks that are real but not in the active phase go to `backlog/`
- investigations that cut across phases go to `threads/`
- `STATE.md` is the current-state source of truth once the actual project repo exists
- `HANDOFF.md` is the first resume document to read at the start of the next session

## State, Backlog, And Thread Model

### `STATE.md`

Should track:

- active phase
- active task
- phase status
- blockers
- open decisions
- latest completed work
- next concrete action

### `SESSION-LOG.md`

Use for:

- a chronological record of work sessions
- preserving how the roadmap moved over time
- quickly seeing what was done, what changed, and what remains open

Each session entry should include:

- session date or session ID
- active phase and active task during the session
- work completed
- artifacts created or updated
- decisions made
- blockers or unresolved questions
- next recommended action

### `HANDOFF.md`

Use for:

- the latest resume packet for the next session
- the minimum context needed to continue without rereading everything

It should include:

- current project status
- active phase
- active task
- required files to read first
- latest decisions that matter
- blockers
- immediate next steps
- any warnings about stale assumptions or partial work

### `backlog/`

Use for:

- ideas that should not be lost
- candidate integrations
- later-phase improvements
- deferred automation work

### `threads/`

Use for:

- investigations that last across sessions
- design questions that touch multiple phases
- experiments whose outputs may affect the roadmap later

## Session Continuity Protocol

### Start Of Session

Read in this order:

1. `HANDOFF.md`
2. `STATE.md`
3. active phase `SUMMARY.md`
4. active phase `PLAN.md`
5. relevant `threads/` entries or recent `SESSION-LOG.md` entries only if needed

### End Of Session

Before closing a substantive session:

1. update the active phase artifacts that changed
2. update `STATE.md`
3. append a new entry to `SESSION-LOG.md`
4. refresh `HANDOFF.md` so the next session can resume quickly

### Handoff Quality Bar

A handoff is good only if the next session can answer these immediately:

- where the project currently is
- what changed in the last session
- what file or phase to open first
- what the next concrete task is
- what remains uncertain or blocked

### `UPGRADES.md`

Use within each phase for:

- low-effort, high-value additions worth capturing before they are forgotten
- upgrades that sharpen the original intent in practical project terms
- scenario-level improvements such as "when Mithun does X, the system should also do Y because it reduces friction"

Each upgrade entry should include:

- upgrade ID
- linked requirement or intent statement
- project scenario
- upgrade description
- expected value
- expected effort
- adoption decision:
  - pull into current phase
  - defer to later phase
  - move to `backlog/`

## Roadmap

### Phase 0: Foundation And Artifact Spine

**Requirements:** `R2`, `R7`, `R8`, `R11`, `R14`, `R15`

**Goal**

Create the minimum project structure so implementation work has a durable home and a clear operating spine.

**Phase Artifacts**

- `phases/phase-0-foundation/CONTEXT.md`
- `phases/phase-0-foundation/RESEARCH.md`
- `phases/phase-0-foundation/PLAN.md`
- `phases/phase-0-foundation/UPGRADES.md`
- `phases/phase-0-foundation/VERIFICATION.md`
- `phases/phase-0-foundation/SUMMARY.md`

**Research Phase**

- review the resolved intent and approved capability matrix
- inspect the VPS planning documents for already-set constraints
- define the boundary between project repo, VPS runtime, and Obsidian vault

**Implement Atomic Tasks**

- `P0-T1` define the actual project root and ownership boundaries
  - output: written project boundary definition
  - done when: repo, vault, and runtime boundaries are unambiguous
- `P0-T2` scaffold the top-level artifact model
  - output: `PROJECT.md`, `REQUIREMENTS.md`, `ROADMAP.md`, `STATE.md`, `SESSION-LOG.md`, `HANDOFF.md`, `backlog/`, `threads/`, `phases/`, plus reference templates for control artifacts
  - done when: a fresh session can find all project-control artifacts immediately
- `P0-T3` define the single primary communication channel
  - output: communication-channel rule in project docs or explicit carry-forward decision to runtime design
  - done when: the companion-to-Mithun interaction path is either explicit or intentionally assigned to Phase 5 runtime definition
- `P0-T4` define the session log and handoff protocol
  - output: written session continuity protocol and artifact expectations
  - done when: the project can survive multi-day pauses without losing roadmap context
- `P0-T5` define the operating-model framework reference
  - output: local framework-reference document pointing to `C:\Codex Documentation Home`
  - done when: Codex Brain can access framework guidance across sessions without duplicating framework truth
- `P0-T6` define the documentation folders for architecture, workflows, decisions, and operations
  - output: folder structure and purpose summary
  - done when: new docs have an obvious home

**Test**

- confirm the artifact tree exists and is internally consistent
- confirm the project can be understood without chat history

**Verify Results And Demo/Walkthrough/Handhold Guide**

- walkthrough the project tree
- explain what each control artifact is for
- handhold guide: how to resume the project from `HANDOFF.md` and `STATE.md`

**Phase Exit Gate**

- the project has a durable artifact spine
- there is one obvious next phase

### Phase 1: Intent Revalidation And Assumption Audit

**Requirements:** `R1`, `R2`, `R5`, `R6`, `R8`, `R11`, `R12`, `R13`, `R14`, `R16`, `R17`, `R18`, `R19`

**Goal**

Rerun the full intent inside `/project-init` with a fresh pass so hidden assumptions, weak requirements, or vague success criteria are caught before deeper planning and implementation.

**Phase Artifacts**

- `phases/phase-1-intent-revalidation/CONTEXT.md`
- `phases/phase-1-intent-revalidation/RESEARCH.md`
- `phases/phase-1-intent-revalidation/PLAN.md`
- `phases/phase-1-intent-revalidation/UPGRADES.md`
- `phases/phase-1-intent-revalidation/VERIFICATION.md`
- `phases/phase-1-intent-revalidation/SUMMARY.md`

**Research Phase**

- reread the full intent as if it were being encountered fresh
- inspect the resolved defaults for hidden assumptions or contradictions
- identify areas where confidence is low, phrasing is vague, or implementation consequences are unclear

**Implement Atomic Tasks**

- `P1-T1` rerun the intent interview from the top
  - output: second-pass intent review notes
  - done when: the major goals, constraints, and success criteria have been challenged and reread intentionally
- `P1-T2` identify assumptions, gaps, and ambiguous phrases
  - output: assumption-and-gap list
  - done when: unclear or risky parts of the intent are explicit
- `P1-T3` compare first-pass and second-pass intent conclusions
  - output: delta summary of what changed and what held
  - done when: the project has a written record of what survived fresh scrutiny
- `P1-T4` tighten the requirement set and roadmap implications
  - output: requirement or roadmap updates if needed
  - done when: downstream phases reflect the corrected intent
- `P1-T5` mark any unresolved cross-phase questions as threads or backlog items
  - output: `threads/` or `backlog/` entries
  - done when: open questions have a home without blocking the roadmap unnecessarily
- `P1-T6` create or refine the handoff reading order for the project
  - output: validated resume protocol
  - done when: intent reruns and roadmap reviews can resume cleanly across sessions

**Test**

- confirm the rerun of intent produces either validated assumptions or concrete corrections
- confirm there are no major contradictions between the intent doc, requirements, and roadmap
- confirm downstream phases still make sense after the review

**Verify Results And Demo/Walkthrough/Handhold Guide**

- walkthrough the second-pass findings
- explain what assumptions were confirmed, changed, or deferred
- handhold guide: how to rerun intent later without restarting the whole project from scratch

**Phase Exit Gate**

- the intent has survived a second-pass review with explicit changes or explicit confirmation
- the roadmap is trusted enough to begin deeper project-definition work

### Phase 2: Requirements And Knowledge Model

**Requirements:** `R1`, `R2`, `R4`, `R5`, `R13`, `R16`

**Goal**

Define the knowledge model, note taxonomy, and durable-memory invariants so the system compounds context instead of drifting.

**Phase Artifacts**

- `phases/phase-2-knowledge-model/CONTEXT.md`
- `phases/phase-2-knowledge-model/RESEARCH.md`
- `phases/phase-2-knowledge-model/PLAN.md`
- `phases/phase-2-knowledge-model/UPGRADES.md`
- `phases/phase-2-knowledge-model/VERIFICATION.md`
- `phases/phase-2-knowledge-model/SUMMARY.md`

**Research Phase**

- review the Karpathy wiki pattern and adapt only the parts that fit this project
- inspect how Obsidian handles notes, metadata, links, dashboards, and indexes
- define the minimum note taxonomy needed for v1

**Implement Atomic Tasks**

- `P2-T1` define canonical note types
  - output: note-type list with purpose and rules
  - done when: every core knowledge artifact has one canonical home
- `P2-T2` define folder or namespace conventions
  - output: vault layout for raw capture, synthesis, entities, projects, logs, and planning
  - done when: new notes can be placed without guesswork
- `P2-T3` define metadata conventions
  - output: required metadata fields for status, source, recency, and priority
  - done when: notes can be filtered and related consistently
- `P2-T4` define task, plan, daily-note, and research-note relationships
  - output: relationship rules and examples
  - done when: planning and knowledge artifacts can coexist cleanly
- `P2-T5` define update invariants for long-lived memory
  - output: rules for provenance, recency, safe edits, merges, correction, conflict handling, normalization, and archival
  - done when: durable memory can be updated without schema drift or provenance loss

**Test**

- create a small sample vault slice using the conventions
- test `raw -> linked note -> synthesis`
- test whether daily activity and project knowledge coexist without schema collisions

**Verify Results And Demo/Walkthrough/Handhold Guide**

- demo an end-to-end knowledge flow
- explain how Mithun would browse and edit the vault manually
- handhold guide: how new information becomes durable memory

**Phase Exit Gate**

- the knowledge contract is specific enough to support ingestion work

### Phase 3: Ingestion And Normalization

**Requirements:** `R1`, `R3`, `R4`, `R13`

**Goal**

Make the first ingestion flows operational while preserving the strict markdown/text memory boundary.

**Phase Artifacts**

- `phases/phase-3-ingestion/CONTEXT.md`
- `phases/phase-3-ingestion/RESEARCH.md`
- `phases/phase-3-ingestion/PLAN.md`
- `phases/phase-3-ingestion/UPGRADES.md`
- `phases/phase-3-ingestion/VERIFICATION.md`
- `phases/phase-3-ingestion/SUMMARY.md`

**Research Phase**

- inspect the Obsidian web clipper workflow and output shape
- determine how direct text input and URL-based input should land in the vault
- decide what normalization must happen before content is durable

**Implement Atomic Tasks**

- `P3-T1` define direct text-to-note ingestion
  - output: direct capture flow and storage conventions
  - done when: pasted text lands in the right place with the right structure
- `P3-T2` define markdown-file ingestion
  - output: markdown import flow and normalization rule
  - done when: external markdown can enter the vault without manual cleanup
- `P3-T3` define URL-to-markdown ingestion for supported web URLs
  - output: clipper-based URL flow
  - done when: supported URLs can be converted predictably
- `P3-T4` define URL-to-markdown ingestion for YouTube and X links
  - output: source-specific handling rules
  - done when: those links produce normalized markdown artifacts
- `P3-T5` define naming and source-link conventions
  - output: storage and naming rules for ingested notes
  - done when: source provenance is preserved consistently
- `P3-T6` define post-ingestion normalization
  - output: cleanup and promotion flow into the knowledge model
  - done when: ingested artifacts do not remain raw forever by accident

**Test**

- ingest one direct text note
- ingest one markdown file
- ingest one supported web URL
- ingest one YouTube or X URL
- test unsupported or malformed URL handling

**Verify Results And Demo/Walkthrough/Handhold Guide**

- demo text capture
- demo URL capture
- explain where successful and failed ingestion results appear
- handhold guide: how to capture an idea, article, or link

**Phase Exit Gate**

- the first ingestion flows work without violating the memory contract

### Phase 4: Daily Sync, Planning, And Priority

**Requirements:** `R5`, `R9`, `R12`, `R13`

**Goal**

Make the companion useful in day-to-day operation by keeping plans, priorities, and active context current.

**Phase Artifacts**

- `phases/phase-4-daily-sync/CONTEXT.md`
- `phases/phase-4-daily-sync/RESEARCH.md`
- `phases/phase-4-daily-sync/PLAN.md`
- `phases/phase-4-daily-sync/UPGRADES.md`
- `phases/phase-4-daily-sync/VERIFICATION.md`
- `phases/phase-4-daily-sync/SUMMARY.md`

**Research Phase**

- study Mithun's daily rhythm and planning habits
- define what "daily sync" means operationally
- determine the minimum cadence for daily, weekly, and priority surfaces

**Implement Atomic Tasks**

- `P4-T1` define the daily-note structure
  - output: daily sync template and update rules
  - done when: the system can maintain a consistent day-level artifact
- `P4-T2` define the weekly review or synthesis artifact
  - output: weekly review structure
  - done when: week-level synthesis is consistent and lightweight
- `P4-T3` define the active priorities surface
  - output: priority dashboard or note model
  - done when: current priorities are always visible
- `P4-T4` define task and plan state transitions
  - output: promote/defer/close rules
  - done when: planning state changes are explicit
- `P4-T5` define internal calendar-like planning artifacts
  - output: local calendar/planning structure
  - done when: schedule awareness exists without external calendar integration
- `P4-T6` define reminder and follow-up behavior in the primary channel
  - output: reminder rules and boundaries
  - done when: follow-ups reduce friction instead of creating noise

**Test**

- simulate one day through the sync flow
- simulate one week through review and reprioritization
- test whether priority changes remain visible and understandable

**Verify Results And Demo/Walkthrough/Handhold Guide**

- walkthrough a daily sync cycle
- walkthrough how priorities are surfaced and revised
- handhold guide: how the companion stays aligned with ongoing work

**Phase Exit Gate**

- the planning layer is useful enough to support a real pilot

### Phase 5: Companion Runtime And Persistence

**Requirements:** `R5`, `R6`, `R7`, `R11`, `R18`, `R19`

**Goal**

Define the first operational runtime surface through which the companion stays available from the VPS.

**Phase Artifacts**

- `phases/phase-5-runtime/CONTEXT.md`
- `phases/phase-5-runtime/RESEARCH.md`
- `phases/phase-5-runtime/PLAN.md`
- `phases/phase-5-runtime/UPGRADES.md`
- `phases/phase-5-runtime/VERIFICATION.md`
- `phases/phase-5-runtime/SUMMARY.md`

**Research Phase**

- define the minimum runtime behavior needed before locking a stack
- identify the first interaction surface, primary communication channel, session model, and background-loop expectations
- define how role modes preserve one companion identity and shared context
- define how runtime chooses model or reasoning effort by task risk
- determine what state must persist between interactions

**Implement Atomic Tasks**

- `P5-T1` define the first interaction surface
  - output: runtime surface and primary communication-channel definition
  - done when: Mithun-to-companion interaction has one primary operating path
- `P5-T2` define the companion behavior contract
  - output: rules for shared memory context, stable truth-first behavior, role-mode switching, and permission consistency
  - done when: cofounder, coach, assistant, and friend modes cannot accidentally become separate companion identities
- `P5-T3` define how the runtime loads active context
  - output: context-loading rules
  - done when: recent notes, priorities, and plans can be recovered predictably
- `P5-T4` define how outputs are written back into the knowledge system
  - output: persistence rules
  - done when: runtime outputs produce durable artifacts
- `P5-T5` define recurring background jobs
  - output: background-job list and trigger conditions
  - done when: recurring work is explicit and bounded
- `P5-T6` define logs, traces, and inspectability artifacts
  - output: operational evidence model
  - done when: the runtime can be inspected after the fact
- `P5-T7` define model and reasoning-effort routing
  - output: routing rules by task risk, ambiguity, role mode, capability class, and downstream blast radius
  - done when: routine work, deep reasoning work, and high-risk decisions have explicit runtime routing expectations

**Test**

- simulate several interactions across a day
- test restart recovery
- test whether outputs land in the correct local artifacts
- test whether different role modes preserve shared context and permission boundaries
- test reasoning-effort routing against routine, ambiguous, and high-risk task examples

**Verify Results And Demo/Walkthrough/Handhold Guide**

- demo an end-to-end interaction loop
- explain what persists across restarts
- handhold guide: how to use the first VPS-hosted companion surface

**Phase Exit Gate**

- the companion has a usable first runtime loop with durable state

### Phase 6: Capability Boundary And Explicit Actions

**Requirements:** `R6`, `R8`, `R10`, `R11`, `R12`, `R17`, `R19`

**Goal**

Operationalize the approved autonomy model so the system can act within clear boundaries without collapsing into vague automation.

**Phase Artifacts**

- `phases/phase-6-capabilities/CONTEXT.md`
- `phases/phase-6-capabilities/RESEARCH.md`
- `phases/phase-6-capabilities/PLAN.md`
- `phases/phase-6-capabilities/UPGRADES.md`
- `phases/phase-6-capabilities/VERIFICATION.md`
- `phases/phase-6-capabilities/SUMMARY.md`

**Research Phase**

- review the approved capability matrix from the intent
- identify which GitHub, API, deployment, and agent workflows should exist first
- separate "allowed now" from "allowed if explicitly defined"
- separate directionally approved capability categories from operationally ready capability records

**Implement Atomic Tasks**

- `P6-T1` define the first GitHub workflows
  - output: approved GitHub actions and evidence requirements
  - done when: project GitHub work is explicit and bounded
- `P6-T2` define the first automation and webhook workflows
  - output: pre-defined automation catalog
  - done when: allowed automations have a written contract
- `P6-T3` define the first explicitly-defined mutating API workflows
  - output: API capability records
  - done when: allowed mutating calls are not vague
- `P6-T4` define the structure for approving a new capability
  - output: capability-definition template covering scope, trigger conditions, approval mode, evidence, failure behavior, and rollback expectations
  - done when: new side-effectful actions cannot be added without an explicit operational record
- `P6-T5` define initial rules for interacting with other agents
  - output: agent interaction rules
  - done when: agent communication is explicit and governed
- `P6-T6` define logs and evidence for side-effectful actions
  - output: action-audit and rollback-evidence rules
  - done when: each allowed side-effectful action leaves inspectable evidence and has defined failure handling

**Test**

- dry run at least one approved GitHub workflow
- dry run at least one automation or webhook workflow
- test that disallowed actions remain explicitly out of scope
- test that a directionally approved but undefined side-effectful action is blocked until a capability record exists

**Verify Results And Demo/Walkthrough/Handhold Guide**

- walkthrough one allowed capability from request to logged result
- explain how a new capability becomes explicitly defined
- handhold guide: how to add a new allowed automation safely

**Phase Exit Gate**

- the autonomy model is operational enough for a real pilot

### Phase 7: Integrated Pilot And Retrospective

**Requirements:** `R5`, `R7`, `R11`, `R12`, `R13`, `R17`

**Goal**

Run one real end-to-end workflow and judge whether the system is reducing friction in practice.

**Phase Artifacts**

- `phases/phase-7-pilot/CONTEXT.md`
- `phases/phase-7-pilot/RESEARCH.md`
- `phases/phase-7-pilot/PLAN.md`
- `phases/phase-7-pilot/UPGRADES.md`
- `phases/phase-7-pilot/VERIFICATION.md`
- `phases/phase-7-pilot/SUMMARY.md`

**Research Phase**

- choose the real workflow that best exercises memory, interaction, planning, and one approved capability
- define pilot success criteria before running it
- identify likely manual-rescue points in advance
- confirm the approved capability has an operational capability record before running the pilot

**Implement Atomic Tasks**

- `P7-T1` run one real workflow end to end
  - output: real run artifacts
  - done when: one complete workflow finishes with durable outputs
- `P7-T2` capture notes, plans, logs, and resulting knowledge changes
  - output: pilot evidence package
  - done when: the run can be audited after the fact
- `P7-T3` document friction and rescue points
  - output: pilot friction log
  - done when: weak spots are explicit
- `P7-T4` convert recurring friction into candidate improvements
  - output: backlog items, thread entries, or rule proposals
  - done when: learning from the pilot is captured structurally

**Test**

- confirm the pilot completed using the standard lifecycle
- confirm execution, testing, and verification evidence exists
- confirm the pilot can be understood from project artifacts alone

**Verify Results And Demo/Walkthrough/Handhold Guide**

- demo the complete workflow from input to durable outcome
- walkthrough the artifacts generated during the run
- handhold guide: how to repeat the pilot and judge whether it is actually helping

**Phase Exit Gate**

- the project has real evidence about whether the roadmap is reducing friction

## Implementation Roadmap

The `/project-init` roadmap above defines the product, memory model, runtime contracts, capability boundaries, and pilot evidence. It does not finish the project. Implementation starts here.

Implementation should not reopen the core intent unless evidence forces it. The build should move in thin, working slices: first local runtime, then private chat, then governed writeback, then operating workflows, then ingestion, then external capabilities.

Every implementation phase must end with an intent-level summary in its `SUMMARY.md`. The intent-level summary should explain, in product terms, how the implemented slice advances Codex Brain's core purpose: a VPS-hosted, markdown-grounded, truth-first companion with explicit capability boundaries and durable cross-session continuity.

Implementation phase summaries must answer:

- what usable capability now exists
- which original requirements it strengthens
- how it preserves the markdown/text memory boundary
- how it preserves truth-first behavior and capability governance
- what friction it reduces for Mithun
- what remains intentionally out of scope

### Phase 8: V0 Runtime Foundation

**Requirements:** `R1`, `R2`, `R7`, `R11`, `R14`, `R16`, `R19`

**Goal**

Create the actual runtime project skeleton and prove it can read and write the markdown brain safely.

**Phase Artifacts**

- `phases/phase-8-v0-runtime/CONTEXT.md`
- `phases/phase-8-v0-runtime/RESEARCH.md`
- `phases/phase-8-v0-runtime/PLAN.md`
- `phases/phase-8-v0-runtime/UPGRADES.md`
- `phases/phase-8-v0-runtime/VERIFICATION.md`
- `phases/phase-8-v0-runtime/SUMMARY.md`

**Implement Atomic Tasks**

- `P8-T1` choose the implementation stack and repo/app layout
  - output: stack decision and project structure
  - done when: the runtime has a clear code home, package layout, config shape, and local run command
- `P8-T2` scaffold the runtime app
  - output: runnable local application skeleton
  - done when: a health check or CLI command runs successfully
- `P8-T3` implement the markdown vault adapter
  - output: read/list/write helpers for markdown files with frontmatter preservation
  - done when: tests can read and update sample artifacts without corrupting metadata
- `P8-T4` implement basic artifact discovery
  - output: loader for `HANDOFF.md`, `STATE.md`, active phase files, logs, and configured paths
  - done when: the runtime can produce a bounded context manifest from this workspace
- `P8-T5` implement local writeback safety primitives
  - output: dry-run, diff/preview, append-correction, and write-result records
  - done when: local writeback can be tested without external side effects
- `P8-T6` add baseline tests and developer commands
  - output: test suite and documented local commands
  - done when: install, run, lint/typecheck, and test commands are documented and pass locally

**Test**

- run the local app or CLI health check
- run vault adapter tests on fixture markdown
- run a dry-run writeback and inspect the preview
- verify no external side-effect capability is reachable

**Phase Exit Gate**

- the project has a real runnable runtime foundation that can inspect and safely write local markdown artifacts

### Phase 9: Context Packet And Model Routing Engine

**Requirements:** `R5`, `R6`, `R11`, `R14`, `R18`, `R19`

**Goal**

Implement the runtime loop that turns a user request into a bounded context packet and model route.

**Implement Atomic Tasks**

- `P9-T1` implement request classification
  - output: request class labels for capture, daily sync, priority review, task update, decision support, runtime/admin, and general conversation
  - done when: fixture prompts route to expected request classes
- `P9-T2` implement context packet assembly
  - output: context packet object with request, runtime contract, active artifacts, owners, evidence, and omissions
  - done when: packets are reproducible and bounded
- `P9-T3` implement model-tier routing configuration
  - output: provider/model registry shape using abstract tiers
  - done when: runtime can choose a configured route without hardcoding durable policy
- `P9-T4` implement routing logs
  - output: route evidence in runtime logs when routing materially affects durable behavior
  - done when: high-risk or capability-adjacent routes leave inspectable evidence
- `P9-T5` implement response shell
  - output: model response path with assumptions, artifact links, and confirmation prompts
  - done when: a runtime/admin request can produce a response from a context packet

**Phase Exit Gate**

- the runtime can classify a request, build a bounded context packet, choose a model route, and produce/log a response

### Phase 10: Private Chat Surface V0

**Requirements:** `R5`, `R6`, `R7`, `R11`, `R12`, `R14`, `R18`

**Goal**

Build the first private browser chat surface that talks to the runtime.

**Implement Atomic Tasks**

- `P10-T1` scaffold the private chat UI
  - output: local browser chat interface
  - done when: Mithun can send a message and see a response
- `P10-T2` connect chat to the runtime request loop
  - output: request -> context -> route -> response path
  - done when: runtime/admin and general conversation requests work end to end
- `P10-T3` add session logging
  - output: canonical runtime session log entries
  - done when: every meaningful chat session has trace IDs and artifact links
- `P10-T4` add VPS-ready configuration
  - output: environment/config pattern for private deployment
  - done when: local config can be promoted to VPS without code changes
- `P10-T5` add authentication or private-access guard
  - output: minimum private access protection
  - done when: the chat surface is not accidentally public

**Phase Exit Gate**

- the first private chat loop works locally and is ready for VPS deployment hardening

### Phase 11: Durable Writeback, Logs, And Capability Records

**Requirements:** `R8`, `R11`, `R14`, `R16`, `R17`, `R19`

**Goal**

Turn Phase 5 and Phase 6 governance into implemented writeback, logging, and standalone capability records.

**Implement Atomic Tasks**

- `P11-T1` create standalone capability notes for approved v1 workflows
  - output: `05-system/capabilities/` records
  - done when: internal log mutation, local writeback, and approved GitHub workflow records exist as inspectable notes
- `P11-T2` implement action-audit entry generation
  - output: structured action entries in canonical runtime logs
  - done when: local writebacks record trigger, capability, guard checks, result, verification, and correction path
- `P11-T3` implement confirmation/proposal flow
  - output: proposal versus direct-write behavior
  - done when: ambiguous or consequential writes stop for confirmation instead of mutating truth
- `P11-T4` implement rollback/correction baselines
  - output: append-correction and optional pre-write snapshots
  - done when: local writeback has a realistic correction path
- `P11-T5` implement end-of-task continuity checks
  - output: automated or scripted consistency checks for state, handoff, plan, summary, and logs
  - done when: stale active-task references are detected before closeout

**Phase Exit Gate**

- the runtime can safely propose or perform governed local markdown writeback with inspectable logs and capability records

### Phase 12: Operating Workflow V0

**Requirements:** `R5`, `R9`, `R11`, `R12`, `R14`, `R16`, `R18`

**Goal**

Implement the first useful daily operating workflows inside the private chat without external notifications or calendar mutation.

**Implement Atomic Tasks**

- `P12-T1` implement start-of-day sync
  - output: daily note, active priorities, schedule outlook, and reminders loaded into a usable prompt
  - done when: the runtime can produce a start-of-day response with owner links
- `P12-T2` implement priority review
  - output: Active Priorities read/refresh proposal path
  - done when: priority visibility updates are separated from owner truth changes
- `P12-T3` implement reminder review
  - output: one-to-three reminder surfacing in the primary channel
  - done when: surfaced reminders respect noise and `Last surfaced` rules
- `P12-T4` implement task/plan update proposals
  - output: governed task/plan state transition flow
  - done when: safe updates write to owners and ambiguous updates become proposals
- `P12-T5` implement end-of-day review
  - output: daily closeout and carry-forward proposals
  - done when: open loops and review signals are captured without silently changing durable truth

**Phase Exit Gate**

- the private chat can run a useful daily operating loop over markdown artifacts

### Phase 13: Ingestion V0

**Requirements:** `R1`, `R2`, `R3`, `R4`, `R11`, `R13`, `R16`

**Goal**

Implement the first ingestion workflows for direct text and markdown files, with URL/web clipper handling kept bounded.

**Implement Atomic Tasks**

- `P13-T1` implement direct text capture
  - output: `capture` note creation path
  - done when: raw input is preserved and classification ambiguity is explicit
- `P13-T2` implement markdown file ingestion
  - output: imported markdown capture/source path
  - done when: upstream frontmatter is preserved but not blindly trusted
- `P13-T3` implement inbox review routing
  - output: `00-inbox/review/` and `00-inbox/unclassified/` paths
  - done when: cleanup and classification conflicts do not become false durable truth
- `P13-T4` implement supported URL source intake stub
  - output: source note creation from already-converted markdown or Web Clipper output
  - done when: URL sources preserve `source_ref` and source scope
- `P13-T5` implement post-ingestion normalization proposals
  - output: proposal path from captures/sources to tasks, concepts, research, or decisions
  - done when: normalization never promotes every interesting sentence by default

**Phase Exit Gate**

- Codex Brain can ingest direct text and markdown safely into the durable markdown boundary

### Phase 14: External Capability Pilot And Deployment Hardening

**Requirements:** `R7`, `R8`, `R10`, `R11`, `R12`, `R14`, `R17`, `R19`

**Goal**

Deploy the runtime privately and run one approved external-capability pilot after standalone capability records exist.

**Implement Atomic Tasks**

- `P14-T1` deploy the private chat runtime to the VPS
  - output: private reachable deployment
  - done when: Mithun can use the chat from a browser and logs persist
- `P14-T2` implement provider registry refresh
  - output: current model/provider registry with last-verified metadata
  - done when: routing can use configured provider records safely
- `P14-T3` implement GitHub read/triage integration
  - output: governed GitHub read workflow
  - done when: the runtime can inspect a target repo/PR/issue and summarize evidence without mutation
- `P14-T4` run a draft-only GitHub pilot
  - output: draft response or PR text without posting
  - done when: GitHub evidence becomes a local proposal with no external side effect
- `P14-T5` optionally run a draft-PR publish pilot
  - output: branch/draft PR only if explicit approval, target, verification, and rollback path are present
  - done when: external mutation is logged, verified, and correctable

**Phase Exit Gate**

- the runtime is privately deployed and has completed one governed external-capability pilot without broadening autonomy

## Known Non-Goals For Project Init

- do not lock the final stack prematurely
- do not overdesign multi-agent orchestration before the core companion loop works
- do not broaden ingestion beyond markdown and text at the durable boundary
- do not add external publishing, billing, or SaaS account control

## Verification Notes

This project-init artifact is a roadmap scaffold. Verification is structural:

- the artifact model is explicit
- requirements are traceable into phases
- each phase has atomic tasks, tests, and verification
- state, backlog, and thread handling are defined
- the next real phase can be selected without reopening the whole intent
