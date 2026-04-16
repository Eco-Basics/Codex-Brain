# Phase 1 Research

## Sources To Review

- `docs/foundation/intent.md`
- `ROADMAP.md`
- `REQUIREMENTS.md`

## Research Focus

- hidden assumptions
- vague or overloaded language
- missing success criteria
- roadmap implications of any corrected intent

## P1-T1 Second-Pass Intent Review Notes

Date: 2026-04-13

### Review Method

Reread the intent from the top as if it were being encountered fresh, then challenged the major goals, constraints, and success criteria against the current roadmap and requirement set.

This pass did not add new live interview answers from Mithun. It is an artifact-based second-pass review of the approved intent, intended to catch weak framing before deeper project-definition work begins.

### Second-Pass Verdict

The core intent still holds.

Codex Brain should remain a coherent personal companion backed by an Obsidian-compatible second brain, not a generic chat surface, not a disconnected automation bundle, and not a pure agent orchestration platform.

The strongest parts of the intent are:

- the markdown/text durable memory boundary
- Obsidian as the long-lived memory source of truth
- the insistence on one coherent companion rather than separate bots
- truth-first interaction across all functional modes
- capability-class autonomy rather than vague internal/external permission rules
- staged delivery before broad autonomy or multi-agent complexity

No immediate requirement or roadmap rewrite is needed for `P1-T1` alone. The next task should make the remaining assumptions and gaps explicit before deciding whether wording changes are needed.

### Major Goal Review

#### Goal: one coherent companion

Confirmed.

The intent correctly resists turning the system into several unrelated bots, dashboards, agents, and scripts. This matters because the product value depends on continuity and relationship, not only tool access.

Risk to watch:

- "cofounder, coach, assistant, and friend" can become too broad if each role grows its own behavior, memory, and interface model.

Current interpretation should stand:

- one companion
- role shifts affect task emphasis
- truth-first tone remains stable

#### Goal: persistent second brain

Confirmed.

The Obsidian and markdown-first direction is the clearest durable design decision in the intent. It gives the system a stable memory interface even if the runtime, LLM provider, or worker backend changes later.

Risk to watch:

- "LLM-maintained wiki" can hide the hard part: update rules, merge rules, recency handling, provenance, and conflict resolution.

Roadmap implication:

- Phase 2 must define memory update invariants before ingestion expands.

#### Goal: cloud-hosted operating layer

Confirmed, but still underspecified.

The VPS requirement is directionally clear: the system should not depend on one local machine or one chat thread. What remains open is the actual runtime surface, process model, operational evidence model, and restart behavior.

Roadmap implication:

- Phase 5 is the right place to define runtime behavior before locking a stack.
- Phase 1 does not need to resolve uptime targets.

#### Goal: daily sync and active context

Confirmed, but this remains one of the most overloaded phrases.

The current interpretation is good: daily sync means rolling memory, current goals, active projects, open loops, schedules, priorities, and recent activity. It is not just calendar integration.

Risk to watch:

- the system could become noisy if "sync" turns into constant reminders or unfocused daily summaries.

Roadmap implication:

- Phase 4 needs explicit cadence, priority-surface, and reminder-boundary rules.

#### Goal: controlled tool and agent use

Confirmed.

The intent is correct that tools and agents should expand capability without defining the product shell.

Risk to watch:

- the allowed-without-per-item-approval list is broad. It includes deployment, VPS configuration changes, automations with side effects, and GitHub administration. Those may be appropriate inside an approved project scope, but they need evidence, audit trails, and rollback expectations before real use.

Roadmap implication:

- Phase 6 must convert the autonomy matrix into operational capability records, not leave it as general permission language.

### Constraint Review

#### Durable memory remains markdown/text-only

Confirmed as a hard constraint.

This is the most important simplifier in the project. Other media types should remain upstream conversion problems.

#### URL content must become markdown before durable ingestion

Confirmed.

The Obsidian web clipper default is reasonable for supported sources, but implementation should distinguish "supported by clipper" from "supported by Codex Brain" so failure behavior is explicit.

#### Obsidian is source of truth

Confirmed.

This protects the project from becoming locked to one chat system or one LLM provider.

#### v1 calendar support is internal

