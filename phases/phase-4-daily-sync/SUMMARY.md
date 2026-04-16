# Phase 4 Summary

Status: completed

## Completed

- Phase 4 artifact stubs created on 2026-04-13
- pre-Phase-4 alignment checkpoint recorded on 2026-04-13
- Phase 4 context updated to include feedback capture, preference/profile candidates, and evaluator inputs as daily operating signals
- `P4-T1 - Define the daily-note structure` completed on 2026-04-13
- daily note ownership boundary, path convention, frontmatter template, body template, sync cadence, promotion rules, and carry-forward rules recorded in `RESEARCH.md`
- `P4-T2 - Define the weekly review or synthesis artifact` completed on 2026-04-13
- weekly review canonical type, path convention, frontmatter template, body template, review cadence, normalization rules, carry-forward rules, and anti-patterns recorded in `RESEARCH.md`
- `P4-T3 - Define the active priorities surface` completed on 2026-04-13
- active priorities canonical type, path convention, frontmatter template, body template, update cadence, selection rules, priority change rules, and anti-patterns recorded in `RESEARCH.md`
- `P4-T4 - Define task and plan state transitions` completed on 2026-04-13
- task and plan execution state models, transition events, create/promote/defer/block/wait/carry-forward/close/reopen rules, confirmation rules, and anti-patterns recorded in `RESEARCH.md`
- `P4-T5 - Define internal calendar-like planning artifacts` completed on 2026-04-13
- internal schedule artifact layers, Schedule Outlook index, daily schedule notes, plan schedule context, task schedule fields, project schedule context, schedule update cadence, conflict rules, and anti-patterns recorded in `RESEARCH.md`
- `P4-T6 - Define reminder and follow-up behavior in the primary channel` completed on 2026-04-13
- reminder source rules, task reminder section, reminder types, primary-channel behavior, noise controls, snooze/dismiss/escalate rules, follow-up rules, update cadence, confirmation rules, preference-learning boundary, and anti-patterns recorded in `RESEARCH.md`
- Phase 4 exit gate passed: the planning layer is useful enough to support a real pilot

## Current Objective

- continue to `Phase 5 - Companion Runtime And Persistence`

## Remaining Open

- none for Phase 4
- next open work starts with `P5-T1 - Define the first interaction surface`

## Current Finding

Phase 4 starts from the completed memory and ingestion contracts. The daily operating layer should make current context visible without violating the ownership boundaries established in Phase 2 and Phase 3.

The pre-Phase-4 alignment adds a sharper requirement for the daily operating layer: it should capture not only plans and priorities, but also project feedback, friction signals, preference candidates, and possible self-improvement inputs. Daily notes can surface these signals, but stable profile changes, project evolution, model routing, and self-improvement capabilities still require the appropriate normalization, decision, or capability workflow.

`P4-T1` defines the daily note as a short-lived but durable operating surface. It owns the day: current context, top priorities, manually known schedule notes, active-work links, same-day open loops, captures/sources touched, review signals, brief logs, and end-of-day review. It does not own durable tasks, profile facts, project truth, decisions, research conclusions, or synthesis.

Daily notes use `04-operating/daily/YYYY-MM-DD.md`, flat Phase 2 frontmatter with `type: daily`, and existing statuses only. The note begins as `status: active`, can become `status: stable` after daily close review, and remains `recency: time-bound`.

The core update rule is ownership discipline: same-day context can stay in the daily note, but anything that survives the day, changes durable truth, affects future behavior, or requires action must move to the canonical owner and link back to evidence. Feedback, friction, preference candidates, `/intent`-style ideas, and evaluator inputs are captured as signals first and normalized later.

`P4-T2` defines the weekly review as a `plan` note, not a new `weekly` note type. It uses `04-operating/plans/YYYY-Www Weekly Review.md` and reviews a time-bound operating window: daily notes, priorities, completed work, carried-forward work, stale or blocked items, and signals that need normalization.

The weekly review is the normalization checkpoint between daily operating notes and durable memory. It can summarize patterns from daily notes, but durable outputs still move to the canonical owner: tasks own actions, decisions own durable choices, profile notes own confirmed or recurring personal context, project notes own project truth, research notes own investigations, and synthesis/concept/entity notes own reusable knowledge.

Weekly review can set up candidate priorities for the next week, but the persistent active-priorities surface remains open for `P4-T3`. It can propose task and plan state changes, but final transition rules remain open for `P4-T4`. It can record internal schedule-like constraints, but detailed internal calendar-like planning remains open for `P4-T5`.

`P4-T3` defines the active priorities surface as an `index` dashboard, not a new `priority` note type. It uses `05-system/indexes/Active Priorities.md` as the stable current-priority entry point. The dashboard owns visibility and attention order only.

