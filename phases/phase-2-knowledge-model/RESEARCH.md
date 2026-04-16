# Phase 2 Research

## Sources To Review

- `docs/foundation/intent.md`
- `REQUIREMENTS.md`
- `ROADMAP.md`
- `phases/phase-1-intent-revalidation/RESEARCH.md`

## Research Focus

- canonical note types
- Obsidian-compatible folder or namespace conventions
- metadata fields for source, status, recency, and priority
- relationships between tasks, plans, daily notes, research notes, entities, concepts, and synthesis
- durable-memory invariants for provenance, recency, safe edits, merges, corrections, conflicts, normalization, and archival

## P2-T1 Canonical Note Types

Date: 2026-04-13

### Decision

Codex Brain v1 should use a small set of canonical note types that cover raw capture, durable knowledge, personal operating context, planning, and control records without creating source-specific or role-specific taxonomies.

This list is intentionally type-level only. Folder names belong to `P2-T2`; metadata fields belong to `P2-T3`; relationship rules belong to `P2-T4`; update invariants belong to `P2-T5`.

### Selection Principles

- every durable artifact should have one obvious canonical type
- direct text and markdown ingestion should not require media-specific note types
- external sources become markdown before durable ingestion, then use source-backed note types
- daily activity can reference durable knowledge, but transient daily context should not silently become long-lived truth
- role modes should not create separate note families; one companion uses shared memory
- capability and action records need a canonical home before later autonomy work makes them operational
- if a note's canonical type is ambiguous or in conflict, ask Mithun to categorize it or confirm the proposed classification before storing it as durable memory

### Canonical Types

| Type | Purpose | Rules |
| --- | --- | --- |
| `capture` | Raw or lightly cleaned direct text/markdown input from Mithun or an approved intake path. | Preserve original wording when useful; do not treat as synthesized truth; must point to downstream notes when promoted or split. |
| `source` | Markdown representation of an external source after conversion, such as an article, transcript, clipped web page, book excerpt, or imported document. | Keep source identity and provenance visible; do not create separate `youtube`, `x`, `web`, or `book` durable types; source-specific handling belongs to ingestion. |
| `entity` | Durable page for a person, organization, product, tool, place, project-adjacent system, or named artifact. | One entity per real-world referent; distinguish facts from interpretations; link back to supporting source, capture, research, or decision notes. |
| `concept` | Durable page for an idea, framework, pattern, question, theme, principle, or reusable mental model. | One central concept per note; include aliases or related concepts as links; avoid becoming a broad synthesis page. |
| `synthesis` | Evolving wiki-style integration across captures, sources, entities, concepts, projects, and research. | State current best understanding; cite or link supporting notes; record uncertainty rather than flattening conflicts; update through `P2-T5` invariants. |
| `research` | Bounded investigation with question, method, findings, alternatives, and unresolved issues. | Keep investigation evidence and reasoning trace together; promote stable conclusions into synthesis, concept, entity, project, or decision notes. |
| `project` | Durable page for an active or archived project, outcome, venture, implementation effort, or major workstream. | Own project context, goals, status, links, and current truth; plans and tasks remain separate note types. |
| `plan` | Time-bound or strategy-bound plan that organizes work, priorities, schedules, milestones, or execution sequence. | Convert intent into structure; link to projects, daily notes, tasks, and decisions; do not store unrelated research detail. |
| `task` | Concrete action, open loop, commitment, or follow-up that can be completed, deferred, delegated, or cancelled. | Keep action state explicit; link to the project, plan, daily note, or source that created it; avoid using tasks as knowledge storage. |
| `daily` | Daily operating note for schedule, active context, rolling memory, priorities, open loops, and brief logs. | Treat as a working surface; stable facts must be promoted to durable note types; avoid making daily notes the only home for important knowledge. |
| `profile` | Durable personal operating context for Mithun, including confirmed preferences, standing goals, recurring constraints, working agreements, and long-lived priorities. | Store only stable or explicitly confirmed context; transient mood or day-specific context belongs in daily notes until it proves durable. |
| `decision` | Durable decision record with decision, date, context, options considered, rationale, owner, and revisit conditions. | Use for project, memory-model, capability, and product decisions; link to affected notes; corrections should append or supersede rather than erase rationale. |
| `capability` | Operational record for a tool, automation, agent connection, or side-effectful action class. | Define scope, approval mode, evidence, and failure behavior before use; detailed capability schema is deferred to Phase 6, but the type exists now. |
| `log` | Chronological audit trail for sessions, runs, imports, sync events, maintenance, or notable system activity. | Record what happened and where evidence lives; do not use logs as the only location for decisions, tasks, or durable knowledge. |
| `index` | Navigation, dashboard, map-of-content, or curated entry point into a set of notes. | Organize access paths; should not become the canonical home for facts; link outward to the notes that own the truth. |

