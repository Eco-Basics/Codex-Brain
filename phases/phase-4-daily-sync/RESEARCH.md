# Phase 4 Research

## Sources To Review

- `docs/foundation/intent.md`
- `REQUIREMENTS.md`
- `ROADMAP.md`
- `phases/phase-2-knowledge-model/RESEARCH.md`
- `phases/phase-2-knowledge-model/SUMMARY.md`
- `phases/phase-3-ingestion/RESEARCH.md`
- `phases/phase-3-ingestion/SUMMARY.md`
- `threads/pre-phase-4-alignment.md`
- `threads/self-evolution-and-feedback-loop.md`
- `threads/personal-operating-value-pilot.md`
- `threads/runtime-reasoning-and-capability-risk-routing.md`
- `backlog/external-calendar-integration.md`

## Research Focus

- daily-note structure
- weekly review or synthesis artifact
- active priorities surface
- task and plan state transitions
- internal calendar-like planning artifacts
- reminder and follow-up behavior in the primary channel

## Starting Questions

- What should the daily note own, and what should it only link to?
- What cadence keeps the system current without creating busywork?
- How should priorities be surfaced so they remain visible during real work?
- How should tasks move between active, deferred, completed, cancelled, and blocked states?
- What internal schedule artifact is useful before external calendar integration exists?
- What reminder behavior reduces friction without becoming noise?

## P4-T1 - Daily-Note Structure

Status: completed on 2026-04-13

### Purpose

The daily note is the day-level operating surface for Codex Brain. It should help Mithun orient, choose what matters now, preserve same-day context, and surface signals that may need later normalization.

The daily note does not own durable project truth, stable profile facts, long-lived tasks, decisions, research conclusions, or synthesized knowledge. Those belong to their canonical note types and should be linked from the daily note.

### Ownership Boundary

The daily note owns:

- day context: current constraints, working assumptions, and active mode for the day
- same-day priorities and attention targets
- internal schedule-like notes for the day
- quick work log and check-in notes
- same-day open loops that may not survive the day
- links to captures, sources, tasks, plans, projects, decisions, and research touched that day
- review signals: project feedback, friction, preference candidates, `/intent`-style ideas, and possible evaluator inputs

The daily note only links to:

- task notes for actions, commitments, reminders, and follow-ups that survive the day
- plan notes for execution sequence, milestones, and tradeoffs
- project notes for durable project status, goals, constraints, and current truth
- profile notes for confirmed or recurring personal operating context
- decision notes for durable choices and rationale
- capture/source notes for raw evidence
- research, concept, entity, and synthesis notes for durable knowledge work
- capability and log notes for governed system behavior or audit trails

### Path And Filename

Daily notes use the Phase 2 folder convention:

```text
04-operating/daily/YYYY-MM-DD.md
```

The filename is the date. Do not encode priority, mood, project, role, or schedule metadata in the filename.

### Frontmatter Template

Use flat YAML frontmatter and existing Phase 2 fields:

```yaml
---
type: daily
status: active
created: YYYY-MM-DD
updated: YYYY-MM-DD
source_kind: self
recency: time-bound
review_after: YYYY-MM-DD
priority: normal
confidence: high
---
```

Field rules:

- `status: active` while the day is open or still operationally useful.
- `status: stable` after the daily close review is complete and no same-day updates are expected.
- `status: archived` only when the note has left active review use but should remain preserved.
- `recency: time-bound` because daily notes are tied to a specific date.
- `review_after` should point to the next planned review point, usually the next daily sync or weekly review.
- `priority` reflects the importance of reviewing the day, not the importance of every item inside it.
- `confidence: high` is acceptable for self-authored operating context; lower it if the note is reconstructed, incomplete, or based on uncertain memory.

### Body Template

```markdown
# YYYY-MM-DD

## Day Context

- Current focus:
- Constraints:
- Energy or availability:
- Active plans:
- Relevant projects:

## Top Priorities

1. [[Priority task or plan]]
2. [[Priority task or plan]]
3. [[Priority task or plan]]

## Schedule Notes

- Morning:
- Afternoon:
- Evening:
- Fixed commitments:
- Flexible blocks:

## Active Work

### Projects

- [[Project]]

### Plans

- [[Plan]]

### Tasks

- [[Task]]

## Open Loops

- [ ] Same-day loop or unresolved question

## Captures And Sources

- [[Capture or source touched today]]

## Signals For Review

### Project Feedback

- Signal:
- Evidence:
- Possible output:

### Friction

- Signal:
- Context:
- Possible fix:

### Preference Candidates

- Observed signal:
- Inferred preference candidate:
- Evidence:
- Confirmation needed:

### Intent-Style Ideas

- Raw idea:
- Possible next owner:

### Evaluator Inputs

- Candidate issue:
- Why it matters:
- Suggested review path:

## Decisions Or Durable Changes Proposed

- Candidate:
- Evidence:
- Proposed owner:

## Work Log

- HH:MM - Note

## End Of Day Review

### Completed

- [[Task, plan, or project note]]

### Carried Forward

- [[Task or plan note]]

### Promoted Or Created

- [[Downstream note]]

### Still Needs Review

- Item:
- Reason:
- Next owner:

### Tomorrow Setup

- Candidate priority:
- Open context:
```

### Section Rules

- `## Day Context` stays short. If context becomes durable project or profile truth, move it to the owning note and link back.
- `## Top Priorities` should list one to three priority links. If a priority is not already a task, plan, or project, create or identify the owning note when it will survive the day.
- `## Schedule Notes` is internal planning only. It can record manually known commitments and planning blocks, but it must not imply external calendar integration.
- `## Active Work` links the notes touched that day. It is not a duplicate task database.
- `## Open Loops` may use lightweight same-day checkboxes. Any loop that requires follow-up beyond the day should become a `task` note.
- `## Captures And Sources` links evidence created or used that day. Substantial raw text should still become a `capture`; external material should still become a `source`.
- `## Signals For Review` is for candidates, not stable truth. These signals may later normalize into tasks, decisions, backlog items, upgrades, profile updates, research, or synthesis.
- `## Decisions Or Durable Changes Proposed` records possible durable changes before they are promoted. Actual decisions belong in `decision` notes.
- `## Work Log` is a brief chronology, not a session log replacement. Project-session continuity still belongs in `SESSION-LOG.md` and `HANDOFF.md`.
- `## End Of Day Review` closes the loop by listing outputs actually created, carried-forward work, unresolved review items, and tomorrow setup.

### Daily Sync Cadence

Use three lightweight checkpoints when practical:

1. Start-of-day sync
   - create the daily note if it does not exist
   - set day context
   - link active plans, projects, and known tasks
   - choose one to three top priorities
   - add manually known schedule notes

2. During-day update
   - add brief work-log entries when context changes
   - link captures, sources, tasks, decisions, or research as they are created or touched
   - record friction, feedback, profile candidates, and intent-style ideas as review signals
   - promote surviving open loops to task notes instead of leaving them buried in the daily note

3. End-of-day review
   - mark completed or carried-forward linked tasks in their owning task notes when state changes
   - list downstream notes actually created under `Promoted Or Created`
   - move durable facts, decisions, profile updates, or project changes into owning notes before relying on them later
   - update `status` to `stable` when the day is reviewed and no more same-day updates are expected
   - set or confirm `review_after` for weekly review or next-day carry-forward

### Promotion And Normalization Rules