Confirmed.

External calendar integration should not be pulled into early phases unless the daily-sync design later proves it is blocking usefulness.

#### Explicit approvals and visible evolution

Confirmed.

The intent's hidden-drift concern is important. The system should make durable workflow changes through documented upgrade, backlog, thread, or capability artifacts.

### Success Criteria Review

The current success criteria are directionally strong but not yet operational enough.

Strong criteria:

- feels like one system
- memory compounds over time
- text and markdown ingestion stay clean
- cloud availability matters
- tool and agent coordination is controlled
- improvement happens through explicit refinement

Criteria that need sharpening later:

- "helps me think, decide, and act" needs concrete pilot scenarios
- "available when I need it" needs a practical v1 availability target
- "gets more useful" needs evidence rules, not just subjective feel
- "daily sync" needs a minimum useful cadence and noise boundary

Roadmap implication:

- Phase 7 should choose one real pilot workflow with prewritten success criteria rather than trying to validate the full product vision at once.

### Second-Pass Questions To Carry Into P1-T2

- What are the minimum behaviors that make the system feel like one companion rather than a polished command runner?
- What is the first source-of-truth vault layout that prevents memory drift without becoming heavy?
- What side-effectful actions from the autonomy matrix require capability records before they can be treated as allowed in practice?
- What exact daily or weekly sync output would be useful enough to keep, but not noisy?
- What is the first end-to-end pilot workflow that proves real value within the roadmap?

### P1-T1 Outcome

`P1-T1` is complete.

The intent survived second-pass scrutiny. The review did not overturn the core direction, but it identified areas that need explicit assumption and gap tracking in `P1-T2`.

## P1-T2 Assumptions, Gaps, And Ambiguous Phrases

Date: 2026-04-13

### Review Method

Converted the `P1-T1` second-pass review into explicit assumptions, gaps, and ambiguous phrases. This pass does not rewrite requirements or roadmap sequencing. It identifies what should be compared in `P1-T3`, tightened in `P1-T4`, or moved to `threads/` or `backlog/` in `P1-T5`.

Severity terms:

- `High`: likely to affect multiple downstream phases or product safety/usefulness
- `Medium`: important, but already has a reasonable phase home
- `Low`: wording or execution detail that should be clarified later without blocking Phase 1

### Confirmed Assumptions Safe To Carry Forward

#### A1: Markdown/text remains the durable memory boundary

- Severity: low risk
- Linked requirements: `R1`, `R3`, `R4`
- Current assumption: all durable knowledge eventually becomes markdown or plain text, even when the source starts as URL, voice, image, document, or other media.
- Why it is safe: this is repeatedly stated in the intent and requirements and is the main simplifier for the knowledge system.
- Handling: keep as hard project truth.

#### A2: Obsidian is the long-lived source of truth

- Severity: low risk
- Linked requirements: `R2`, `R13`
- Current assumption: the Obsidian-compatible vault remains valuable independent of any one LLM, runtime, or chat surface.
- Why it is safe: this is central to the project and protects against provider/runtime lock-in.
- Handling: preserve; Phase 2 should define the vault contract.

#### A3: One companion is preferred over role-specific bots

- Severity: medium risk
- Linked requirements: `R6`, `R10`, `R13`
- Current assumption: cofounder, coach, assistant, and friend are modes or perspectives inside one companion, not separate products or agents.
- Why it is safe enough: the intent explicitly prefers one coherent companion.
- Risk: it still needs a behavioral contract so role changes do not fragment memory, interface, or tone.
- Handling: carry forward, but tighten in `P1-T4` if needed.

#### A4: Calendar support is internal in v1

- Severity: low risk
- Linked requirements: `R5`, `R9`, `R12`
- Current assumption: v1 schedule awareness can be represented through internal planning artifacts rather than external calendar integration.
- Why it is safe: it reduces early integration scope and matches the current requirement set.
- Handling: preserve unless Phase 4 proves external calendar integration is blocking usefulness.

#### A5: Tools and agents are subordinate capabilities

- Severity: medium risk
- Linked requirements: `R8`, `R10`, `R11`
- Current assumption: tools, MCPs, worker backends, and other agents extend the companion but do not define the product shell.
- Why it is safe enough: this protects the product from becoming a generic orchestration layer.
- Risk: capability boundaries must become operational before side-effectful actions are allowed in practice.
- Handling: carry into Phase 6.