### Canonical Home Map

| Artifact | Canonical Type |
| --- | --- |
| Direct typed note, pasted thought, raw markdown drop | `capture` |
| Converted URL, transcript, clipped page, imported document | `source` |
| Person, company, tool, product, organization, named system | `entity` |
| Idea, pattern, framework, question, principle | `concept` |
| Current best understanding across many notes | `synthesis` |
| Investigation or comparison | `research` |
| Workstream, venture, implementation effort | `project` |
| Roadmap, weekly plan, execution sequence, schedule model | `plan` |
| Action item, commitment, follow-up, open loop | `task` |
| Day view, rolling context, schedule notes, daily priorities | `daily` |
| Mithun's stable preferences, priorities, constraints, operating agreements | `profile` |
| Choice with rationale and revisit rules | `decision` |
| Tool or side-effectful action permission record | `capability` |
| Session, run, import, sync, maintenance, audit event | `log` |
| Dashboard, map of content, curated navigation page | `index` |

### Explicit Non-Types For V1

- role-specific note types such as `coach`, `cofounder`, `assistant`, or `friend`
- media-specific durable note types such as `youtube`, `x`, `screenshot`, `podcast`, or `web`
- separate temporary scratchpad types beyond `capture` and `daily`
- standalone `quote` type; quotes belong inside source, concept, synthesis, research, or decision notes with provenance
- standalone `calendar` type for v1; internal schedule context belongs in `daily`, `plan`, `task`, or `project` notes

### Outcome

`P2-T1` is complete. Every core knowledge artifact now has one canonical note type, while downstream Phase 2 tasks still own placement, metadata, relationships, and update rules.

## P2-T2 Folder And Namespace Conventions

Date: 2026-04-13

### Decision

Codex Brain v1 should use a shallow, numbered Obsidian vault layout organized by artifact role rather than by source media, companion mode, or implementation subsystem.

The folder layout should make note placement predictable while leaving metadata, links, and update behavior to later Phase 2 tasks. Folder names are lowercase and plural where practical. Number prefixes exist only to keep the vault stable and scannable in Obsidian.

### Root Layout

| Namespace | Purpose |
| --- | --- |
| `00-inbox/` | Temporary triage space for notes that should not yet be treated as correctly classified durable memory. |
| `01-captures/` | Durable raw or lightly cleaned direct text/markdown captures. |
| `02-sources/` | Durable markdown representations of external sources after conversion. |
| `03-knowledge/` | Durable knowledge notes: entities, concepts, synthesis, and research. |
| `04-operating/` | Personal operating and project execution notes: daily context, profile context, projects, plans, tasks, and decisions. |
| `05-system/` | Operational control notes: capabilities, logs, and indexes. |
| `99-archive/` | Notes removed from active use without deleting durable memory or provenance. |

### Folder Tree

```text
00-inbox/
  unclassified/
  review/
01-captures/
02-sources/
03-knowledge/
  entities/
  concepts/
  synthesis/
  research/
04-operating/
  daily/
  profile/
  projects/
  plans/
  tasks/
  decisions/
05-system/
  capabilities/
  logs/
  indexes/
99-archive/
  captures/
  sources/
  knowledge/
  operating/
  system/
```

### Type-To-Folder Map

| Canonical Type | Folder |
| --- | --- |
| `capture` | `01-captures/` |
| `source` | `02-sources/` |
| `entity` | `03-knowledge/entities/` |
| `concept` | `03-knowledge/concepts/` |
| `synthesis` | `03-knowledge/synthesis/` |
| `research` | `03-knowledge/research/` |
| `project` | `04-operating/projects/` |
| `plan` | `04-operating/plans/` |
| `task` | `04-operating/tasks/` |
| `daily` | `04-operating/daily/` |
| `profile` | `04-operating/profile/` |
| `decision` | `04-operating/decisions/` |
| `capability` | `05-system/capabilities/` |
| `log` | `05-system/logs/` |
| `index` | `05-system/indexes/` |

### Placement Rules

- Put a new note directly in its canonical folder when the type is clear.
- Put an ambiguous note in `00-inbox/unclassified/` when two or more canonical types are plausible and the distinction affects durable placement.
- Ask Mithun to categorize the note or confirm the proposed classification when the system cannot classify it confidently.
- Put notes in `00-inbox/review/` when the type is probably known but the note still needs cleanup, splitting, deduplication, or provenance repair before promotion.
- Do not invent a new folder for a new source format; source-specific conversion output still lands in `02-sources/`.
- Do not invent role-mode folders; cofounder, coach, assistant, and friend contexts all use the same canonical folders.
- Do not use `99-archive/` for unresolved classification. Archive only after a note has had a known active home.
- Prefer links and metadata over deeper nesting when a note needs more than one grouping axis.