- Same-day notes can remain in the daily note when they are ephemeral and need no future action.
- Follow-ups, commitments, reminders, and cross-day open loops become `task` notes.
- Execution sequences, priority tradeoffs, and milestones belong in `plan` notes.
- Durable project status, goals, constraints, or scope changes belong in `project` notes.
- Durable choices with rationale belong in `decision` notes.
- Stable or repeated personal operating context belongs in `profile` notes only after repeated evidence or Mithun confirmation.
- Project feedback and friction signals should normalize through capture, evaluator review, upgrade, backlog, task, decision, or project update paths.
- `/intent`-style ideas should remain raw daily signals or captures until the appropriate workflow turns them into a plan, task, decision, backlog item, research note, or project artifact.
- Research conclusions, concepts, entities, and synthesis belong in durable knowledge notes, with links back to the daily note only when the daily note is meaningful evidence.
- Every downstream output created from a daily note should link back to the daily note or to the more specific capture/source evidence that supports it.

### Carry-Forward Rules

- Carry forward only items that still matter. Do not copy the whole prior daily note.
- Prefer linking an existing task or plan over duplicating text.
- If an open loop repeats across multiple daily notes, create or update a task, plan, project, profile candidate, or friction signal rather than continuing to recopy it.
- If a daily note contains a conflict with a profile, project, decision, or synthesis note, represent the conflict in the owning durable note or a review item and ask Mithun when the interpretation is consequential.

### Anti-Patterns

- using daily notes as the only place where tasks live
- treating a daily observation as a confirmed profile fact
- updating project truth only in the daily note
- recording a durable decision without a decision note
- copying whole plans or research notes into the daily note
- creating external calendar assumptions during v1 daily sync
- letting feedback or friction signals silently modify system behavior
- promoting every interesting sentence instead of promoting only clear, useful outputs

### Example Flow

1. `04-operating/daily/2026-04-13.md` lists `[[Define the daily-note structure]]` under `Top Priorities`.
2. During the day, Mithun notes that Codex Brain reminders feel noisy. The daily note records this under `Signals For Review -> Friction`.
3. If the issue needs action, normalization creates a task such as `04-operating/tasks/Tune Reminder Boundaries.md`, linked back to the daily note.
4. If it implies a stable preference, the profile note is not silently updated. The candidate waits for repeated evidence or explicit confirmation.
5. At end of day, the daily note lists the created task under `Promoted Or Created`, and the task owns action state.

### P4-T1 Finding

The daily note should be a short-lived but durable operating surface: it gathers the day, keeps current work visible, and captures signals that would otherwise be lost. Its main safety rule is ownership discipline. The daily note can surface almost anything, but any item that must survive the day, change durable truth, drive execution, or affect future behavior must move to the canonical owner and preserve links back to evidence.

### Intent-Level Summary

`P4-T1` defines daily notes so Codex Brain can stay synchronized with Mithun's real day without becoming a messy second task database or silently rewriting durable memory. The daily note is valuable because it captures the living edge of work, friction, preferences, and ideas while forcing lasting changes through explicit notes, evidence links, and review.

## P4-T2 - Weekly Review Or Synthesis Artifact

Status: completed on 2026-04-13

### Purpose

The weekly review artifact is the lightweight week-level operating review for Codex Brain. It should turn daily-note signals into a coherent weekly picture, identify what needs normalization, and set up the next week without becoming a second project database.

The weekly artifact should answer:

- what actually happened this week
- what changed in active work
- which priorities carried, changed, or ended
- which daily-note signals need normalization
- which tasks, decisions, profile candidates, project updates, research questions, or synthesis updates should be created or updated
- what should be visible going into next week

### Canonical Type Decision

Use the existing `plan` note type for the weekly review artifact.

Reasoning:

- Phase 2 defines `plan` as the owner of time-bound execution structure, priorities, schedule-like planning, milestones, and sequencing.
- Weekly review is an operating and planning artifact, not a new durable note family.
- A separate `weekly` note type would duplicate `daily` and `plan` responsibilities.
- Durable conclusions from the week should be promoted to their owners: `task`, `decision`, `profile`, `project`, `research`, `concept`, `entity`, or `synthesis`.

The weekly review may include a brief synthesis of the week, but it is not the durable home for reusable knowledge. If the synthesis matters later, create or update a `synthesis` note and link back to the weekly review and supporting daily notes.

### Ownership Boundary

The weekly review owns:

- the review window and links to daily notes reviewed
- a concise account of the week-level operating picture
- priority review and next-week priority candidates
- review of completed, carried-forward, blocked, deferred, and abandoned work
- grouped daily-note signals for normalization
- candidate downstream outputs and their intended owners
- next-week setup context

The weekly review only links to:

- daily notes used as inputs
- task notes that own action state
- plan notes that own execution structure beyond the weekly review
- project notes that own durable project truth
- decision notes that own durable choices
- profile notes that own confirmed or recurring personal operating context
- capture/source notes that preserve raw evidence
- research, concept, entity, and synthesis notes that own durable knowledge
- backlog and upgrade artifacts when feedback or improvements are deferred

### Path And Filename

Weekly review notes use the Phase 2 plan folder:

```text
04-operating/plans/YYYY-Www Weekly Review.md
```

Use ISO week numbering where practical. The visible title should include the date range in the body so the filename remains readable without becoming overloaded metadata.

Example:

```text
04-operating/plans/2026-W16 Weekly Review.md
```

### Frontmatter Template

Use flat YAML frontmatter and existing Phase 2 fields:

```yaml
---
type: plan
status: active
created: YYYY-MM-DD
updated: YYYY-MM-DD
source_kind: self
recency: time-bound
review_after: YYYY-MM-DD
priority: normal
confidence: high
---
```

Field rules:

- `type: plan` because the artifact owns time-bound review and next-week planning.
- `status: active` while the weekly review is open or feeding active planning.
- `status: stable` after the weekly review is complete and next actions have been moved to owning notes.
- `status: archived` only when the review is no longer useful in active planning but should remain preserved.
- `recency: time-bound` because the artifact belongs to a specific week.
- `review_after` should usually point to the next weekly review, or earlier if unresolved review items need attention.
- `priority` reflects the importance of reviewing this week, not the importance of every linked task.
- `confidence` should drop when the review is reconstructed from incomplete daily notes or uncertain memory.

### Body Template

```markdown
# YYYY-Www Weekly Review

## Review Window

- Week:
- Dates:
- Daily notes reviewed:
  - [[YYYY-MM-DD]]

## Week Snapshot

- Main focus:
- What actually happened:
- What changed:
- Current constraints:

## Priority Review

### Carried The Week

- [[Task, plan, or project]]

### Completed

- [[Task, plan, or project]]

### Carried Forward

- [[Task or plan]]

### Blocked Or Stale

- [[Task or plan]]
- Reason:

### Dropped Or Deferred Candidates

- [[Task or plan]]
- Reason:

## Signals From Daily Notes

### Project Feedback

- Signal:
- Evidence:
- Candidate owner:

### Friction

- Signal:
- Evidence:
- Candidate fix:

### Preference Candidates

- Observed pattern:
- Supporting daily notes:
- Confirmation needed:

### Intent-Style Ideas

- Idea:
- Supporting note:
- Candidate owner:

### Evaluator Inputs

- Candidate issue:
- Evidence:
- Suggested review path:

## Normalization Queue

| Candidate | Evidence | Owner | Next Step |
| --- | --- | --- | --- |
|  | [[Daily Note]] | task / decision / profile / project / research / synthesis / backlog / upgrade |  |

## Decisions Needed

- Candidate decision:
- Evidence:
- Affected notes:

## Knowledge Or Research Outputs

- Candidate synthesis:
- Evidence:
- Target note:

## Next Week Setup

### Candidate Priorities

1. [[Task, plan, or project]]
2. [[Task, plan, or project]]
3. [[Task, plan, or project]]

### Active Plans

- [[Plan]]

### Open Loops To Start With

- [[Task]]

### Schedule-Like Context

- Known fixed commitments:
- Flexible blocks:
- Constraints:

## Outputs

- [[Task, decision, project update, profile candidate, research note, synthesis note, backlog item, or upgrade]]
```

### Section Rules