### High-Value Gaps And Risky Assumptions

#### G1: "One coherent companion" lacks a concrete behavioral contract

- Severity: high
- Linked requirements: `R6`, `R10`, `R13`
- Ambiguity: the intent says the system should feel like one companion, but does not yet define the minimum observable behaviors that create that feeling.
- Risk: the system could become a normal command runner with a memory folder, or it could split into role-specific behavior that feels inconsistent.
- Candidate clarification: one companion means shared memory, shared priorities, consistent truth-first style, consistent permission boundaries, and role shifts that change emphasis rather than identity.
- Likely phase home: Phase 5 runtime behavior, with requirement wording checked in `P1-T4`.

#### G2: "Daily sync" is still overloaded

- Severity: high
- Linked requirements: `R5`, `R9`, `R12`, `R13`
- Ambiguity: daily sync includes activity, schedule, priorities, current intentions, open loops, recent conversations, and active projects.
- Risk: without cadence and noise boundaries, the system could either do too little to be useful or produce constant low-value reminders.
- Candidate clarification: Phase 4 should define daily, weekly, priority, and reminder surfaces separately.
- Likely phase home: Phase 4.

#### G3: Memory update invariants are not defined yet

- Severity: high
- Linked requirements: `R1`, `R2`, `R13`
- Ambiguity: "LLM-maintained wiki" sounds clear, but the hard rules for safe edits are not defined.
- Risk: summaries, entity notes, synthesis notes, and indexes could drift, duplicate, overwrite nuance, or erase provenance.
- Candidate clarification: Phase 2 must define update rules for recency, provenance, merge behavior, conflict handling, archival, and correction.
- Likely phase home: Phase 2.

#### G4: Autonomy defaults are broader than the operational evidence model

- Severity: high
- Linked requirements: `R8`, `R10`, `R11`
- Ambiguity: several actions are listed as allowed without per-item approval, including GitHub administration, deployments, side-effectful automations, and VPS configuration changes.
- Risk: "allowed" could be mistaken for "safe to execute now" before capability records, audit trails, rollback expectations, and scope boundaries exist.
- Candidate clarification: until Phase 6 defines capability records, broad side-effectful actions should be treated as directionally approved categories rather than operationally ready actions.
- Likely phase home: Phase 6, with possible requirement wording check in `P1-T4`.

#### G5: "Effectively always available" has no v1 availability target

- Severity: medium
- Linked requirements: `R7`, `R11`
- Ambiguity: the intent interprets "27/4" as always available, but does not set uptime, restart, access, or recovery expectations.
- Risk: runtime work could overbuild operations too early or underbuild persistence.
- Candidate clarification: v1 should define practical availability in terms of remote access, restart recovery, persistent artifacts, and inspectable logs rather than formal SLA.
- Likely phase home: Phase 5.

#### G6: The primary communication channel is not defined

- Severity: medium
- Linked requirements: `R5`, `R6`, `R7`, `R12`
- Ambiguity: the intent says the companion can message Mithun through a single defined channel, but the channel is not specified in current Codex Brain artifacts.
- Risk: reminder, sync, and runtime decisions may fragment across interfaces.
- Candidate clarification: define a first primary interaction path before building runtime behavior.
- Likely phase home: Phase 5, possibly a Phase 0 artifact gap to acknowledge during `P1-T4`.

#### G7: "Good sense of priority" is not operational

- Severity: medium
- Linked requirements: `R5`, `R12`, `R13`
- Ambiguity: the 30-day success definition includes developing and using a good sense of priority.
- Risk: prioritization could become subjective and untestable.
- Candidate clarification: priority should be represented through explicit artifacts, active goals, recency, commitments, deadlines, and user-confirmed importance.
- Likely phase home: Phase 4.

#### G8: Ingestion support needs explicit failure and support boundaries