### Naming Conventions

Naming details should stay light until ingestion and metadata are defined, but v1 needs enough convention to prevent collisions:

- `daily` notes use `YYYY-MM-DD.md`.
- `log` notes use `YYYY-MM-DD short-event-name.md` unless they are append-only rolling logs.
- `capture` notes may use `YYYY-MM-DD short-capture-title.md` when no stable title exists.
- `source` notes should use a human-readable source title when available.
- `entity`, `concept`, `project`, `plan`, `task`, `profile`, `decision`, `capability`, `research`, `synthesis`, and `index` notes should use clear title-case or natural-language names that work well as Obsidian links.
- File names should avoid encoding metadata that belongs in `P2-T3`.

### Archive Rules

- Preserve the original top-level category under `99-archive/` so old paths remain understandable.
- Archive superseded, stale, cancelled, or retired notes instead of deleting them when they contain provenance or decision history.
- A moved note should keep enough internal context or links for a future reader to understand why it left the active namespace.

### Examples

| New Artifact | Folder |
| --- | --- |
| Pasted thought about Codex Brain memory drift | `01-captures/` |
| Markdown clip of a web article | `02-sources/` |
| Note about Obsidian as a tool | `03-knowledge/entities/` |
| Note about the LLM wiki pattern | `03-knowledge/concepts/` |
| Current synthesis of the memory model | `03-knowledge/synthesis/` |
| Comparison of two ingestion approaches | `03-knowledge/research/` |
| Codex Brain project page | `04-operating/projects/` |
| Weekly execution plan | `04-operating/plans/` |
| Follow-up to define metadata fields | `04-operating/tasks/` |
| Today's rolling context | `04-operating/daily/` |
| Stable preference about truth-first interaction | `04-operating/profile/` |
| Decision to avoid media-specific durable note types | `04-operating/decisions/` |
| Approved URL clipper capability record | `05-system/capabilities/` |
| Session import log | `05-system/logs/` |
| Home dashboard for active projects | `05-system/indexes/` |
| Note that could be either a concept or synthesis | `00-inbox/unclassified/` until Mithun confirms |

### Outcome

`P2-T2` is complete. New notes can be placed without guessing: clear notes go to their canonical type folder, cleanup-needed notes go to `00-inbox/review/`, and classification-conflict notes go to `00-inbox/unclassified/` until Mithun categorizes or confirms them.

## P2-T3 Metadata Conventions

Date: 2026-04-13

### Decision

Codex Brain v1 should use simple YAML frontmatter with flat keys. Metadata should make notes filterable by canonical type, lifecycle status, source/provenance, recency, and priority without turning filenames or folders into hidden schema.

Metadata conventions should stay narrow here. Link semantics and task/plan/daily/research relationships belong to `P2-T4`; safe edit, merge, correction, conflict, and archival behavior belongs to `P2-T5`.

### Metadata Principles

- every promoted durable note must have enough metadata to identify its type, lifecycle status, provenance, recency, and priority
- inbox notes may have incomplete metadata, but classification uncertainty must be explicit
- use flat frontmatter keys for Obsidian compatibility and simple filtering
- use ISO dates: `YYYY-MM-DD` for dates and `YYYY-MM-DDTHH:MM:SSZ` when time matters
- avoid encoding metadata in filenames when a frontmatter field can carry it
- use links in note bodies for meaning-rich relationships; use metadata only for filtering and routing
- do not overwrite provenance fields when summarizing, merging, or promoting notes

### Required Fields For Promoted Durable Notes