- `## Review Window` must link the daily notes actually reviewed. Do not imply a complete week review when daily notes are missing.
- `## Week Snapshot` should summarize the week in a few bullets. Detailed history stays in daily notes, session logs, project notes, or task notes.
- `## Priority Review` can group work by outcome, but action state still belongs in task notes and execution structure still belongs in plan notes.
- `## Signals From Daily Notes` collects patterns and candidates. It should not silently update profile, project, runtime, or capability truth.
- `## Normalization Queue` is the weekly bridge from daily signals to owned artifacts. It should name the intended owner before any durable change is made.
- `## Decisions Needed` lists choices that may require `decision` notes. It is not the durable decision record.
- `## Knowledge Or Research Outputs` names possible durable knowledge work. Real conclusions belong in `research`, `concept`, `entity`, or `synthesis` notes with evidence links.
- `## Next Week Setup` prepares the next operating cycle without replacing the active priorities surface that `P4-T3` will define.
- `## Outputs` lists downstream artifacts only after they exist.

### Weekly Review Cadence

Run the weekly review at the end of a week or before the next serious planning cycle.

Default workflow:

1. Gather inputs
   - open the weekly review note
   - link all daily notes reviewed
   - include active plans, projects, and major task notes touched during the week
   - note missing daily notes or incomplete inputs explicitly

2. Review work
   - summarize what actually happened
   - list completed and carried-forward work by linking owned task, plan, or project notes
   - identify blocked, stale, deferred, or dropped candidates without changing state silently

3. Review signals
   - group project feedback, friction, preference candidates, intent-style ideas, and evaluator inputs from daily notes
   - look for repeated signals across days
   - record conflicts instead of choosing the newest note by default

4. Normalize outputs
   - create or update task notes for actions, reminders, commitments, and follow-ups
   - create decision notes for durable choices with rationale
   - update project notes only for durable project truth
   - update profile notes only after repeated evidence or explicit Mithun confirmation
   - create research notes when an investigation is needed
   - update synthesis/concept/entity notes only with evidence links
   - add backlog or upgrade entries when useful but deferred

5. Set next week
   - identify candidate priorities for the next week
   - link active plans and key tasks
   - record known schedule-like constraints without external calendar assumptions
   - set `review_after` for the next weekly review
   - mark the weekly review `status: stable` only after outputs have been moved to owners or explicitly left as review items

### Promotion And Normalization Rules

- A weekly review may summarize daily notes, but it should not replace them.
- A weekly review may identify candidate task, decision, profile, project, research, synthesis, backlog, or upgrade outputs.
- Any output that affects future behavior must move to the canonical owner before being treated as active truth.
- Preference candidates need repeated evidence or explicit Mithun confirmation before profile updates.
- Project feedback should route through capture/evaluation/proposal/decision/backlog/upgrade/task paths when consequential.
- Friction signals should become tasks, backlog items, upgrades, or evaluator inputs only when a concrete improvement path exists.
- Priority candidates can be listed here, but the persistent active-priorities surface belongs to `P4-T3`.
- Task and plan state transitions can be proposed here, but final transition rules belong to `P4-T4`.
- Internal schedule-like constraints can be noted here, but detailed internal planning artifacts belong to `P4-T5`.
- Reminder and follow-up candidates can be listed here, but reminder behavior boundaries belong to `P4-T6`.

### Carry-Forward Rules

- Carry forward linked tasks and plans, not copied paragraphs.
- If a task appears in multiple weekly reviews, check whether it is blocked, stale, too vague, or no longer valuable.
- If a signal repeats across multiple weekly reviews, route it to the appropriate durable owner or ask Mithun if interpretation is consequential.
- Do not carry forward a preference candidate indefinitely; either gather more evidence, ask Mithun, or drop it as insufficient.
- Weekly review notes should age naturally after their outputs are linked and next-week setup is complete.

### Anti-Patterns

- creating a new `weekly` note type
- treating the weekly review as the active priority dashboard before `P4-T3`
- using the weekly review as the only task tracker
- updating project truth only in the weekly review
- treating repeated daily mood or friction as confirmed profile truth without review
- turning weekly review into a long duplicated archive of daily notes
- treating missing daily notes as if they were reviewed evidence
- using weekly review to introduce external calendar integration
- silently changing system behavior based on feedback signals

### Example Flow

1. `04-operating/plans/2026-W16 Weekly Review.md` links daily notes from the week under `Review Window`.
2. The review finds that three daily notes mention reminder noise.
3. The weekly review records the repeated signal under `Signals From Daily Notes -> Friction` and adds a row to `Normalization Queue`.
4. Normalization creates `04-operating/tasks/Tune Reminder Boundaries.md`, linked to the weekly review and supporting daily notes.
5. If the reminder pattern implies a stable preference, Codex Brain asks Mithun or waits for stronger repeated evidence before updating a profile note.
6. The weekly review lists the created task under `Outputs` and uses `Next Week Setup` to link it as a candidate priority.

### P4-T2 Finding

The weekly review should be the normalization checkpoint between daily operating notes and durable memory. It is a `plan` note because it reviews a time-bound operating window and prepares the next one. Its value is not storing everything from the week; its value is recognizing patterns, choosing the right downstream owner, and making the next week easier to enter.

### Intent-Level Summary

`P4-T2` defines weekly review so Codex Brain can compound from daily operating context without letting daily noise become hidden truth. The weekly artifact preserves personal operating value by turning repeated signals, friction, unfinished work, and useful ideas into explicit tasks, decisions, profile candidates, research, synthesis, backlog items, or upgrades with evidence links.

## P4-T3 - Active Priorities Surface

Status: completed on 2026-04-13

### Purpose

The active priorities surface is the always-visible operating dashboard for what currently deserves attention. It should let Codex Brain and Mithun quickly answer:

- what matters now
- what is next after the current focus
- what is blocked or waiting
- which projects, plans, and tasks are currently relevant
- where the underlying truth lives
- when the priority surface was last reviewed

The active priorities surface is a visibility layer. It does not own task state, project truth, plan sequence, daily context, weekly review, decisions, or durable knowledge.

### Canonical Type Decision

Use the existing `index` note type for the active priorities surface.

Reasoning:

- Phase 2 defines `index` as a navigation, dashboard, map-of-content, or curated entry point.
- The active priorities surface is a dashboard over current operating notes, not a source of truth.
- `task` notes own action state.
- `plan` notes own sequencing, milestones, priority tradeoffs, and weekly review.
- `project` notes own durable project truth.
- `daily` notes own day-level context.
- A separate `priority` note type would duplicate existing ownership and invite drift.

### Path And Filename

Use the Phase 2 index folder:

```text
05-system/indexes/Active Priorities.md
```

The filename stays stable because this is the durable entry point for current priorities. Do not create dated priority dashboard files by default; daily and weekly notes already provide dated context.

### Frontmatter Template

Use flat YAML frontmatter and existing Phase 2 fields:

```yaml
---
type: index
status: active
created: YYYY-MM-DD
updated: YYYY-MM-DD
source_kind: self
recency: current
review_after: YYYY-MM-DD
priority: high
confidence: high
---
```

Field rules:

- `type: index` because the note is a dashboard and curated entry point.
- `status: active` while this is the live priorities surface.
- `recency: current` because the surface is only useful while actively maintained.
- `review_after` should usually point to the next daily sync or weekly review.
- `priority: high` is appropriate because this note directs operating attention.
- `confidence` should drop if the dashboard was reconstructed from incomplete daily or weekly context.

### Body Template