- Severity: medium
- Linked requirements: `R1`, `R3`, `R4`, `R13`
- Ambiguity: supported URL-to-markdown ingestion via clipper is directionally clear, but "supported URL" is not yet a product contract.
- Risk: YouTube, X, and web capture may fail for source-specific reasons, causing the memory boundary to blur or require manual rescue.
- Candidate clarification: Phase 3 should define success, failure, fallback, naming, and provenance behavior for each early ingestion path.
- Likely phase home: Phase 3.

#### G9: Runtime reasoning-effort routing is a product ambiguity

- Severity: medium
- Linked requirements: `R5`, `R6`, `R8`, `R11`, `R12`
- Ambiguity: if Codex Brain acts as cofounder, coach, assistant, and memory maintainer, it should not always use the same reasoning depth for every action.
- Risk: always-high reasoning wastes time on routine work; always-medium reasoning weakens important decisions; always-extra-high reasoning may overthink normal execution.
- Candidate clarification: future runtime should route model/reasoning effort by task risk, ambiguity, and blast radius.
- Likely phase home: Phase 5 runtime design and Phase 6 capability rules.
- Note: the generic framework-level recommendation has already been added in `C:\Codex Documentation Home`; this item is the Codex Brain product/runtime counterpart and should be resolved in later phases, not here.

#### G10: The first end-to-end pilot workflow is not chosen

- Severity: medium
- Linked requirements: `R11`, `R12`, `R13`
- Ambiguity: success criteria are strong but broad; no single pilot workflow is selected yet.
- Risk: Phase 7 could try to prove the whole vision instead of proving one useful slice.
- Candidate clarification: choose one workflow that exercises capture, synthesis, planning, runtime interaction, and one governed capability.
- Likely phase home: Phase 7.

#### G11: Controlled sharing and external communication need workflow records

- Severity: high
- Linked requirements: `R8`, `R10`, `R11`
- Ambiguity: the intent distinguishes disallowed actions from explicitly defined sharing, messaging, uploads, sync, forms, and other external side effects.
- Risk: without workflow records, "explicitly defined" remains too vague to enforce.
- Candidate clarification: each allowed external side-effect workflow needs a written capability record with trigger, scope, approval rule, evidence, and failure behavior.
- Likely phase home: Phase 6.

#### G12: Product emphasis order is clear, but phase success must respect it

- Severity: medium
- Linked requirements: `R5`, `R12`, `R13`
- Ambiguity: the product emphasis is personal companion, then research second brain, then founder copilot, but several roadmap phases could drift toward technical memory infrastructure first.
- Risk: the project could build a clean knowledge system without quickly proving personal operating value.
- Candidate clarification: Phase 4 and Phase 7 should validate personal operating usefulness, not just knowledge correctness.
- Likely phase home: Phase 4 and Phase 7; check roadmap implications in `P1-T4`.

### Ambiguous Phrases To Tighten Later

| Phrase | Why It Is Ambiguous | Suggested Handling |
| --- | --- | --- |
| "one coherent companion" | Could mean one UI, one memory, one persona, one process, or all of these | Define observable companion behaviors in Phase 5 |
| "daily sync" | Mixes activity capture, schedule awareness, priorities, reminders, and rolling memory | Split into cadence, surfaces, and reminder rules in Phase 4 |
| "always available" | No practical v1 target or recovery expectation | Define restart/access/logging expectations in Phase 5 |
| "LLM-maintained wiki" | Hides edit, merge, correction, recency, and provenance rules | Define memory invariants in Phase 2 |
| "good sense of priority" | Useful but subjective | Represent priority with explicit artifacts and signals in Phase 4 |
| "explicitly configured agents" | Does not define connection records or permission inheritance | Define agent capability records in Phase 6 |
| "approved URL-to-markdown clipping flows" | Does not define source support, failure behavior, or fallback | Define ingestion contracts in Phase 3 |
| "single defined communication channel" | The channel itself is not selected in current product artifacts | Define first runtime interaction path in Phase 5 |
| "controlled way" | Could refer to approvals, logs, capability boundaries, or all of them | Convert to capability evidence rules in Phase 6 |
| "gets more useful" | Lacks evidence standard | Tie to pilot outcomes, reduced friction, and recurring artifact improvements in Phase 7 |

### P1-T2 Outcome

`P1-T2` is complete.