| Field | Required | Purpose | Allowed Or Expected Values |
| --- | --- | --- | --- |
| `type` | yes | Canonical note type. | `capture`, `source`, `entity`, `concept`, `synthesis`, `research`, `project`, `plan`, `task`, `daily`, `profile`, `decision`, `capability`, `log`, `index` |
| `status` | yes | Lifecycle state for filtering active, review, stable, superseded, and archived notes. | `raw`, `needs-review`, `active`, `stable`, `superseded`, `archived` |
| `created` | yes | Date the note was created in the vault. | ISO date |
| `updated` | yes | Last meaningful content update. | ISO date |
| `source_kind` | yes | Where the note came from or what kind of provenance it has. | `self`, `conversation`, `imported-markdown`, `web`, `youtube`, `x`, `book`, `document`, `system`, `mixed`, `unknown` |
| `source_ref` | conditional | Human-readable source reference, URL, file path, or upstream note link. | Required when `source_kind` is not `self` or when provenance matters. |
| `captured` | conditional | Date or timestamp when the original input was captured or imported. | Required for `capture` and `source`; optional elsewhere. |
| `source_date` | optional | Publication, event, or original creation date when known. | ISO date |
| `recency` | yes | How current-sensitive the note is. | `evergreen`, `current`, `time-bound`, `stale`, `unknown` |
| `review_after` | conditional | Date to revisit time-sensitive or uncertain notes. | Required when `recency` is `current` or `time-bound` unless explicitly not useful. |
| `priority` | yes | Operating importance for attention and review. | `low`, `normal`, `high`, `critical` |
| `confidence` | yes | Confidence in classification and content reliability. | `low`, `medium`, `high` |

### Optional Common Fields

| Field | Purpose | Expected Values |
| --- | --- | --- |
| `aliases` | Obsidian aliases for names, abbreviations, or alternate phrasing. | YAML list |
| `tags` | Lightweight discovery tags. | YAML list; avoid replacing canonical type or folder placement with tags |
| `owner` | Accountable person or system when relevant. | Usually `Mithun`, `Codex Brain`, or a named external actor |
| `review_reason` | Why the note needs review or future revisit. | Short text |
| `supersedes` | Older note or source this note replaces. | Obsidian link or path |
| `superseded_by` | Newer note that replaced this note. | Obsidian link or path |
| `archived_reason` | Why a note left active use. | Short text |
| `classification_candidates` | Plausible types when classification is uncertain. | YAML list of canonical types |
| `classification_question` | The question to ask Mithun before promotion. | Short text |

### Inbox Triage Metadata

Inbox notes are not yet promoted durable memory. They may omit `type` when classification is unknown, but they should still make the uncertainty visible.

Use this shape for `00-inbox/unclassified/`:

```yaml
status: needs-classification
created: 2026-04-13
updated: 2026-04-13
source_kind: self
captured: 2026-04-13
priority: normal
confidence: low
classification_candidates:
  - concept
  - synthesis
classification_question: "Should this become a concept note or a synthesis note?"
```

Use this shape for `00-inbox/review/` when the type is known but cleanup is needed:

```yaml
type: capture
status: needs-review
created: 2026-04-13
updated: 2026-04-13
source_kind: self
captured: 2026-04-13
recency: current
review_after: 2026-04-20
priority: normal
confidence: medium
review_reason: "Needs splitting before promotion."
```

### Status Rules

- `raw`: preserved input or source evidence; no synthesis implied.
- `needs-review`: type is known, but the note needs cleanup, validation, deduplication, splitting, or provenance repair.
- `needs-classification`: inbox-only status for notes that need Mithun to categorize or confirm classification.
- `active`: current working note or currently relevant operating artifact.
- `stable`: durable reference note that is considered current enough for reuse.
- `superseded`: retained for history but replaced by another note.
- `archived`: removed from active use but retained for provenance, audit, or future review.

### Source Rules

- `source_kind` records the upstream origin category, not the canonical note type.
- `source_ref` should be a URL, file path, Obsidian link, citation string, or concise source description.
- `source` notes should preserve the external source provenance directly.
- `synthesis`, `concept`, `entity`, `research`, and `decision` notes should keep source references through body links and may use `source_kind: mixed` when multiple upstream notes support them.
- If source provenance is unknown, use `source_kind: unknown` and `confidence: low` rather than inventing a source.

### Recency Rules

- `evergreen`: not expected to expire quickly, though corrections can still happen.
- `current`: useful because it reflects the present state of a project, priority, preference, or system.
- `time-bound`: tied to a date, event, deadline, or temporary context.
- `stale`: known to be outdated but retained until corrected, superseded, or archived.
- `unknown`: recency cannot be determined from available evidence.
- `review_after` should be used for notes whose usefulness depends on staying current.

### Priority Rules

- `critical`: needs immediate or high-risk attention; use sparingly.
- `high`: important to active projects, personal operating context, or near-term decisions.
- `normal`: useful, but not urgent.
- `low`: retained for reference with no current attention demand.
- Priority is an attention signal, not a truth signal. A low-priority note can still be correct and durable.

### Example Promoted Notes

Capture:

```yaml
type: capture
status: raw
created: 2026-04-13
updated: 2026-04-13
source_kind: self
captured: 2026-04-13
recency: current
review_after: 2026-04-20
priority: normal
confidence: high
```

Source:

```yaml
type: source
status: raw
created: 2026-04-13
updated: 2026-04-13
source_kind: web
source_ref: "https://example.com/article"
captured: 2026-04-13T15:30:00Z
source_date: 2026-04-10
recency: time-bound
review_after: 2026-05-13
priority: normal
confidence: medium
```

Synthesis:

```yaml
type: synthesis
status: active
created: 2026-04-13
updated: 2026-04-13
source_kind: mixed
source_ref: "See supporting links in body."
recency: current
review_after: 2026-04-27
priority: high
confidence: medium
```

Decision:

```yaml
type: decision
status: stable
created: 2026-04-13
updated: 2026-04-13
source_kind: conversation
source_ref: "Phase 2 P2-T2 discussion"
recency: evergreen
priority: high
confidence: high
```

### Outcome

`P2-T3` is complete. Promoted durable notes now have a consistent metadata contract for type, status, source, recency, and priority filtering. Inbox notes also have a defined way to represent ambiguous classification without pretending the note already has a durable canonical type.

## P2-T4 Task, Plan, Daily-Note, And Research-Note Relationships

Date: 2026-04-13

### Decision

Codex Brain v1 should express relationships primarily with ordinary Obsidian links in note bodies, not with complex graph metadata.

Metadata from `P2-T3` makes notes filterable. Relationships make notes understandable. The relationship layer should preserve clear ownership: tasks own actions, plans own execution structure, daily notes own the day-level operating surface, research notes own investigations, and durable knowledge notes own reusable understanding.

### Relationship Principles

- every note should keep one primary job, even when it links to many other notes
- use body links for meaning-rich relationships and frontmatter for filtering
- do not duplicate full content across note types; link instead
- daily notes may mention anything, but they should not become the only home for durable facts, decisions, tasks, or research findings
- tasks should link to context, not store context
- plans should organize work, not become task databases or research notes
- research notes should preserve investigation reasoning, then promote stable conclusions to durable knowledge notes
- durable knowledge notes should link to supporting captures, sources, research, and decisions without copying every upstream detail
- unresolved or ambiguous relationship placement should be noted explicitly and clarified later instead of forcing premature structure

### Standard Relationship Sections

Use these body sections where useful. Not every note needs every section.

| Section | Use |
| --- | --- |
| `## Related` | General links that help navigation but do not imply ownership. |
| `## Inputs` | Upstream captures, sources, daily notes, research, or decisions used by this note. |
| `## Outputs` | Downstream tasks, plans, decisions, synthesis, or promoted notes created from this note. |
| `## Open Loops` | Questions, unresolved tasks, or follow-ups that should become task notes if they require action. |
| `## Promoted To` | Stable notes created from a capture, source, daily note, or research note. |
| `## Supports` | Claims, concepts, synthesis, decisions, or plans supported by the note. |
| `## Evidence` | Source, capture, log, or research links that justify a claim or decision. |
| `## Decisions` | Decision notes that affect the note. |
| `## Tasks` | Task notes connected to the note. |

### Relationship Direction Rules

| From | To | Rule |
| --- | --- | --- |
| `daily` | `task` | Daily notes may surface, create, or review tasks. The task note owns action state. |
| `daily` | `plan` | Daily notes link to the active plan for the day or week. The plan owns sequence and intent. |
| `daily` | `project` | Daily notes can mention project activity. The project note owns durable project truth. |
| `daily` | `capture` | Daily notes can point to raw thoughts or quick notes created that day. Captures preserve original wording. |
| `daily` | `profile` | Stable personal observations should be promoted to profile only when confirmed or recurring. |
| `plan` | `task` | Plans link to task notes for executable work. Tasks own completion, deferral, cancellation, and next-action status. |
| `plan` | `project` | Plans should name the project or workstream they serve. Project notes own durable project context. |
| `plan` | `decision` | Plans should link to decisions that shaped the plan. Decisions own rationale. |
| `task` | `project`, `plan`, `daily`, `source`, `research`, or `decision` | Tasks link back to their origin and context. They should not copy the context in full. |
| `research` | `source` and `capture` | Research notes link to evidence used in the investigation. Source and capture notes preserve original material. |
| `research` | `concept`, `entity`, `synthesis`, `decision`, `task`, or `plan` | Research outputs should be promoted or linked to the note type that owns the downstream result. |
| `source` | `concept`, `entity`, `synthesis`, or `research` | Source notes can support durable knowledge, but they should not become the only home of synthesized conclusions. |
| `capture` | `task`, `concept`, `synthesis`, `research`, or `profile` | Captures may generate actions or durable knowledge; promotion should be explicit through links. |
| `decision` | `plan`, `project`, `capability`, or `synthesis` | Decisions should link to affected artifacts and the evidence or context that justified the choice. |