The active priorities surface links to the notes that own work and truth: tasks own action state, plans own sequencing and tradeoffs, projects own durable project truth, decisions own rationale, profile notes own confirmed operating context, daily notes own day-level context, and weekly reviews own week-level review. The dashboard should keep one to three items in `Now`, keep real but non-current work in `Next`, separate blocked work from actionable work, and preserve review links to daily and weekly notes.

Priority changes are safe when they only adjust dashboard ordering or visibility and the owning notes already support the change. If a priority change implies task state, plan sequence, project status, durable decision, inferred preference, reminder behavior, or consequential deferral/cancellation, the owning note or Mithun confirmation is required.

`P4-T4` defines task and plan transitions without expanding frontmatter lifecycle status. Existing Phase 2 statuses remain the only YAML lifecycle statuses. Execution state lives in task and plan note bodies under `## State`, with task states such as `proposed`, `active`, `waiting`, `blocked`, `deferred`, `done`, `cancelled`, and `superseded`, and plan states such as `proposed`, `active`, `paused`, `blocked`, `deferred`, `completed`, `cancelled`, and `superseded`.

The transition rule is that daily notes, weekly reviews, and active priorities may trigger or surface state movement, but the owning task or plan note records the actual change, reason, evidence, review date, outcome, and state history. Create, promote, wait, block, defer, carry-forward, split, merge, complete, cancel, supersede, and reopen events are now defined.

Consequential transitions require Mithun confirmation when they drop, cancel, archive, or indefinitely defer important work; resolve conflicting commitments; change project intent or roadmap sequence; depend on inferred preference; or touch self-evolution, runtime routing, or capability boundaries.

`P4-T5` defines internal schedule awareness as a linked markdown planning layer, not a calendar subsystem. It uses existing note types only: daily notes for today's manual schedule context, plans for week and project schedule structure, tasks for date-bound action details, projects for durable schedule truth, and indexes for schedule visibility.

The optional schedule dashboard is `05-system/indexes/Schedule Outlook.md` with `type: index`. It links to daily notes, weekly reviews, active priorities, tasks, plans, and projects, but it does not own commitments, deadlines, milestones, or follow-ups.

P4-T5 explicitly does not add external calendar read/write, event import, invite creation, attendee management, event reminders, a `calendar` note type, a calendar folder, or hidden scheduling automation. It leaves reminder delivery to `P4-T6`.

`P4-T6` defines reminders as governed primary-channel prompts based on markdown artifacts, not external notifications or autonomous side effects. Reminder candidates come from tasks, schedule fields, review dates, daily notes, weekly reviews, active priorities, Schedule Outlook, project constraints, and explicit Mithun requests.

Reminder behavior is intentionally bounded: surface one to three relevant items at natural review moments, explain why each is being surfaced, link the owning note, and offer a clear next state such as act now, keep, snooze, dismiss, escalate, or clarify. Reminder outcomes update owning task, plan, project, decision, profile candidate, daily, weekly, or dashboard artifacts as appropriate.

P4-T6 does not add notification infrastructure, push messages, SMS, email, chat app alerts, external calendar reminders, background polling jobs, OS alarms, autonomous outreach, a `reminder` note type, or a reminder folder. Runtime delivery belongs to Phase 5; side-effectful reminder capabilities belong to Phase 6.

Phase 4 now defines a usable daily operating layer: daily notes, weekly reviews, active priorities, task/plan transitions, internal schedule awareness, and reminder/follow-up behavior all preserve Phase 2 ownership and Phase 3 normalization boundaries.

## Intent-Level Task Summaries

- `P4-T1`: Daily notes exist to keep Codex Brain synchronized with Mithun's real day without becoming a messy task database or hidden memory mutation layer; they capture the living edge of work, friction, preferences, and ideas while forcing lasting changes through explicit notes, evidence links, and review.
- `P4-T2`: Weekly review exists to compound from daily operating context without letting daily noise become hidden truth; it turns repeated signals, friction, unfinished work, and useful ideas into explicit tasks, decisions, profile candidates, research, synthesis, backlog items, or upgrades with evidence links.
- `P4-T3`: The active priorities surface exists to keep current attention visible across sessions without becoming a duplicate task manager; it shows what matters now, what is next or blocked, and links every priority back to the note that owns the work, evidence, or decision.
- `P4-T4`: Task and plan transitions exist to move work forward without losing accountability; promote, defer, block, carry-forward, close, supersede, and reopen decisions are recorded in owning notes with evidence links and confirmation when ambiguity is consequential.
- `P4-T5`: Internal calendar-like planning exists to make time, commitments, deadlines, waiting dates, and schedule conflicts visible inside markdown artifacts, reducing planning friction without adding external calendar sync or reminder delivery to v1.
- `P4-T6`: Reminder and follow-up behavior exists to reduce dropped threads without becoming noisy or overreaching; reminders stay accountable to local markdown owners, surface through the primary channel at review moments, and require confirmation before recurring preferences, project changes, capability changes, or external side effects.