The unclear or risky parts of the intent are now explicit. No direct contradiction was found between the intent, requirements, and roadmap. The most important risks are not blockers; they are phase-design obligations for Phase 2, Phase 4, Phase 5, Phase 6, and Phase 7.

Recommended next task: `P1-T3`, comparing first-pass and second-pass conclusions to identify what changed, what held, and what should be considered for requirement or roadmap tightening in `P1-T4`.

## P1-T3 First-Pass / Second-Pass Delta Summary

Date: 2026-04-13

### Review Method

Compared the first-pass intent conclusions in `docs/foundation/intent.md` against the second-pass review notes from `P1-T1` and the assumption/gap audit from `P1-T2`.

This pass records what held, what became sharper, and what should be considered in `P1-T4`. It does not make requirement or roadmap edits.

### Executive Delta

The first-pass intent was directionally correct. The second pass did not overturn the project vision, requirement set, or roadmap sequence.

The meaningful delta is not a change in product direction. It is a change in precision:

- broad phrases now have concrete downstream design obligations
- several "allowed" autonomy categories are now understood as not operationally safe until capability records exist
- daily sync, availability, one-companion behavior, and memory maintenance need explicit contracts before implementation-heavy phases
- Codex Brain runtime reasoning-effort routing is now recognized as a product/runtime design concern for later phases

### What Held From The First Pass

#### H1: Product identity held

First-pass conclusion:

- Codex Brain is a coherent personal AI operating layer, not just a knowledge base, not just an agent platform, and not a generic chat app.

Second-pass result:

- confirmed without material change

Implication:

- keep the roadmap oriented around one companion plus one durable memory layer

#### H2: Durable memory boundary held

First-pass conclusion:

- durable memory should be Obsidian-compatible markdown/plain text
- other media and source types are upstream conversion problems

Second-pass result:

- confirmed as one of the strongest anchors

Implication:

- preserve `R1`, `R2`, `R3`, and `R4`
- Phase 2 and Phase 3 can proceed from this as hard truth

#### H3: Truth-first role behavior held

First-pass conclusion:

- role shifts affect functional emphasis, not tone
- truth-telling remains active across cofounder, coach, assistant, and friend modes

Second-pass result:

- confirmed, but the "one companion" behavioral contract needs to become more explicit later

Implication:

- preserve `R6`
- consider whether `P1-T4` should add wording that role modes do not create separate memory, persona, or permission models

#### H4: Capability-class autonomy held

First-pass conclusion:

- autonomy should be organized by explicit capability classes rather than an internal/external binary

Second-pass result:

- confirmed, but broad side-effectful permissions need operational capability records before execution

Implication:

- preserve `R8`
- Phase 6 must convert the matrix into actionable capability records

#### H5: Internal v1 calendar/planning held

First-pass conclusion:

- v1 calendar support means internal planning and artifact management, not external calendar integration

Second-pass result:

- confirmed

Implication:

- preserve `R9`
- Phase 4 should define internal cadence and planning surfaces before considering external calendars

#### H6: Product emphasis order held

First-pass conclusion:

- v1 emphasis is personal companion first, research second brain second, founder copilot third

Second-pass result:

- confirmed, with a warning that infrastructure phases should not lose personal operating usefulness

Implication:

- Phase 4 and Phase 7 should validate personal operating value, not only memory correctness

### What Became Sharper

#### S1: "One companion" now means observable continuity, not only branding

First-pass framing:

- one coherent companion over a pile of bots

Sharper second-pass interpretation:

- shared memory
- shared priorities
- stable truth-first style
- consistent permission boundaries
- role shifts that change emphasis rather than identity

Candidate `P1-T4` consideration:

- tighten `R6` or `R10` to make role coherence explicit

#### S2: "Daily sync" must be decomposed

First-pass framing:

- stay in sync with activities, schedules, priorities, and active context

Sharper second-pass interpretation:

- daily notes, weekly synthesis, active-priority surface, reminder boundaries, open-loop tracking, and internal schedule artifacts are related but separate concerns

Candidate `P1-T4` consideration:

- leave `R5` broad, but ensure Phase 4 tasks remain explicit enough to prevent noise

#### S3: "LLM-maintained wiki" must become memory invariants

First-pass framing:

- support a Karpathy-style maintained wiki