### Task Rules

- A task is the canonical home for a concrete action or open loop.
- A task should link to the project, plan, daily note, source, research note, or decision that created it.
- A task should include only enough context to execute safely; deeper context belongs in linked notes.
- If a daily note includes an action that will survive the day, create or link a task note.
- If a research note produces a follow-up action, create or link a task note rather than leaving the action buried inside the research note.
- If a task produces durable knowledge, link the output note from the task instead of turning the task into a knowledge note.

Recommended task sections:

```markdown
## Context

## Done When

## Links

## Outcome
```

### Plan Rules

- A plan owns execution structure, sequencing, milestones, and priority tradeoffs.
- A plan should link to the project or operating context it serves.
- A plan should link to task notes for executable actions instead of embedding a long untracked task list.
- A plan may link to daily notes that execute or review the plan.
- A plan may link to research and synthesis notes that informed it, but it should not store the investigation itself.
- If a plan makes or depends on a choice with durable rationale, link a decision note.

Recommended plan sections:

```markdown
## Objective

## Scope

## Sequence

## Tasks

## Inputs

## Decisions
```

### Daily Note Rules

- A daily note is the operating surface for one day: current context, priorities, schedule notes, quick logs, and open loops.
- A daily note may mention tasks, projects, plans, research, captures, and decisions.
- A daily note should link to durable notes rather than becoming their permanent home.
- Stable personal context should be promoted to `profile` only when confirmed or recurring.
- Stable knowledge should be promoted to `concept`, `entity`, `synthesis`, `research`, or `decision` as appropriate.
- Day-specific context can remain in the daily note unless it creates an action, decision, or durable knowledge artifact.

Recommended daily sections:

```markdown
## Today

## Priorities

## Schedule

## Active Projects

## Open Loops

## Captures

## Promoted
```

### Research Note Rules

- A research note owns a bounded investigation: question, method, sources, findings, alternatives, and unresolved issues.
- Research should link to source and capture notes used as evidence.
- Research should produce outputs as links: synthesis, concept, entity, decision, task, or plan notes.
- Stable conclusions should be promoted out of the research note into the canonical durable note type.
- Conflicting evidence should be recorded in the research note and carried into synthesis or decision notes as uncertainty, not flattened.
- Follow-up work should become task notes.

Recommended research sections:

```markdown
## Question

## Method

## Sources

## Findings

## Options Considered

## Outputs

## Open Questions
```

### Knowledge Note Relationship Rules

- `entity` notes should link to relevant source, research, project, decision, concept, and synthesis notes.
- `concept` notes should link to supporting source, capture, research, entity, and synthesis notes.
- `synthesis` notes should link to the evidence and research they integrate, and to open tasks or decisions they generate.
- `profile` notes should link to daily notes, captures, decisions, or repeated evidence that supports stable personal context.
- `decision` notes should link to the evidence, options, plan, project, capability, or synthesis affected by the decision.
- `index` notes should point to canonical notes; indexes should not become the source of truth.

### Example Flows

#### Daily Priority To Task To Plan

1. `04-operating/daily/2026-04-13.md` records: "Metadata conventions need to be completed today."
2. The daily note links an existing task: `[[Define metadata conventions]]`.
3. The task links back to the daily note and the Phase 2 plan.
4. The plan links to the task under `## Tasks`.
5. Completion is recorded on the task and summarized in the daily note or session log.

#### Research To Synthesis

1. `03-knowledge/research/Obsidian Metadata Options.md` investigates metadata fields.
2. The research note links to source and capture notes under `## Sources`.
3. Stable conclusions are promoted to `03-knowledge/synthesis/Codex Brain Metadata Contract.md`.
4. The synthesis note links back to the research note under `## Inputs`.
5. Follow-up implementation work becomes task notes.

#### Capture To Profile

1. `01-captures/2026-04-13 truth-first preference.md` preserves a user statement.
2. If confirmed as stable or recurring, a `04-operating/profile/Truth-First Interaction.md` note is updated or created.
3. The profile note links to the capture as evidence.
4. If the meaning is ambiguous, the capture stays in review until Mithun confirms.

#### Source To Concept To Decision

1. `02-sources/Article Title.md` preserves a clipped source.
2. A `03-knowledge/concepts/LLM Wiki Pattern.md` note links to the source as evidence.
3. A `04-operating/decisions/Use Wiki-Style Memory For Codex Brain.md` note links to the concept, source, and relevant research.
4. The decision links to affected project and plan notes.

### Anti-Patterns