```markdown
# Active Priorities

## Last Reviewed

- Reviewed:
- Source context:
  - [[Daily Note]]
  - [[Weekly Review]]

## Now

1. [[Task, plan, or project]]
   - Why now:
   - Next visible move:
   - Owner note:

## Next

1. [[Task, plan, or project]]
   - Trigger:
   - Owner note:

## This Week

- [[Weekly Review]]
- [[Plan]]
- [[Project]]

## Waiting Or Blocked

- [[Task or plan]]
  - Waiting on:
  - Check again:

## Watchlist

- [[Project, task, research, or decision]]
  - Why visible:
  - Review condition:

## Priority Changes Proposed

- Candidate change:
- Evidence:
- Proposed owner:
- Confirmation needed:

## Review Links

- Daily notes:
  - [[YYYY-MM-DD]]
- Weekly review:
  - [[YYYY-Www Weekly Review]]
- Active plans:
  - [[Plan]]
- Active projects:
  - [[Project]]
```

### Section Rules

- `## Last Reviewed` records when the dashboard was last checked and which daily or weekly notes informed it.
- `## Now` should contain one to three active priorities. More than three makes the surface less useful.
- `## Next` contains work that is real but should not compete with `Now` yet.
- `## This Week` links the current weekly review, active plans, and major projects that frame priority choices.
- `## Waiting Or Blocked` keeps blocked work visible without pretending it is actionable now.
- `## Watchlist` holds items worth monitoring but not yet priorities.
- `## Priority Changes Proposed` is for unresolved priority changes, not silent updates to tasks, plans, projects, or profile.
- `## Review Links` preserves traceability to daily notes, weekly reviews, active plans, and projects.

### Priority Ownership Rules

- The dashboard may rank or group links by attention.
- The dashboard should not be the only place a task exists.
- The dashboard should not store task status beyond brief visibility notes; state belongs in the task note.
- The dashboard should not record durable project truth; project notes own truth.
- The dashboard should not own plan sequence or milestones; plan notes own sequence.
- The dashboard should not own durable decisions; decision notes own rationale.
- The dashboard should not own stable preferences; profile notes own confirmed or recurring operating context.
- The dashboard should not archive or delete anything. It only stops presenting items as current when their owning notes no longer justify visibility.

### Update Cadence

Update the active priorities surface at these points:

1. Start-of-day sync
   - check `Now` against the daily note's `Top Priorities`
   - move at most one to three links into `Now`
   - confirm every `Now` item has an owning task, plan, or project note
   - update `Last Reviewed` and `review_after`

2. During-day change
   - update only when attention meaningfully changes
   - link the daily note or task that explains the change
   - avoid reshuffling priorities for minor context changes

3. End-of-day review
   - remove completed, stale, or no-longer-current items from `Now`
   - make sure completion or carry-forward state is recorded in the owning task or plan note
   - move unresolved items to `Next`, `Waiting Or Blocked`, or `Watchlist` as appropriate

4. Weekly review
   - compare the dashboard with the weekly review's `Next Week Setup`
   - promote only the few priorities that should remain visible
   - use the weekly review as evidence for why the dashboard changed

### Priority Selection Rules

Use these criteria to decide whether an item belongs in `Now`:

- it has a concrete next move
- it is linked to an owning task, plan, or project note
- it matters to an active plan, active project, deadline, commitment, or current operating constraint
- it is actionable now, not merely interesting
- it will reduce meaningful friction, risk, uncertainty, or delay
- Mithun explicitly identified it as current priority

Use `Next` when the item is real but not current focus.

Use `Waiting Or Blocked` when action depends on missing input, a decision, external response, or a later condition.

Use `Watchlist` when the item should stay visible for awareness but does not yet deserve action.

### Priority Change Rules

Priority changes are safe when they only change dashboard ordering or visibility and the owning notes already support the change.

Update owning notes when a priority change implies:

- a task changed state
- a plan changed sequence, scope, or milestone
- a project changed durable status, constraint, or current truth
- a decision has been made or needs rationale
- a profile preference or operating agreement is being inferred
- a reminder or follow-up commitment was created

Ask Mithun before changing priorities when:

- two high-priority commitments conflict
- the change would drop, defer, cancel, or archive consequential work
- the evidence for priority is ambiguous
- the change depends on inferred preference rather than explicit instruction or repeated evidence
- the priority change affects project intent, capability boundaries, or self-evolution behavior

### Relationship To Daily And Weekly Artifacts

- Daily notes feed immediate context into the dashboard.
- Weekly reviews feed broader priority candidates into the dashboard.
- The dashboard reflects the current attention order back into daily sync.
- The dashboard should link to daily and weekly notes as evidence, but it should not copy their full content.
- If the dashboard and daily/weekly notes disagree, record the mismatch under `Priority Changes Proposed` or ask Mithun when consequential.

### Relationship To Later Phase 4 Tasks

- `P4-T4` will define task and plan state transitions. Until then, the dashboard should not invent transition semantics beyond visible grouping.
- `P4-T5` will define internal calendar-like planning artifacts. Until then, the dashboard can reference schedule constraints but should not become a calendar.
- `P4-T6` will define reminder and follow-up boundaries. Until then, the dashboard can list reminder candidates but should not define reminder behavior.

### Anti-Patterns

- creating a new `priority` note type
- using the dashboard as the only task tracker
- using the dashboard as the only project status record
- copying full daily notes, weekly reviews, plans, or task bodies into the dashboard
- letting `Now` contain more than three active priorities by default
- treating dashboard order as a durable decision without rationale
- dropping consequential work from the dashboard without updating or reviewing the owning note
- treating note `priority` metadata as proof that the content is true
- turning the dashboard into an external calendar substitute
- silently rewriting stable preferences based on what appears in `Now`

### Example Flow

1. The daily note lists `[[Define the active priorities surface]]` under `Top Priorities`.
2. `05-system/indexes/Active Priorities.md` lists that task under `Now` and links the daily note under `Last Reviewed`.
3. During weekly review, `[[Tune Reminder Boundaries]]` is identified as a candidate next-week priority.
4. The active priorities surface moves it to `Next`, not `Now`, until Mithun or the next daily sync makes it current.
5. If `[[Tune Reminder Boundaries]]` becomes current, its task note owns state and execution context; the dashboard only links it and explains why it is visible.

### P4-T3 Finding

The active priorities surface should be an `index` dashboard: a stable, current entry point into the few things that matter now. Its value is visibility and fast orientation. Its safety rule is non-ownership: it ranks and links priorities, but tasks, plans, projects, decisions, profile notes, daily notes, and weekly reviews remain the owners of truth.

### Intent-Level Summary

`P4-T3` defines the active priorities surface so Codex Brain can keep current attention visible across sessions without becoming a duplicate task manager. The dashboard supports personal operating value by making focus explicit, showing what is next or blocked, and linking every priority back to the note that owns the work, evidence, or decision.

## P4-T4 - Task And Plan State Transitions

Status: completed on 2026-04-13

### Purpose

Task and plan state transitions make execution changes explicit. Daily notes, weekly reviews, and the active priorities surface can surface work, but the owning task or plan note must record whether the work is active, waiting, blocked, deferred, completed, cancelled, or superseded.

This contract should let Codex Brain answer:

- what changed
- who or what caused the change
- where the evidence or context lives
- whether the work remains active
- when to review it again
- whether Mithun confirmation is needed

### Metadata Boundary

Do not introduce new frontmatter lifecycle statuses.

Use existing Phase 2 frontmatter `status` values only:

- `active`: current working tasks, active plans, waiting/blocked/deferred items that still need review, and live operating work
- `stable`: completed plans or reference-worthy closed work that remains useful for reuse
- `superseded`: tasks or plans replaced by clearer tasks, newer plans, or changed project direction
- `archived`: completed, cancelled, deferred-indefinitely, or inactive tasks/plans removed from active review while preserved for history

Execution state belongs in the note body under `## State`, not in a new frontmatter field. This keeps filtering simple while preserving operating detail.

### Task State Model

Task notes may use these body-level execution states:

| Task State | Meaning | Frontmatter Status |
| --- | --- | --- |
| `proposed` | Candidate action not yet accepted as active work. | `active` while under review, or `archived` if dropped. |
| `active` | Current executable action. | `active` |
| `waiting` | Action depends on external input, response, scheduled moment, or missing information. | `active` |
| `blocked` | Action cannot proceed because a dependency, decision, or conflict prevents it. | `active` |
| `deferred` | Action is intentionally postponed but may return later. | `active` when review is scheduled; `archived` if deferred indefinitely. |
| `done` | Action completed and outcome recorded. | `archived` by default; `stable` only when the task remains useful as reference. |
| `cancelled` | Action intentionally will not be done. | `archived` after reason is recorded. |
| `superseded` | Action replaced by another task, plan, or project direction. | `superseded` |

Recommended task state section:

```markdown
## State

- Execution state:
- State changed:
- Reason:
- Review after:
- Current owner:
- Origin:

## Context

## Done When

## Links

## Outcome

## State History

- YYYY-MM-DD - State changed from X to Y because ...
```

### Plan State Model

Plan notes may use these body-level execution states:

| Plan State | Meaning | Frontmatter Status |
| --- | --- | --- |
| `proposed` | Candidate plan not yet accepted. | `active` while under review, or `archived` if dropped. |
| `active` | Current execution structure. | `active` |
| `paused` | Temporarily stopped without being abandoned. | `active` |
| `blocked` | Cannot proceed because a dependency, decision, resource, or conflict blocks it. | `active` |
| `deferred` | Intentionally postponed to a later review window. | `active` when review is scheduled; `archived` if deferred indefinitely. |
| `completed` | Plan finished and outcome recorded. | `stable` when useful for history/reuse, otherwise `archived`. |
| `cancelled` | Plan intentionally will not continue. | `archived` after reason is recorded. |
| `superseded` | Plan replaced by another plan or project direction. | `superseded` |

Recommended plan state section:

```markdown
## State

- Execution state:
- State changed:
- Reason:
- Review after:
- Current owner:
- Scope owner:

## Objective

## Scope

## Sequence

## Tasks

## Inputs

## Decisions

## Outcome

## State History

- YYYY-MM-DD - State changed from X to Y because ...
```

### Transition Events

Use these transition events for both tasks and plans:

| Transition | Meaning | Required Update |
| --- | --- | --- |
| `create` | A new task or plan is created from a daily note, weekly review, capture, source, project, decision, research note, or user request. | Create owning note with evidence link and initial execution state. |
| `promote` | A proposed, deferred, waiting, or dashboard-visible item becomes active work. | Update owning note to `active`, add reason, link evidence, update dashboard if needed. |
| `pause` | A plan stops temporarily without being cancelled. | Update plan state to `paused`, record resume condition. |
| `wait` | A task depends on an external response, scheduled moment, or missing input. | Update task state to `waiting`, record waiting-on and review date. |
| `block` | A task or plan cannot proceed due to dependency, conflict, missing decision, or unavailable resource. | Update owning note to `blocked`, record blocker and unblock condition. |
| `defer` | Work is intentionally postponed. | Update owning note to `deferred`, record reason and review date or archive if indefinite. |
| `carry-forward` | Work remains relevant across daily or weekly review. | Link from the new daily/weekly context and update review date without duplicating the task/plan. |
| `split` | One task or plan is too broad and becomes several owned notes. | Preserve original note, create outputs, link them, then supersede or keep parent active as appropriate. |
| `merge` | Duplicate or overlapping tasks/plans combine. | Preserve provenance, choose target, link or supersede old notes. |
| `complete` | Work is done. | Record outcome, evidence, outputs, and update frontmatter status to `archived` or `stable`. |
| `cancel` | Work will not be done. | Record reason, preserve context, update frontmatter status to `archived`. |
| `supersede` | Work is replaced by another task, plan, decision, or project direction. | Link replacement and update frontmatter status to `superseded`. |
| `reopen` | Closed work becomes relevant again. | Ask or verify reason, update state to active/waiting/blocked/deferred, and preserve old outcome history. |

### Create Rules

Create a task when:

- a daily note, weekly review, source, capture, research note, decision, or project note contains an action that must survive the current note
- a reminder, follow-up, commitment, or open loop needs explicit state
- an active priorities item lacks an owning task but is executable

Create a plan when:

- work needs sequence, milestones, scope, priority tradeoffs, or multiple linked tasks
- a weekly review produces a next-week execution structure
- a project needs a time-bound operating plan

Do not create tasks for every interesting idea. Use captures, daily signals, backlog, or research when the next action is not clear.

### Promote Rules

Promote a proposed, deferred, waiting, or dashboard-visible task to `active` only when:

- it has a clear next action
- it has an owner note
- it has enough context to execute safely
- it matters to the current daily note, weekly review, active priorities surface, active project, or explicit Mithun instruction
- any consequential conflict with other priorities has been resolved or confirmed

Promote a proposed or deferred plan to `active` only when:

- the objective and scope are clear
- the plan has linked tasks or clear task-creation outputs
- the plan is tied to an active project, weekly review, or operating need
- priority tradeoffs are explicit enough to avoid hidden displacement of other work

Promotion should update:

- the owning task or plan note
- the active priorities surface when the item becomes current
- the daily note or weekly review that triggered the promotion
- affected project or decision notes when durable truth or rationale changes

### Defer Rules

Defer a task or plan when it is still valid but should not compete for current attention.

Deferral requires:

- reason
- review date or review condition
- whether the item should remain on the active priorities watchlist
- link to the daily note, weekly review, decision, or project context that caused the deferral

If no review date or condition exists, decide whether the item should be cancelled or archived instead of silently deferred forever.

### Block And Waiting Rules

Use `waiting` for tasks when the next move depends on something expected but not yet available.

Use `blocked` for tasks or plans when work cannot proceed until an impediment is removed.

Every waiting or blocked item needs:

- waiting-on or blocker description
- unblock condition
- review date
- owner or responsible party when known
- link to evidence or context

Blocked plans should identify affected tasks. Blocked tasks should identify affected plans or priorities when relevant.

### Carry-Forward Rules

Carry-forward means the work remains relevant across a daily or weekly boundary.

Rules:

- carry forward the link, not the whole task or plan text
- update the owning task or plan review date if the carry-forward changes attention
- use active priorities for visibility when the item remains important
- if the same item is carried forward repeatedly without movement, mark it blocked, deferred, too vague, or ask Mithun whether to keep it
- repeated carry-forward without progress is a friction signal and may create a review item or task to clarify scope

### Close Rules

A task can close as:

- `done` when its `Done When` condition is met
- `cancelled` when it should not be done
- `superseded` when another task or plan replaces it

A plan can close as:

- `completed` when its objective is satisfied or its review window ends with outputs recorded
- `cancelled` when the plan should not continue
- `superseded` when a newer plan replaces it

Closing requires:

- outcome or reason
- date
- relevant evidence links
- downstream outputs, if any
- update to active priorities, daily note, weekly review, and affected project/decision notes when relevant

Closed notes should not be deleted. Use `archived`, `stable`, or `superseded` frontmatter status according to the metadata boundary above.

### Reopen Rules

Reopen closed work only when:

- Mithun explicitly asks
- new evidence changes the prior outcome
- a project or plan revives the work
- the previous closure was mistaken or premature

Reopening should preserve the old outcome under `## State History` or `## Outcome`. Do not erase cancellation or completion history.

### Confirmation Rules

Ask Mithun before a transition when:

- a high-priority item would be dropped, cancelled, archived, or deferred indefinitely
- two current commitments conflict and no documented decision resolves the conflict
- a transition changes project intent, durable project truth, or roadmap sequence
- a transition depends on inferred preference rather than explicit instruction or repeated evidence
- a transition affects self-evolution behavior, runtime routing, or capability boundaries
- evidence is ambiguous and the consequence is meaningful

Low-risk transitions can be made without confirmation when:

- a task's done condition is clearly met
- a task is obviously waiting on named external input
- a review date arrives and the item remains valid
- a dashboard reorder only changes visibility and not the owning note's state
- a duplicate task is safely superseded with preserved provenance