Sharper second-pass interpretation:

- safe edits require rules for provenance, recency, merge behavior, conflict handling, corrections, archival, and indexes

Candidate `P1-T4` consideration:

- add or refine requirement wording around memory update invariants, likely under `R2` or `R13`

#### S4: Autonomy permission categories need a readiness distinction

First-pass framing:

- some project/VPS/GitHub/automation actions are allowed without per-item approval

Sharper second-pass interpretation:

- "allowed category" does not mean "ready to execute immediately"
- operational readiness requires capability records, evidence, rollback expectations, and scope boundaries

Candidate `P1-T4` consideration:

- tighten `R8`, `R10`, or `R11` so capability definitions are required before side-effectful execution

#### S5: Runtime availability should be practical before formal

First-pass framing:

- cloud-hosted, effectively always available

Sharper second-pass interpretation:

- v1 should define remote access, restart recovery, persistent artifacts, inspectable logs, and failure visibility before formal uptime/SLA targets

Candidate `P1-T4` consideration:

- likely no requirement change needed if Phase 5 remains explicit

#### S6: Runtime reasoning effort is now a recognized product design variable

First-pass framing:

- not explicit in Codex Brain product intent

Sharper second-pass interpretation:

- a companion acting as cofounder, coach, assistant, memory maintainer, and capability executor should eventually route reasoning effort by task risk, ambiguity, and blast radius

Candidate `P1-T4` consideration:

- probably no immediate requirement change
- keep as Phase 5/6 design obligation unless it needs a broader runtime requirement

### What Did Not Change

- no change to the markdown/text durable memory boundary
- no change to Obsidian as source of truth
- no change to one companion over many bots
- no change to truth-first behavior
- no change to v1 internal calendar/planning scope
- no change to controlled tool and agent use
- no change to staged delivery before broad autonomy
- no change to the separation between Codex Brain product truth and the framework workspace in `C:\Codex Documentation Home`

### Potential P1-T4 Tightening Candidates

These are candidates only. `P1-T4` should decide whether to change actual requirements or roadmap wording.

1. Add memory update invariants explicitly.
   - Candidate target: `R2` or `R13`
   - Reason: the current requirements say Obsidian is source of truth and the knowledge base should operate at the edge of Mithun's topics, but do not explicitly require safe update rules.

2. Clarify autonomy operational readiness.
   - Candidate target: `R8`, `R10`, or `R11`
   - Reason: the autonomy matrix is directionally useful, but side-effectful actions should require capability records before execution.

3. Clarify one-companion role coherence.
   - Candidate target: `R6` or `R10`
   - Reason: roles should not become separate memory, persona, interface, or permission models unless later evidence justifies it.

4. Clarify daily sync boundaries.
   - Candidate target: `R5`
   - Reason: daily sync should reduce friction without becoming noisy; Phase 4 may already cover this without requirement changes.

5. Clarify primary communication channel.
   - Candidate target: roadmap Phase 5 or a note on Phase 0 incompletion
   - Reason: the roadmap says this was a Phase 0 task, but current Codex Brain artifacts do not define the channel.

6. Decide whether runtime reasoning-effort routing deserves a requirement.
   - Candidate target: no immediate change, or a runtime/capability requirement later
   - Reason: this matters for Codex Brain as a real companion, but can be resolved in Phase 5/6 rather than in Phase 1.

### P1-T3 Outcome

`P1-T3` is complete.

The first-pass conclusions held. The second pass sharpened the project by turning broad statements into phase-design obligations and by distinguishing approved direction from operational readiness.

Recommended next task: `P1-T4`, deciding whether the findings above require requirement wording changes, roadmap edits, or no changes yet.

## P1-T4 Requirement And Roadmap Tightening Decisions

Date: 2026-04-13

### Review Method

Reviewed the six candidate tightening areas from `P1-T3` against `REQUIREMENTS.md` and `ROADMAP.md`.

Decision rule:

- edit requirements only when the current requirement set is too weak or ambiguous to carry the intent
- edit roadmap only when downstream phase tasks would otherwise miss the sharpened obligation
- do not edit merely because a later phase has normal design work to perform

### Decisions Made

#### D1: Add explicit memory update invariant requirement