- using daily notes as the only place where tasks, decisions, or durable knowledge live
- copying a full source into a research, concept, or synthesis note instead of linking to the source note
- leaving follow-up actions buried in research notes
- using plans as both project truth, task tracker, research record, and decision log
- using indexes as source-of-truth notes
- creating relationship-specific folders when links are enough
- turning metadata into a complex graph language before the basic note model is proven

### Outcome

`P2-T4` is complete. Planning and knowledge artifacts can coexist cleanly: daily notes surface the day, plans organize execution, tasks own actions, research notes own investigations, and durable knowledge notes own reusable understanding. Links connect these artifacts without collapsing their responsibilities.

## P2-T5 Update Invariants For Long-Lived Memory

Date: 2026-04-13

### Decision

Codex Brain v1 should treat long-lived memory updates as controlled edits to durable markdown artifacts, not as disposable rewriting. The system may improve, merge, normalize, correct, supersede, and archive notes, but it must preserve provenance, make uncertainty visible, and avoid erasing why a belief or decision existed.

These invariants define safe update behavior for the knowledge model before Phase 3 ingestion expands.

### Core Invariants

| Invariant | Rule |
| --- | --- |
| Provenance is never optional | Durable claims must link to sources, captures, research, decisions, daily notes, or other evidence when the claim depends on evidence. |
| Raw evidence is preserved | `capture` and `source` notes should not be destructively rewritten into synthesis. Cleanups may add metadata or light structure, but original meaning should remain recoverable. |
| Synthesis is current best understanding, not history erasure | `synthesis`, `concept`, `entity`, `profile`, and `project` notes may be updated, but meaningful reversals, uncertainty, or prior context should be recorded or linked. |
| Recency must be explicit | Time-sensitive notes need `recency` and, when useful, `review_after`. Stale notes should be marked stale, superseded, corrected, or archived rather than silently trusted. |
| Conflicts are represented before resolution | Conflicting evidence should be recorded as conflict or uncertainty until a decision, correction, or synthesis update resolves it. |
| Corrections do not delete the audit trail | Correct wrong information by adding or linking the correction, marking the old claim superseded/stale, and preserving why it changed. |
| Merges preserve source paths | When notes are merged, the target note should link to the merged notes or preserve their provenance before old notes are superseded or archived. |
| Normalization must not change meaning | Renaming, reformatting, metadata cleanup, and link repair are allowed only when they preserve content meaning or make changed meaning explicit. |
| Archive is not delete | Archive notes that are stale, superseded, cancelled, or inactive but still carry provenance, decision history, or useful context. |
| Ask Mithun on consequential ambiguity | If classification, merge direction, correction meaning, or deletion/archive choice is ambiguous and consequential, ask Mithun before promotion or destructive cleanup. |

### Safe Edit Classes

| Edit Class | Allowed Without User Confirmation | Requires User Confirmation |
| --- | --- | --- |
| Typo, formatting, heading cleanup | Yes, if meaning is unchanged. | If wording changes meaning or tone materially. |
| Metadata completion | Yes, when fields are evident from the note or context. | If source, recency, priority, confidence, or type is uncertain and consequential. |
| Link repair | Yes, when target is obvious. | If multiple targets are plausible. |
| Adding provenance links | Yes, when evidence is known. | If the evidence only weakly supports the claim. |
| Promotion from capture/source/daily to durable note | Yes, when type and destination are clear. | If classification or claim interpretation is ambiguous. |
| Synthesis update | Yes, for additive updates with clear evidence. | If it changes a prior conclusion, resolves a conflict, or removes nuance. |
| Merge | Yes, for obvious duplicates with preserved provenance. | If notes differ in meaning, scope, confidence, or recency. |
| Correction | Yes, for factual correction with clear evidence. | If correction depends on judgment, preference, or unresolved conflict. |
| Archive | Yes, for stale or superseded notes with clear replacement links. | If the note may still be actively useful or lacks replacement context. |
| Delete | No for durable notes by default. | Requires explicit approval unless the file is empty, accidental, or duplicate generated junk with no provenance value. |

### Provenance Rules

- A promoted durable note should link to the source, capture, research note, decision, daily note, or prior synthesis that supports it.
- If the upstream source is external, preserve `source_ref` in the source note and link to that note from downstream durable notes.
- If a note has multiple upstream supports, use `source_kind: mixed` and list supporting links in the body.
- Never replace a source or capture note with only a summary.
- If provenance is missing, use `source_kind: unknown`, `confidence: low`, and add an explicit review reason.

### Recency Rules

- `evergreen` notes can still be corrected; evergreen means not time-sensitive, not permanently true.
- `current` and `time-bound` notes should have `review_after` unless a review date is not useful.
- When a note passes its review date, update `recency`, refresh the note, supersede it, or archive it.
- Stale content should be marked `recency: stale` before being reused for decisions.
- Daily notes are allowed to age naturally; durable facts from daily notes should be promoted before they are relied on later.