### Relationship To Daily, Weekly, And Active Priorities

- Daily notes can create, review, and carry forward tasks, but task notes own state.
- Weekly reviews can propose promotions, deferrals, closures, splits, merges, and next-week setup, but owning notes record the transition.
- Active priorities can surface `Now`, `Next`, `Waiting Or Blocked`, and `Watchlist`, but it should not be the only place a transition is recorded.
- If daily, weekly, and dashboard surfaces disagree, update the owning note first, then refresh the surfaces.

### Anti-Patterns

- adding new frontmatter statuses such as `done`, `blocked`, or `deferred`
- changing only the dashboard while leaving the task or plan stale
- carrying forward tasks indefinitely without review
- closing tasks without outcome or reason
- cancelling or archiving consequential work without confirmation or evidence
- using plans as task databases
- using tasks as project truth or knowledge storage
- deleting closed work instead of archiving or superseding it
- treating priority metadata as execution state
- using task or plan transitions to create external calendar integration

### Example Flow

1. A daily note contains: "Need to tune reminder boundaries."
2. Normalization creates `04-operating/tasks/Tune Reminder Boundaries.md` with `Execution state: proposed` and a link back to the daily note.
3. Weekly review finds the signal repeated and promotes the task to `active`, recording the weekly review as evidence.
4. The active priorities surface lists the task under `Next`.
5. During daily sync, Mithun chooses it as current work. The task remains `active`; the dashboard moves it to `Now`.
6. If the work depends on a later reminder-policy decision, the task changes to `blocked` and links the needed decision.
7. When the done condition is met, the task records `Outcome`, updates state to `done`, and changes frontmatter status to `archived` unless it should remain a reusable reference.

### P4-T4 Finding

Task and plan transitions should make execution movement explicit without expanding the canonical metadata schema. The body-level execution state carries operational precision; frontmatter lifecycle status stays simple for filtering. Daily notes, weekly reviews, and active priorities can all trigger transitions, but the owning task or plan note must record the actual state change, reason, evidence, and outcome.

### Intent-Level Summary

`P4-T4` defines task and plan transitions so Codex Brain can move work forward without losing accountability. The transition contract reduces friction by making promote, defer, block, carry-forward, close, supersede, and reopen decisions visible in the owning notes, while preserving evidence links and asking Mithun before consequential ambiguity changes direction.

## P4-T5 - Internal Calendar-Like Planning Artifacts

Status: completed on 2026-04-13

### Purpose

Internal calendar-like planning gives Codex Brain schedule awareness without external calendar integration. It should help Mithun and Codex Brain see fixed commitments, flexible work blocks, target dates, waiting dates, review dates, and near-term schedule constraints inside the markdown operating system.

This is not calendar sync. V1 schedule awareness is manual, local, and artifact-based.

### Non-Goals

P4-T5 does not add:

- external calendar read/write
- Google Calendar, Outlook, CalDAV, iCloud, or API integration
- invite creation, attendee management, or meeting-room booking
- automatic event import
- event reminders in the primary channel
- a new `calendar` note type
- a calendar-specific folder family
- hidden scheduling automation

External calendar integration remains deferred to `backlog/external-calendar-integration.md`.

### Canonical Type Decision

Use existing note types only:

- `daily` for today's manually known schedule notes and day-level time blocks
- `plan` for week-level or project-level schedule structure, milestones, planning windows, and sequencing
- `task` for date-bound actions, waiting states, follow-ups, and review dates
- `project` for durable deadlines, launch windows, and major schedule constraints that belong to a project
- `index` for a current schedule visibility dashboard
- `decision` when a schedule tradeoff becomes a durable choice with rationale

Do not create a `calendar` type. Do not create dated calendar files separate from daily notes unless a future decision changes the note model.

### Artifact Layers

Internal schedule awareness uses four layers:

| Layer | Canonical Type | Purpose | Owner Of Truth |
| --- | --- | --- | --- |
| Day Schedule | `daily` | Today's fixed commitments, flexible blocks, constraints, and time-boxed focus. | Daily note owns day-level context only. |
| Week/Plan Schedule | `plan` | Weekly planning windows, milestones, sequence, and schedule-like constraints. | Plan owns sequence and tradeoffs. |
| Date-Bound Work | `task` | Due dates, target dates, waiting dates, check dates, and follow-up dates for executable work. | Task owns action state. |
| Schedule Outlook | `index` | Current schedule dashboard linking daily notes, plans, tasks, and projects. | Index owns visibility only. |

Project notes may additionally own durable project deadlines or launch windows. Decisions own durable tradeoff rationale.

### Schedule Outlook Index

Use this optional but recommended index when schedule context needs a single current surface:

```text
05-system/indexes/Schedule Outlook.md
```

Frontmatter:

```yaml
---
type: index
status: active
created: YYYY-MM-DD
updated: YYYY-MM-DD
source_kind: self
recency: current
review_after: YYYY-MM-DD
priority: normal
confidence: high
---
```

Body template:

```markdown
# Schedule Outlook

## Last Reviewed

- Reviewed:
- Source context:
  - [[Daily Note]]
  - [[Weekly Review]]
  - [[Active Priorities]]

## Today

- [[YYYY-MM-DD]]
- Fixed:
- Flexible:
- Constraints:

## This Week

- [[YYYY-Www Weekly Review]]
- Fixed commitments:
- Flexible work blocks:
- Key deadlines:
- Known constraints:

## Upcoming Date-Bound Work

| Date | Item | Owner Note | Type | Notes |
| --- | --- | --- | --- | --- |
| YYYY-MM-DD |  | [[Task or plan]] | due / target / waiting / review / milestone |  |

## Waiting Or Check Dates

| Check Date | Item | Waiting On | Owner Note |
| --- | --- | --- | --- |
| YYYY-MM-DD |  |  | [[Task]] |

## Project Milestones

| Window | Project | Milestone | Owner Note |
| --- | --- | --- | --- |
|  | [[Project]] |  | [[Plan or project]] |

## Schedule Conflicts Or Risks

- Conflict:
- Evidence:
- Proposed owner:
- Confirmation needed:

## Next Planning Review

- Review after:
- Review scope:
```

The Schedule Outlook index must link outward. It should not become the only home for commitments, deadlines, milestones, or follow-ups.

### Daily Schedule Notes

Daily notes already include `## Schedule Notes`. Use that section for:

- manually known fixed commitments
- flexible blocks
- energy or availability constraints
- time-boxed focus plans
- same-day schedule conflicts
- brief notes about what changed during the day

Recommended day-level shape:

```markdown
## Schedule Notes

- Fixed commitments:
  - HH:MM-HH:MM - Commitment
- Flexible blocks:
  - Morning - [[Task or plan]]
  - Afternoon - [[Task or plan]]
- Constraints:
- Schedule changes:
```

Daily schedule notes should not store cross-day commitments without an owning task, plan, project, or Schedule Outlook link.

### Week And Plan Schedule Notes

Weekly reviews and other plan notes may include schedule-like context:

- planning windows
- known fixed commitments
- flexible work blocks
- milestones
- target windows
- schedule risks
- task sequence by day or rough block

Recommended plan-level section:

```markdown
## Schedule Context

- Planning window:
- Fixed commitments:
- Flexible blocks:
- Milestones:
- Schedule risks:
- Review after:
```

Plans own sequence and tradeoffs. If a schedule choice has durable rationale, create or link a `decision` note.

### Date-Bound Task Fields

Tasks can carry schedule fields in the body under `## State` or a nearby `## Schedule` section.

Recommended task schedule shape:

```markdown
## Schedule

- Target date:
- Due date:
- Waiting until:
- Check date:
- Review after:
- Time sensitivity:
```

Rules:

- `Due date` means the task has a real deadline or commitment.
- `Target date` means intended work timing without hard commitment.
- `Waiting until` means action should not happen before that date or condition.
- `Check date` means inspect status or external input on that date.
- `Review after` should align with frontmatter `review_after` when the task is time-sensitive.
- `Time sensitivity` can be plain text such as `hard deadline`, `soft target`, `waiting`, or `monitor`.

Do not add new frontmatter fields for these in P4-T5. Body-level schedule fields are sufficient for v1.

### Project Schedule Context

Project notes may own durable schedule facts:

- launch windows
- committed deadlines
- important milestones
- standing constraints
- phase windows

Project schedule facts should link to supporting plans, decisions, daily notes, captures, or sources when the schedule depends on evidence.

If a date changes project truth or roadmap sequence, update the project note and record rationale. If consequential, ask Mithun.

### Schedule Update Cadence

Use schedule review at these points:

1. Start-of-day sync
   - update the daily note `Schedule Notes`
   - link date-bound tasks for today
   - check Schedule Outlook if it exists
   - surface conflicts under daily note or Schedule Outlook

2. During-day changes
   - record meaningful schedule changes in the daily note
   - update affected task or plan notes when action state changes
   - update Schedule Outlook only if visibility changes for today or the week

3. End-of-day review
   - move cross-day commitments into task, plan, project, or Schedule Outlook links
   - update waiting/check/review dates on owning tasks
   - carry forward only links, not copied schedule blocks

4. Weekly review
   - update week-level schedule context
   - collect upcoming date-bound work
   - identify schedule risks or conflicts
   - update Schedule Outlook for the next planning window

### Conflict And Risk Rules

Record a schedule conflict when:

- two commitments appear to occupy the same window
- a `Now` priority conflicts with a fixed commitment
- a task due date conflicts with plan sequence
- a project milestone conflicts with another active project or personal constraint
- a waiting/check date has passed without review

Conflict handling:

- record the conflict in the daily note, weekly review, Schedule Outlook, or affected plan
- update owning task/plan/project notes when state or truth changes
- ask Mithun when resolving the conflict would drop, defer, cancel, or reprioritize consequential work
- create a decision note when the tradeoff has durable rationale

### Relationship To Active Priorities

The active priorities surface answers "what matters now." Schedule Outlook answers "what is time-bound or upcoming."

Rules:

- Active Priorities can link to Schedule Outlook under review context.
- Schedule Outlook can link to Active Priorities under source context.
- A date-bound item does not automatically become a priority.
- A priority without a schedule can still be current.
- If schedule pressure changes priority, update the owning task/plan/project note and refresh Active Priorities.

### Relationship To Reminder Behavior

P4-T5 records dates and review windows. It does not define reminder delivery.

Reminder behavior belongs to `P4-T6`. Until then:

- record reminder candidates as task schedule fields or Schedule Outlook rows
- do not define notification cadence
- do not assume primary-channel pings
- do not create external calendar reminders

### Anti-Patterns

- creating a `calendar` note type
- creating `04-operating/calendar/`
- treating Schedule Outlook as the source of truth for commitments
- recording deadlines only in daily notes
- treating every target date as a hard deadline
- turning schedule pressure into priority changes without updating owning notes
- resolving schedule conflicts silently when tradeoffs are consequential
- creating external calendar events, invites, or reminders
- importing external events as if v1 supports calendar sync
- letting stale Schedule Outlook entries remain current after `review_after`

### Example Flow

1. A daily note records a fixed commitment from 10:00 to 11:00 and a flexible block for `[[Define internal calendar-like planning artifacts]]`.
2. `05-system/indexes/Schedule Outlook.md` links the daily note under `Today` and lists the P4-T5 task under `Upcoming Date-Bound Work` as a target, not a hard due date.
3. If the target slips, the task note updates its `## Schedule` section and `## State History`.
4. If the slip affects the Phase 4 roadmap, the phase plan or project note is updated and the schedule risk is recorded.
5. No external calendar event, invite, or reminder is created.

### P4-T5 Finding

Internal schedule awareness should be a linked markdown planning layer, not a calendar subsystem. Daily notes hold today's manual schedule context, plans hold week and project schedule structure, tasks hold date-bound action details, projects hold durable schedule truth, and Schedule Outlook is only an index for visibility. This gives Codex Brain enough schedule awareness for v1 without violating the no-external-calendar boundary.

### Intent-Level Summary

`P4-T5` defines internal calendar-like planning so Codex Brain can stay aware of time, commitments, deadlines, waiting dates, and schedule conflicts while remaining inside the markdown memory contract. The design reduces planning friction by making schedule pressure visible and linked to owners, but leaves external calendar sync and reminder delivery out of v1.

## P4-T6 - Reminder And Follow-Up Behavior In The Primary Channel

Status: completed on 2026-04-13

### Purpose

Reminder and follow-up behavior should help Mithun notice the right thing at the right time without turning Codex Brain into noise.

In Phase 4, reminders are defined as governed primary-channel prompts based on markdown artifacts. They are not external notifications, calendar alerts, background jobs, or autonomous side effects yet. Runtime delivery belongs to Phase 5, and side-effectful capabilities belong to Phase 6.

### Boundary

P4-T6 defines:

- what reminder candidates are
- where reminder and follow-up intent is recorded
- when Codex Brain may surface reminders in the primary channel
- how reminders are bundled, deferred, dismissed, or escalated
- how reminder outcomes update owning notes
- what requires Mithun confirmation

P4-T6 does not define:

- a notification service
- push notifications
- SMS, email, Discord, Slack, or app alerts
- external calendar reminders
- background polling jobs
- OS-level alarms
- autonomous outreach
- a new reminder note type

### Canonical Type Decision

Use existing note types only:

- `task` owns reminders, follow-ups, waiting states, check dates, and action outcomes
- `daily` surfaces reminder candidates and same-day follow-up context
- `plan` owns reminder cadence when it belongs to a plan or weekly review
- `project` owns durable follow-up obligations or deadlines tied to project truth
- `index` surfaces reminder visibility through Active Priorities or Schedule Outlook
- `decision` owns durable reminder-policy choices when rationale matters
- `profile` owns confirmed reminder preferences after repeated evidence or Mithun confirmation

Do not create a `reminder` note type. Do not create a reminder folder.

### Reminder Candidate Sources

Reminder candidates can come from:

- task `## Schedule` fields such as `Due date`, `Target date`, `Waiting until`, `Check date`, or `Review after`
- task `## State` values such as `waiting`, `blocked`, `deferred`, or `active`
- plan `## Schedule Context`, milestones, sequence, or review dates
- daily note `## Open Loops`, `## End Of Day Review`, or `## Tomorrow Setup`
- weekly review `## Normalization Queue`, `## Next Week Setup`, or carried-forward work
- Active Priorities `Now`, `Next`, `Waiting Or Blocked`, and `Watchlist`
- Schedule Outlook date-bound work and waiting/check rows
- project deadlines, launch windows, or durable schedule constraints
- explicit Mithun request: "remind me", "follow up", "check this", or equivalent

Reminder candidates should become task notes when they require action beyond the current note.

### Task Reminder Section

Task notes may include a body-level reminder section:

```markdown
## Reminder

- Reminder intent:
- Trigger:
- Earliest surface:
- Latest useful surface:
- Surface during:
- Noise risk:
- Last surfaced:
- Outcome:
```

Field meanings:

- `Reminder intent`: what the reminder should help with.
- `Trigger`: date, review condition, waiting condition, blocker change, daily sync, weekly review, or explicit user request.
- `Earliest surface`: first reasonable date or context to mention it.
- `Latest useful surface`: point after which the reminder is stale or should escalate/review.
- `Surface during`: start-of-day sync, end-of-day review, weekly review, active-priorities review, or explicit check-in.
- `Noise risk`: low, normal, or high, recorded as plain text.
- `Last surfaced`: date or context when Codex Brain last mentioned it.
- `Outcome`: done, snoozed, dismissed, escalated, waiting, blocked, or converted to another owner.