- Decision: requirement edit made
- New requirement: `R16`
- Reason: `R2` and `R13` establish Obsidian and useful knowledge, but neither explicitly requires safe update rules for long-lived memory.
- Roadmap edits:
  - Phase 2 now traces to `R16`
  - `P2-T5` now names provenance, recency, correction, conflict handling, and provenance loss explicitly

#### D2: Add explicit side-effectful capability readiness requirement

- Decision: requirement edit made
- New requirement: `R17`
- Reason: `R8`, `R10`, and `R11` imply governed autonomy, but the second pass showed a needed distinction between directionally approved categories and operationally ready actions.
- Roadmap edits:
  - Phase 6 now traces to `R17`
  - Phase 6 now requires capability-definition records with scope, trigger conditions, approval mode, evidence, failure behavior, and rollback expectations
  - Phase 6 tests now include blocking a directionally approved but undefined side-effectful action
  - Phase 7 now traces to `R17` and requires the pilot capability to have an operational record

#### D3: Add explicit one-companion role coherence requirement

- Decision: requirement edit made
- New requirement: `R18`
- Reason: `R6` requires truth-first interaction, but not enough to prevent role modes from drifting into separate companion identities, memory contexts, or permission systems.
- Roadmap edits:
  - Initial project truth now states that role modes are one-companion perspectives, not separate memory, persona, or permission systems
  - Phase 5 now traces to `R18`
  - Phase 5 now includes a companion behavior contract task

#### D4: Leave daily sync requirement broad; keep roadmap handling

- Decision: no requirement edit
- Reason: `R5` already names activities, schedules, priorities, and active context. Phase 4 already decomposes daily sync into daily notes, weekly review, priority surfaces, planning artifacts, and reminder boundaries.
- Roadmap edits:
  - none in `P1-T4`

#### D5: Treat primary communication channel as a runtime-roadmap issue

- Decision: roadmap edit made, no requirement edit
- Reason: the concept is already in the roadmap, but current artifacts do not define the actual first channel. It should be resolved when the runtime surface is defined rather than by inventing a premature channel now.
- Roadmap edits:
  - Phase 5 research now includes primary communication channel
  - `P5-T1` now outputs the runtime surface and primary communication-channel definition

#### D6: Add explicit runtime reasoning-effort routing requirement

- Decision: requirement edit made
- New requirement: `R19`
- Reason: Codex Brain's future runtime should not treat routine capture, ambiguous coaching, cofounder strategy, memory maintenance, and side-effectful capability execution as one reasoning class.
- Roadmap edits:
  - Phase 5 now traces to `R19`
  - Phase 5 now includes `P5-T7` for model and reasoning-effort routing
  - Phase 6 now traces to `R19` because capability class should influence routing for high-risk actions

### Files Updated

- `REQUIREMENTS.md`
- `ROADMAP.md`

### Requirement Changes

Added:

- `R16`: long-lived memory updates must follow explicit invariants for provenance, recency, merge behavior, correction, archival, and conflict handling
- `R17`: side-effectful capabilities must have operational capability records before execution, including scope, approval mode, evidence requirements, and failure or rollback behavior
- `R18`: role modes must preserve one companion identity, shared memory context, stable permission boundaries, and truth-first interaction unless a later explicit design decision changes that
- `R19`: runtime design should route model and reasoning effort by task risk, ambiguity, and downstream blast radius

### Roadmap Changes

- added the new requirements to the roadmap requirement set
- added role-mode and side-effectful-readiness statements to Initial Project Truth
- updated `P0-T3` so the primary communication channel can be explicitly carried forward to Phase 5 runtime design
- traced `R16` into Phase 2 and tightened `P2-T5`
- traced `R18` and `R19` into Phase 5
- added Phase 5 tasks for companion behavior contract and reasoning-effort routing
- expanded Phase 5 runtime research and tests around primary channel, role coherence, and reasoning routing
- traced `R17` and `R19` into Phase 6
- tightened Phase 6 capability definition and audit requirements
- traced `R17` into Phase 7 and required an operational capability record for the pilot capability

### P1-T4 Outcome

`P1-T4` is complete.

The requirement set and roadmap now reflect the corrected intent from the second-pass review. No change was made to the core product direction or phase sequence.