### Merge Rules

- Merge only notes with the same canonical purpose or clearly overlapping scope.
- Choose one canonical target note before merging.
- Preserve aliases, source links, important wording, unresolved conflicts, and decision history.
- Add `supersedes` on the target note and `superseded_by` on old notes when the old notes remain in the vault.
- Archive superseded notes only after the target note contains or links to the important context.
- Do not merge raw evidence into synthesis in a way that loses the raw evidence note.

### Correction Rules

- Prefer precise correction over broad rewrite.
- Keep the incorrect or outdated claim visible when it matters for history, decisions, or audit.
- Add a correction note or correction section when the change is substantial.
- Link the correction to the evidence that justifies it.
- Update affected synthesis, decision, project, profile, plan, or task notes when a correction changes downstream meaning.
- If a correction changes a personal preference or operating agreement, confirm with Mithun unless the new preference is explicit.

### Conflict Rules

- A conflict exists when two notes make incompatible claims, when evidence undermines a durable conclusion, or when classification affects where truth should live.
- Do not resolve conflicts by silently picking the newest note.
- Record the conflict in the research, synthesis, decision, or affected durable note.
- Use `confidence: low` or `confidence: medium` until the conflict is resolved.
- Link both sides of the conflict.
- Resolve with evidence, a decision note, or Mithun confirmation depending on the type of conflict.

### Normalization Rules

- Normalize names, headings, metadata, and links to improve browsing and filtering.
- Do not normalize source-specific meaning out of source notes.
- Do not split or combine notes merely for aesthetic neatness if it harms provenance or future review.
- Prefer small, reversible edits when the correct structure is uncertain.
- If a note becomes too broad, split it by canonical purpose and link the split notes.

### Archival Rules

- Archive when a note is superseded, stale but historically useful, cancelled, inactive, or no longer part of active navigation.
- Preserve the original top-level category under `99-archive/`.
- Add or preserve `archived_reason` when archiving.
- Prefer archiving over deleting for durable notes with provenance, decisions, or historical context.
- Active indexes should stop presenting archived notes as current truth, but may link to them as history.

### Update Workflow

1. Identify the note type and current folder.
2. Check metadata: `status`, `source_kind`, `source_ref`, `recency`, `review_after`, `priority`, and `confidence`.
3. Read linked evidence before changing durable conclusions.
4. Decide edit class: cleanup, promotion, synthesis update, merge, correction, conflict handling, normalization, archive, or delete request.
5. Apply the smallest edit that preserves meaning and provenance.
6. Update metadata and relationship links.
7. Record uncertainty, conflicts, supersession, or archive reason when relevant.
8. Ask Mithun before consequential ambiguous classification, merge, correction, archive, or deletion.

### Examples

#### Safe Synthesis Update

1. A new research note supports a stronger conclusion about the metadata contract.
2. The synthesis note is updated with the new conclusion.
3. The synthesis note links to the research note under `## Inputs` or `## Evidence`.
4. `updated` changes and `confidence` is adjusted if needed.

#### Merge With Provenance

1. Two concept notes describe the same idea under different titles.
2. Choose the clearer title as the target note.
3. Move unique details and all evidence links into the target note.
4. Add `supersedes` to the target and `superseded_by` to the old note.
5. Archive the old note only after the target preserves the important context.

#### Correction With Audit Trail

1. A project note contains an outdated claim.
2. New evidence shows the claim is wrong.
3. Update the project note with the corrected claim and link the evidence.
4. Mark the older claim as corrected or link to a decision/correction note if the history matters.
5. Update affected tasks or plans if execution changes.

#### Conflict Requiring Mithun

1. A capture suggests one personal operating preference.
2. A later daily note suggests the opposite.
3. The profile note should not silently choose one.
4. Record the conflict, link both notes, set confidence lower, and ask Mithun to confirm the stable preference.

### Anti-Patterns

- replacing raw captures or source notes with summaries
- deleting old notes because they are stale but historically useful
- silently resolving conflicts by choosing the newest or cleanest note
- merging notes while losing aliases, source links, or uncertainty
- letting daily notes become the only evidence for stable personal truth
- updating synthesis without linking the evidence that changed it
- using archive as a dumping ground for unresolved classification
- treating priority as proof that a claim is more true

### Outcome

`P2-T5` is complete. Long-lived memory now has explicit update invariants for provenance, recency, safe edits, merges, correction, conflict handling, normalization, and archival. Durable memory can be updated without schema drift or provenance loss, and Phase 2 can close.