These are body fields, not new frontmatter fields.

### Reminder Types

| Type | Meaning | Default Handling |
| --- | --- | --- |
| `check-in` | Ask whether an item still matters or needs review. | Surface during daily or weekly review. |
| `follow-up` | Prompt action on a waiting response, loose thread, or commitment. | Surface when check date or condition arrives. |
| `deadline` | Time-bound work with a real due date. | Surface earlier than the due date when useful; do not assume external alerts. |
| `blocker` | Work is blocked and needs an unblock decision or input. | Surface at review cadence or when active priority is affected. |
| `carry-forward` | Work kept moving across daily/weekly boundary. | Surface when repeated carry-forward suggests friction. |
| `preference-review` | A repeated signal may imply a stable preference. | Surface as candidate, not profile truth. |
| `project-feedback` | Feedback about Codex Brain or a project may need evaluation. | Surface through feedback/evaluator workflow. |

### Primary-Channel Behavior

Until Phase 5 defines the actual runtime surface, "primary channel" means the main interaction path where Mithun talks with Codex Brain.

Reminder behavior in that channel should follow these rules:

- Surface reminders during natural review moments first: start-of-day sync, end-of-day review, weekly review, active-priorities review, or explicit "what should I remember?" requests.
- Bundle reminders by relevance instead of sending scattered prompts.
- Lead with at most one to three reminders unless Mithun asks for the full queue.
- Separate actionable reminders from FYI/watchlist items.
- State why the reminder is being surfaced and link the owning note.
- Offer a clear next state: act now, keep, snooze, dismiss, delegate to task/plan update, or ask for clarification.
- Do not repeat the same reminder unchanged if it was recently surfaced and no context changed.
- Do not interrupt purely because a target date exists; check priority, due date, current context, and noise risk.

Example primary-channel shape:

```text
Three follow-ups are due for review:
1. [[Task]] - waiting on X since YYYY-MM-DD. Keep, snooze, or close?
2. [[Task]] - target date is today, but it is not in Now. Promote or defer?
3. [[Project Feedback]] - repeated friction appeared in three daily notes. Review now or put in weekly review?
```

### Noise Control Rules

Reminder behavior should reduce friction, not create ambient pressure.

Default noise controls:

- cap normal reminders to one to three surfaced items per review moment
- suppress reminders with no clear action, owner, or review condition
- suppress repeated reminders until context changes or `review_after` arrives
- bundle similar reminders under one review prompt
- use weekly review for low-urgency pattern reminders
- use daily sync for current work reminders
- use active priorities for attention reminders
- use Schedule Outlook for date-bound visibility
- ask Mithun before turning a candidate preference into a stable reminder style

High-noise reminders should require explicit Mithun confirmation before becoming recurring behavior.

### Snooze, Dismiss, And Escalate

Snooze:

- use when the reminder remains valid but should return later
- update the owning task or plan review date, check date, or `## Reminder` fields
- record reason when useful

Dismiss:

- use when the reminder is no longer useful but the underlying task may remain
- update `Last surfaced` and `Outcome`
- if dismissing means cancelling or archiving work, apply P4-T4 transition rules

Escalate:

- use when the reminder exposes a conflict, risk, repeated carry-forward, or unresolved decision
- create or update the owning task, plan, decision, project, weekly review, backlog item, or upgrade
- ask Mithun when escalation would change project truth, profile truth, priority order, roadmap sequence, or capability/runtime behavior

### Follow-Up Rules

Follow-ups should become task notes when they survive the current note.

Use follow-ups for:

- waiting on someone or something
- checking whether a blocked item is unblocked
- reviewing a due or target date
- revisiting a project decision
- checking a preference candidate
- evaluating repeated friction
- confirming a loose commitment

Follow-up fields should live in the owning task body. Daily notes and weekly reviews may surface them, but should not be the only place they exist.

### Reminder Update Cadence

1. Start-of-day sync
   - review tasks due, target-date tasks, waiting/check dates, and active priorities
   - surface only the few reminders that affect today
   - update daily note and owning tasks after decisions

2. During-day interaction
   - surface reminders only when Mithun asks, context makes them relevant, or a reminder is tied to the current work
   - avoid unrelated nudges

3. End-of-day review
   - identify missed, snoozed, dismissed, and carried-forward follow-ups
   - update owning task/plan notes
   - create tasks for open loops that survive the day

4. Weekly review
   - review low-urgency reminders, repeated carry-forward, stale waiting items, repeated friction, and preference candidates
   - normalize durable outputs into tasks, decisions, profile candidates, backlog items, upgrades, project updates, or research

### Confirmation Rules

Ask Mithun before:

- recurring reminders become default behavior
- high-frequency reminders are enabled
- a reminder changes stable profile preferences
- a reminder cancels, archives, or indefinitely defers consequential work
- a reminder escalates project feedback into roadmap or behavior changes
- a reminder touches capability boundaries, runtime routing, self-evolution, or external integrations
- evidence is ambiguous and the reminder would pressure a meaningful choice

No confirmation is needed to:

- surface a due review item during daily or weekly review
- ask whether a waiting item is still waiting
- list reminders explicitly requested by Mithun
- update `Last surfaced` after a reminder is shown
- snooze a low-risk reminder when Mithun says to check later

### Preference Learning Boundary

Reminder preferences are profile candidates until confirmed or repeatedly evidenced.

Daily and weekly notes may record:

- Mithun ignores repeated reminders in a category
- Mithun acts on certain reminder formats
- Mithun asks for fewer or more reminders
- a reminder style creates friction

Stable reminder preferences belong in `profile` only after repeated evidence or explicit confirmation. Conflicting reminder preferences should be represented and clarified rather than silently choosing one.

### Relationship To Later Phases

Phase 5 should define:

- the actual primary communication channel
- whether any background loop exists
- how runtime checks markdown artifacts for due reminders
- how surfaced reminders are logged or inspected

Phase 6 should define:

- capability records for side-effectful reminder delivery
- approval modes for notifications or external messages
- failure behavior for missed or duplicated reminders
- rollback or correction behavior for accidental reminders

P4-T6 only defines the product rules and memory boundaries.

### Anti-Patterns

- creating a `reminder` note type
- creating a reminders folder
- treating target dates as permission to nag
- surfacing every due item in one noisy dump
- repeating the same reminder without context change
- keeping follow-ups only in daily notes
- changing task state only through a reminder prompt without updating the task note
- turning reminder preferences into stable profile facts from one interaction
- creating external calendar reminders
- sending notifications through unapproved channels
- using reminder behavior as hidden self-modification

### Example Flow

1. A task includes `Check date: 2026-04-20` and `Reminder intent: see whether the blocker cleared`.
2. During the start-of-day sync on 2026-04-20, Codex Brain surfaces the task as one of up to three reminders.
3. Mithun says to snooze it until Friday.
4. Codex Brain updates the task `## Reminder`, `## Schedule`, and `## State History`; it may mention the snooze in the daily note.
5. If the same task is snoozed repeatedly, weekly review treats it as a friction or scope signal.
6. No external notification, calendar reminder, or unapproved channel message is created.

### P4-T6 Finding

Reminder behavior should be a review-and-conversation layer over markdown-owned work. The right v1 behavior is not "ping Mithun about everything"; it is to surface a small number of relevant follow-ups at natural review moments, explain why they matter, and update the owning task, plan, project, profile candidate, decision, or review artifact based on Mithun's response.

### Intent-Level Summary

`P4-T6` defines reminder and follow-up behavior so Codex Brain can reduce dropped threads without becoming noisy or overreaching. Reminders stay accountable to local markdown owners, surface through the primary channel at review moments, and require confirmation before they become recurring preferences, project changes, capability changes, or external side effects.