Recommended next task: `P1-T5`, deciding whether any unresolved cross-phase questions should become `threads/` or `backlog/` entries.

## P1-T5 Thread And Backlog Placement

Date: 2026-04-13

### Review Method

Reviewed the unresolved questions and deferred ideas remaining after `P1-T4`.

Placement rule:

- create a `threads/` entry only when a question spans multiple phases or needs evolving design notes across sessions
- create a `backlog/` entry only when an idea is real but intentionally deferred from the active roadmap slice
- do not create duplicate entries for questions already cleanly owned by a downstream phase task

### Threads Created

#### `threads/runtime-reasoning-and-capability-risk-routing.md`

- Linked requirements: `R17`, `R19`
- Related phases: Phase 5, Phase 6, Phase 7
- Reason: runtime reasoning routing and capability-risk governance need to be designed together, but their work is split across runtime design, capability records, and the integrated pilot.

#### `threads/personal-operating-value-pilot.md`

- Linked requirements: `R5`, `R12`, `R13`
- Related phases: Phase 4, Phase 7
- Reason: the project emphasis is personal companion first, so daily-sync design and pilot selection need a shared value question: whether Codex Brain reduces personal operating friction in practice.

### Backlog Entries Created

#### `backlog/later-ingestion-modalities.md`

- Linked requirements: `R1`, `R3`, `R4`, `R13`
- Reason: documents, images, screenshots, richer book extraction, and voice workflows beyond basic speech-to-text are real candidate source converters, but should wait until direct text, markdown, and URL-to-markdown ingestion are reliable.

#### `backlog/external-calendar-integration.md`

- Linked requirements: `R5`, `R9`, `R12`
- Reason: external calendar integration may become useful later, but v1 calendar support remains internal planning and artifact management.

### No Entry Created For These Items

- Memory update invariants: already owned by `R16` and Phase 2.
- One-companion behavior contract: already owned by `R18` and Phase 5.
- Primary communication channel: already assigned to Phase 5 runtime design.
- Capability records: already owned by `R17` and Phase 6.
- Daily sync boundaries: already owned by Phase 4; the cross-phase value question is covered by `threads/personal-operating-value-pilot.md`.

### P1-T5 Outcome

`P1-T5` is complete.

Open questions and deferred ideas that need durable homes now have them. No additional requirement or roadmap edits were needed.

Recommended next task: `P1-T6`, validating the handoff reading order.

## P1-T6 Handoff Reading Order Validation

Date: 2026-04-13

### Review Method

Read the active handoff, state, Phase 1 summary, Phase 1 plan, Phase 1 research, and Phase 2 roadmap section as if resuming from a fresh context.

Validated whether a future session can answer:

- what Phase 1 completed
- what changed in requirements and roadmap
- which threads and backlog entries were created
- what the next active phase and task are
- what files to read first for `P2-T1`

### Validated Reading Order For Fresh Phase 2 Resume

Use this order for the next fresh context:

1. `HANDOFF.md`
2. `STATE.md`
3. `ROADMAP.md`
4. `REQUIREMENTS.md`
5. `phases/phase-2-knowledge-model/CONTEXT.md`
6. `phases/phase-2-knowledge-model/PLAN.md`
7. `phases/phase-1-intent-revalidation/SUMMARY.md`
8. `threads/personal-operating-value-pilot.md` if personal operating value context is needed

Read `phases/phase-1-intent-revalidation/RESEARCH.md` only when detailed Phase 1 rationale is needed.

### Phase 2 Prep Completed

Created Phase 2 artifact stubs:

- `phases/phase-2-knowledge-model/CONTEXT.md`
- `phases/phase-2-knowledge-model/RESEARCH.md`
- `phases/phase-2-knowledge-model/PLAN.md`
- `phases/phase-2-knowledge-model/UPGRADES.md`
- `phases/phase-2-knowledge-model/VERIFICATION.md`
- `phases/phase-2-knowledge-model/SUMMARY.md`

### P1-T6 Outcome

`P1-T6` is complete.

Phase 1 can close. The next active phase is `Phase 2 - Requirements And Knowledge Model`, starting with `P2-T1 - Define canonical note types`.
