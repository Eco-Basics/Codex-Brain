# STATE.md

Status: ready-for-next-phase-definition
Last Updated: 2026-04-16
Project: Codex Brain

## Current Position

- Active Phase: `Phase 14 - External Capability Pilot And Deployment Hardening` completed
- Active Task: define or confirm the Phase 15 roadmap slice
- Current Objective: choose the next implementation phase now that the private runtime is deployed and verified
- Current Status: Phase 14 is complete; the private runtime is live on the VPS via SSH tunnel access, and `ROADMAP.md` still needs a Phase 15 section before state advances

## Snapshot

- What changed most recently:
  - Phase 14 deployment completed on 2026-04-16.
  - SSH authentication works using `~/.ssh/codex_brain_vps`.
  - The existing `/root/Codex-Brain` path was empty and `/root` is not service-user-readable, so the deployed app path is `/opt/codex-brain`.
  - The `codex` service user was created and owns `/opt/codex-brain`.
  - `codex-brain.service` was installed under systemd, enabled, started, and verified active.
  - The runtime binds to `127.0.0.1:8765` for SSH tunnel access only.
  - A production chat token was generated on the VPS and stored only in `/opt/codex-brain/deploy/codex-brain.env`.
  - Startup token leakage was fixed in `runtime/codex_brain_runtime/chat_server.py`; the production token was rotated after the fix.
  - Remote verification passed: 37 tests, deployment readiness `ready`, continuity check, health check, unauthorized 401, authenticated UI/API, Phase 14 API readiness, and log persistence.
  - `P14-T5` remains intentionally skipped because Mithun answered `Run draft PR publish pilot: no`.
  - On 2026-04-16, Mithun provided the Phase 14 deployment decisions: SSH tunnel mode, VPS `204.168.209.135`, SSH user `root`, port `22`, existing repo path `/root/Codex-Brain`, generated token handling, permission to manage the systemd service/service user/restart, persistent storage inside the project directory, and no draft PR publish pilot.
  - SSH transport to `204.168.209.135:22` was initially reachable but unauthenticated; the key-permission issue was resolved during the deployment session.
  - Local verification still passes: 37 tests passed and Phase 14 continuity passed.
  - Phase 14 local partial run completed on 2026-04-15 before the 2026-04-16 VPS deployment
  - deployment templates were created under `deploy/`
  - runtime CLI now supports `phase14 deployment-readiness`, `phase14 provider-refresh`, `phase14 github-triage`, and `phase14 github-draft`
  - chat API now includes token-gated `POST /api/phase14`
  - `P14-T1` is now completed; the earlier local readiness blocker was resolved by the VPS deployment
  - `P14-T2` provider registry refresh completed and updated `codex-brain-runtime.json`
  - `P14-T3` GitHub read/triage integration completed with local evidence under `05-system/github/`
  - `P14-T4` draft-only GitHub pilot completed as a local proposal under `05-system/proposals/`
  - `P14-T5` draft PR publish pilot remains intentionally skipped because Mithun answered `Run draft PR publish pilot: no`
  - verification passed for 37 tests and Phase 14 continuity
  - `HANDOFF.md` now records the completed VPS deployment and the need to define Phase 15 next
  - Phase 13 completed on 2026-04-15
  - `P13-T1` implemented direct text capture
  - `P13-T2` implemented markdown file ingestion
  - `P13-T3` implemented inbox review routing
  - `P13-T4` implemented supported URL source intake stub
  - `P13-T5` implemented post-ingestion normalization proposals
  - runtime CLI now supports `ingest text`, `ingest markdown-file`, `ingest url-source`, and `ingest normalize-proposal`
  - chat API now includes token-gated `POST /api/ingest`
  - verification passed for 32 tests, direct capture, unclassified inbox routing, markdown import, URL source stub, normalization proposal, and continuity check
  - Phase 14 artifact stubs were created under `phases/phase-14-external-capability-deployment/`
  - `PROJECT.md` now identifies Phase 14 as the next focus
  - Phase 12 completed on 2026-04-15
  - `P12-T1` implemented start-of-day sync
  - `P12-T2` implemented priority review
  - `P12-T3` implemented reminder review
  - `P12-T4` implemented task/plan update proposals
  - `P12-T5` implemented end-of-day review
  - runtime CLI now supports `operating start-day`, `operating priority-review`, `operating reminder-review`, `operating task-plan-proposal`, and `operating end-day`
  - chat API now includes token-gated `POST /api/operating`
  - local operating surfaces now exist at `04-operating/daily/2026-04-15.md`, `05-system/indexes/Active Priorities.md`, and `05-system/indexes/Schedule Outlook.md`
  - verification passed for 26 tests, start-of-day sync, priority proposal, reminder review, task/plan proposal, end-of-day proposal, and continuity check
  - Phase 13 artifact stubs were created under `phases/phase-13-ingestion-v0/`
  - `PROJECT.md` now identifies Phase 13 as the next focus
  - Phase 11 completed on 2026-04-15
  - `P11-T1` created standalone capability notes under `05-system/capabilities/`
  - `P11-T2` implemented action-audit entry generation
  - `P11-T3` implemented confirmation/proposal flow for governed local writes
  - `P11-T4` implemented rollback/correction baselines with pre-write snapshots in tests and proposal/no-op behavior for blocked writes
  - `P11-T5` implemented continuity checks for state, handoff, phase artifacts, and logs
  - runtime CLI now supports `capabilities`, `governed-write`, and `continuity-check`
  - chat API now includes token-gated `POST /api/writeback`
  - verification passed for 20 tests, capability discovery, governed dry-run, high-risk proposal, action audit, and continuity check
  - `PROJECT.md` now identifies Phase 12 as the next focus
  - Phase 10 completed on 2026-04-15
  - `P10-T1` scaffolded the browser chat UI under `runtime/codex_brain_runtime/static/`
  - `P10-T2` connected `/api/chat` to the Phase 9 response path
  - `P10-T3` added local chat session logging under `05-system/logs/`
  - `P10-T4` added VPS-ready chat config and environment overrides
  - `P10-T5` added token-gated private access for UI and API
  - runtime CLI now supports `serve`
  - verification passed for health, 14 tests with local socket permission, unauthorized 401, authorized UI HTML, authorized chat API response
  - local chat session evidence was written to `05-system/logs/2026-04-15 Chat Session Log.md`
  - `PROJECT.md` now identifies Phase 11 as the next focus
  - Phase 9 completed on 2026-04-15
  - `P9-T1` implemented deterministic request classification for capture, daily sync, priority review, task update, decision support, runtime/admin, and general conversation
  - `P9-T2` implemented bounded context packet assembly
  - `P9-T3` implemented abstract model-tier route selection from runtime config
  - `P9-T4` implemented optional local markdown routing logs
  - `P9-T5` implemented a local response shell with assumptions, artifact links, route evidence, and confirmation prompts
  - `codex-brain-runtime.json` now contains a provider/model registry shape using abstract tiers and placeholder non-invoked provider records
  - runtime CLI now supports `classify`, `packet`, `route`, and `respond`
  - verification passed for health, manifest, 11 unit tests, classification, packet, high-risk route escalation, logged route, and response shell
  - local routing evidence was written to `05-system/logs/2026-04-15 Routing Log.md`
  - `PROJECT.md` now identifies Phase 10 as the next focus
  - Phase 8 completed on 2026-04-15
  - `P8-T1` selected a dependency-light Python runtime package and CLI-first project layout
  - `P8-T2` scaffolded the runnable `codex_brain_runtime` package
  - `P8-T3` implemented path-safe markdown read/list/write helpers with frontmatter preservation
  - `P8-T4` implemented a bounded context manifest for configured root artifacts, active phase files, and runtime logs
  - `P8-T5` implemented dry-run writeback preview, local write result records, and append-correction previews
  - `P8-T6` added fixture-based unit tests and documented developer commands
  - the local workspace is now initialized as a git repo on `main` with `origin` set to `https://github.com/Eco-Basics/Codex-Brain.git`
  - verification passed for health, manifest, unit tests, dry-run writeback, and disabled external-side-effect reachability
  - `PROJECT.md` now identifies Phase 9 as the next focus
  - implementation roadmap added to `ROADMAP.md`
  - `/project-init` now explicitly transitions from design phases into build phases
  - implementation roadmap now requires every implementation phase to end with an intent-level summary in its `SUMMARY.md`
  - Phase 8 through Phase 14 now define the implementation path: runtime foundation, context/model routing, private chat, writeback/capabilities, operating workflows, ingestion, and external capability/deployment hardening
  - `PROJECT.md` now identifies Phase 8 as the next roadmap focus
  - `P7-T4` converted recurring pilot friction into candidate improvements
  - `phases/phase-7-pilot/IMPROVEMENTS-2026-04-14.md` now records six candidate improvements mapped to source friction
  - `backlog/pilot-friction-hardening.md` now captures deferred implementation hardening for standalone capability notes, rollback baselines, and external-capability follow-up pilots
  - `phases/phase-7-pilot/UPGRADES.md` now includes pilot/evidence templates, log ownership boundary, end-of-task consistency checklist, and standalone capability notes as upgrade candidates
  - `threads/runtime-reasoning-and-capability-risk-routing.md` now includes Phase 7 pilot learning about standalone capability notes and continuity checks
  - Phase 7 plan, research, verification, and summary now mark all Phase 7 tasks complete
  - `P7-T3` documented pilot friction and rescue points explicitly
  - `phases/phase-7-pilot/FRICTION-LOG-2026-04-14.md` now records eight friction items, severity, observed artifacts, rescue behavior, residual risk, and P7-T4 candidacy
  - `05-system/logs/2026-04-14 Runtime Session - phase-7-pilot.md` now includes P7-T3 trace and action-audit entries
  - Phase 7 research, plan, verification, and summary now mark `P7-T3` complete and `P7-T4` active
  - `P7-T2` packaged the P7-T1 pilot evidence so the run can be audited from project artifacts alone
  - `phases/phase-7-pilot/EVIDENCE-PACKAGE-2026-04-14.md` now maps the audit path, evidence inventory, artifact ownership, resulting knowledge changes, plan changes, and evidence gaps
  - `05-system/logs/2026-04-14 Runtime Session - phase-7-pilot.md` now includes P7-T2 trace and action-audit entries
  - Phase 7 research, plan, verification, and summary now mark `P7-T2` complete and `P7-T3` active
  - `P7-T1` ran one real workflow end to end using the active handoff/model-routing/writeback session as the pilot
  - the pilot used the approved internal action-audit/log mutation path from `API-W4` and produced only local markdown writes
  - `phases/phase-7-pilot/PILOT-RUN-2026-04-14.md` now records the pilot workflow, success criteria, run evidence, model route, capability boundary, durable outputs, friction, and rescue points
  - `05-system/logs/2026-04-14 Runtime Session - phase-7-pilot.md` now records runtime traces and an action-audit entry for the local writeback
  - Phase 7 context, research, plan, verification, and summary now mark `P7-T1` complete and `P7-T2` active
  - `P6-T6` defined logs and evidence for side-effectful actions
  - action-audit owners, entry template, stable IDs, preflight evidence, approval evidence, execution evidence, post-state verification, rollback/correction evidence, failure evidence, blocked-action evidence, dry-run evidence, privacy/redaction rules, optional action audit index, and walkthrough checks are now defined
  - workflow-family evidence rules now cover GitHub, automation/webhooks, API mutation, capability changes, and agent interactions
  - Phase 6 exit gate passed for design purposes: the autonomy model is operational enough for a real pilot
  - Phase 6 plan, summary, and verification now mark all Phase 6 work complete
  - Phase 7 artifact stubs were created in `phases/phase-7-pilot/`
  - active work advanced to `P7-T1 - Run one real workflow end to end`
  - `P6-T5` defined initial rules for interacting with other agents
  - agent interaction classes now cover internal helpers, internal reviewers, user-mediated external input, prompt drafting, external communication, external delegation, and autonomous agent loops
  - approved v1 agent workflows now cover internal helper analysis/drafting, internal second-pass review, user-mediated external agent output intake, draft external-agent prompts without sending, and agent result normalization
  - external agent communication, delegation, monitoring, autonomous loops, direct context sharing, external-agent tool use, and external-agent memory mutation remain blocked without P6-T4 capability records
  - agent output trust, context sharing, logging, role-mode, and P6-T4 relationship rules are now defined
  - active work advanced to `P6-T6 - Define logs and evidence for side-effectful actions`
  - `P6-T4` defined the structure for approving a new capability
  - reusable capability approval structure now covers canonical capability note ownership, lifecycle states, required record template, required fields, approval modes, execution gate, scope rules, trigger rules, evidence/logging rules, failure/rollback rules, review/pause/revocation rules, and capability-change rules
  - new side-effectful actions now require an explicit durable capability record before execution
  - tools, tokens, installed connectors, automation events, role modes, and model confidence do not grant permission by themselves
  - active work advanced to `P6-T5 - Define initial rules for interacting with other agents`
  - `P6-T3` defined the first explicitly-defined mutating API workflows
  - first API mutation capability classes now cover internal runtime state, internal config, local log state, GitHub mutation, external service mutation, and admin/security mutation
  - approved v1 API mutation records now cover internal review queue mutation, internal webhook source registry mutation, internal provider registry metadata mutation, internal action-audit/log mutation, and the P6-T1 GitHub API mutation bridge
  - API mutation evidence requirements now cover workflow ID, capability class, target system/object, mutation type, trigger, approval basis, pre-state, requested change, guard checks, API result, post-state, idempotency key, side effect, owner links, rollback/correction, and failure state
  - non-GitHub external API mutations remain blocked, including notifications, calendar, outgoing webhooks, deployment/infrastructure, provider-account/security, payment, automatic replies, autonomous research, and destructive external operations
  - active work advanced to `P6-T4 - Define the structure for approving a new capability`
  - `P6-T2` defined the first automation and webhook workflows
  - first automation capability classes now cover local scheduled preparation, primary-channel surfacing, inbound webhook capture, inbound webhook signals, local automation writes, outbound notifications, external mutations, and autonomous research
  - approved v1 automation workflows now cover runtime readiness checks, daily/weekly local preparation, primary-channel review packet surfacing, inbound webhook capture to review queue, inbound GitHub event signals, and local/manual webhook tests
  - automation evidence requirements now cover automation ID, capability class, trigger, trigger source, approval basis, payload/artifacts read, verification, dedupe key, local writes, external side effect, prepared outputs, suppressed outputs, failure state, retry policy, and next review surface
  - outbound notifications, outgoing webhooks, external workflow dispatch, calendar mutation, autonomous research, deployment/release automation, and automatic replies remain blocked in P6-T2
  - active work advanced to `P6-T3 - Define the first explicitly-defined mutating API workflows`
  - `P6-T1` defined the first GitHub workflows
  - first GitHub capability classes now include `github-read`, `github-draft`, `github-workspace-change`, `github-publish`, `github-comment`, `github-status-action`, and `github-admin`
  - approved v1 GitHub workflows now cover read/triage, drafting without posting, local PR/CI feedback handling, explicit branch/draft-PR publishing, and approved comments/reviews
  - GitHub workflow evidence requirements now cover target identity, approval basis, artifacts read, local changes, verification, external result, and rollback/correction path
  - high-risk GitHub actions remain blocked in P6-T1, including merge, repo administration, settings/secrets/webhooks, releases/deployments/packages, CI dispatch/rerun/cancel, and autonomous monitoring
  - active work advanced to `P6-T2 - Define the first automation and webhook workflows`
  - `P5-T7` defined model and reasoning-effort routing
  - routing now uses abstract model tiers: `local-rules`, `economy`, `standard`, `strong`, `frontier`, and `second-pass`
  - reasoning effort levels now cover `minimal`, `low`, `medium`, `high`, and `extra-high`
  - routing is based on task risk, ambiguity, role mode, capability class, memory mutation, data sensitivity, reversibility, downstream blast radius, verification availability, user request, and cost/latency tradeoff
  - routine low-risk work may use local rules or low-cost/free models only when verification gates pass
  - ambiguous, sensitive, multi-artifact, durable-truth-changing, project-shaping, profile-shaping, runtime-shaping, or capability-adjacent work escalates to stronger reasoning, second-pass review, proposal flow, or Mithun confirmation
  - exact provider and model names are runtime configuration, not durable policy; provider registry entries should include tier mapping, context limits, structured-output reliability, privacy notes, cost/latency class, availability, fallback behavior, and last verified date
  - model choice does not change memory ownership, truth-first behavior, role-mode unity, writeback rules, confirmation requirements, or capability governance
  - routing decisions should be logged when they materially affect behavior
  - Phase 5 is complete
  - Phase 6 artifact stubs were created in `phases/phase-6-capabilities/`
  - after Phase 5, active work advanced to `P6-T1 - Define the first GitHub workflows`
  - `P5-T6` defined logs, traces, and inspectability artifacts
  - operational evidence is owned by canonical `log` notes under `05-system/logs/`
  - traces are structured entries inside log notes, not a new durable note type
  - optional runtime audit dashboards are `index` notes that own visibility only
  - session logs, background run logs, runtime failure logs, stable trace IDs, context packet evidence, writeback evidence, proposal/confirmation evidence, reminder surfacing/suppression evidence, failure recovery notes, and restart recovery rules are now defined
  - logs explain what the runtime did, why it thought the action was allowed, what context it loaded, what artifacts it read, what it wrote or proposed, what it suppressed, and what still needs review
  - logs do not replace canonical owners for tasks, plans, projects, decisions, profile facts, research, captures, sources, capabilities, or durable knowledge
  - chat transcript history remains operational evidence, not durable memory truth by default
  - `P5-T6` reserved model-routing evidence fields without choosing model or reasoning policy
  - `P5-T5` defined recurring background jobs as bounded local maintenance and candidate-generation loops
  - jobs may read markdown artifacts, prepare review candidates, initialize low-risk operating artifacts from templates, refresh visibility indexes when owners are clear, create proposals or review signals, and prepare prompts for the next primary-channel interaction
  - jobs may not send external notifications, contact people or agents, execute side-effectful tools, resolve ambiguity, or change consequential durable truth
  - v1 jobs now include runtime startup check, daily anchor preparation, reminder candidate scan, schedule visibility refresh, active-priorities staleness check, review-after scan, inbox triage scan, weekly review preparation, orphaned proposal scan, and runtime contract drift check
  - recurring jobs inherit P5-T4 writeback rules
  - direct job writes are limited to low-risk blank daily/weekly templates, safe visibility refreshes, obvious review reasons, and daily review signals
  - reminder jobs prepare candidates; they do not nag, send out-of-channel notifications, or update `Last surfaced` until shown
  - `P5-T4` defined runtime output persistence through three paths: ephemeral response, proposal pending confirmation, or durable writeback
  - chat responses are not durable truth by themselves
  - durable truth exists only after the runtime creates or updates the correct markdown owner with evidence links, metadata updates, and required confirmation
  - direct writeback is allowed only when Mithun requested it or it is a low-risk consequence of the workflow, ownership is clear, required context was loaded, evidence is clear, the edit is additive/routine, and no consequential truth change is hidden
  - proposals are required for unapproved recommendations, consequential changes, unclear owners, incomplete/conflicting/stale evidence, self-evolution recommendations, recurring behavior, or external side-effect implications
  - confirmation is required for stable profile truth, project direction, roadmap/requirements/runtime/capability changes, consequential state transitions, ambiguous merges/corrections/archives, and durable deletion
  - writeback owner rules now cover captures, daily notes, tasks, plans, projects, decisions, profile, research, knowledge notes, indexes, capabilities, and logs
  - `P5-T3` defined active-context loading as bounded context packets rooted in runtime contracts, session anchors, explicit request context, active operating artifacts, owning notes, and evidence links
  - context loading starts from compact runtime contracts, today's daily note, Active Priorities, current weekly review, Schedule Outlook when relevant, and runtime logs as defined by `P5-T6`
  - loading follows ownership and current relevance rather than broad semantic similarity alone
  - request classes now define minimum context for general conversation, capture, start-of-day sync, end-of-day review, priority review, reminder review, task update, plan update, project or roadmap decision, profile/preference question, research/synthesis, and runtime/admin questions
  - indexes provide visibility, while tasks, plans, projects, decisions, profile notes, research, sources, and captures own truth
  - chat transcript history can support local session coherence but is not durable memory
  - context budget rules now prioritize current request, runtime contract, explicit artifacts, owning notes, active priorities/today's daily note, necessary evidence, recent session turns, and background summaries in that order
  - `P5-T2` defined cofounder, coach, assistant, and friend as task lenses inside one companion
  - role modes change functional emphasis, not companion identity, memory context, truth standards, permission boundaries, or durable artifact ownership
  - every role mode uses the same Obsidian-compatible markdown memory system, active-priorities model, truth-first standard, provenance expectations, confirmation rules, primary channel, and later model-routing policy
  - cofounder mode handles project and strategy tradeoffs but cannot rewrite roadmap, requirement, project, model-routing, or capability truth without the same approval rules
  - coach mode handles accountability and repeated friction but cannot turn one signal into stable profile truth
  - assistant mode handles execution and organization but cannot silently perform side-effectful actions
  - friend mode handles personal continuity but remains direct and truth-first rather than becoming agreement mode
  - preference learning remains `observed signal -> inferred preference candidate -> repeated evidence or explicit confirmation -> stable profile update`
  - `P5-T1` defined the first interaction surface as a private VPS-hosted browser chat
  - primary operating path is `Mithun -> private VPS chat surface -> Codex Brain runtime -> markdown artifacts -> response in the same chat surface`
  - browser chat is the v1 primary communication channel for captures, daily syncs, priority reviews, reminder reviews, task/plan updates, decision support, general conversation, and runtime/admin questions
  - the channel owns interaction, not durable truth
  - durable state remains in Obsidian-compatible markdown artifacts
  - reminder prompts now surface through the private VPS browser chat during explicit requests or natural review moments, without adding external notifications
  - Obsidian, local CLI, Codex chat thread, email, SMS, chat bots, external calendar, OS notifications, and voice are not the v1 primary channel
  - `P5-T1` leaves context loading, persistence, background jobs, logs/traces, and model routing to later Phase 5 tasks
  - `P4-T6` defined reminder and follow-up behavior as governed primary-channel prompts over markdown artifacts
  - reminders now have source rules, task reminder fields, reminder types, primary-channel behavior, noise controls, snooze/dismiss/escalate rules, follow-up rules, update cadence, confirmation rules, and preference-learning boundaries
  - reminder behavior does not introduce notification services, push/SMS/email/chat alerts, external calendar reminders, background polling, OS alarms, autonomous outreach, a `reminder` note type, or a reminder folder
  - Phase 4 plan, summary, and verification now mark all Phase 4 work complete
  - Phase 4 exit gate passed
  - Phase 5 artifact stubs were created
- What is currently true:
  - the core intent survived second-pass review
  - requirements and roadmap now include `R16`, `R17`, `R18`, and `R19`
  - every core knowledge artifact now has a canonical note type
  - every canonical note type now has an active folder home
  - promoted durable notes now have a consistent metadata contract
  - planning and knowledge artifacts can coexist through body links without schema collisions
  - long-lived memory updates now have explicit invariants for provenance, recency, safe edits, merges, correction, conflict handling, normalization, and archival
  - phase-boundary handoffs should now prepare for clearing active chat context before the next phase starts
  - direct text-to-note ingestion is defined
  - markdown-file ingestion is defined
  - supported web URL ingestion is defined
  - YouTube and X link ingestion is defined
  - naming and source-link conventions are defined
  - post-ingestion normalization is defined
  - Phase 4 defined day-to-day operating artifacts while preserving the Phase 2 and Phase 3 contracts
  - Phase 4 daily notes should be able to capture project feedback, friction signals, preference candidates, and self-improvement inputs without silently mutating durable truth
  - `P4-T1` defined daily notes as a day-level operating surface in `04-operating/daily/YYYY-MM-DD.md`
  - daily notes now have a frontmatter template, body template, start/during/end-of-day sync cadence, promotion rules, carry-forward rules, and anti-patterns
  - daily notes may surface feedback, friction, profile candidates, `/intent`-style ideas, and evaluator inputs, but those remain review signals until normalized into owned artifacts
  - `P4-T2` defined weekly reviews as `plan` notes in `04-operating/plans/YYYY-Www Weekly Review.md`
  - weekly reviews now have a frontmatter template, body template, review cadence, normalization queue, promotion rules, carry-forward rules, and anti-patterns
  - weekly reviews summarize daily-note signals and normalize outputs into owned artifacts without creating a new `weekly` note type
  - `P4-T3` defined the active priorities surface as an `index` note in `05-system/indexes/Active Priorities.md`
  - active priorities now have a frontmatter template, body template, update cadence, selection rules, priority change rules, and anti-patterns
  - active priorities keep current attention visible while linking to task, plan, project, daily, weekly review, decision, and profile notes that own truth
  - `P4-T4` defined task and plan transition rules without adding new frontmatter lifecycle statuses
  - task and plan execution states now live in note bodies under `## State`
  - create, promote, wait, block, defer, carry-forward, split, merge, complete, cancel, supersede, and reopen transitions now have rules
  - daily notes, weekly reviews, and active priorities can trigger transitions, but owning task and plan notes record actual state changes
  - `P4-T5` defined internal schedule awareness as linked markdown planning, not a calendar subsystem
  - schedule awareness now uses daily notes, plans, tasks, projects, indexes, and decisions without adding a calendar note type
  - optional Schedule Outlook now uses `type: index` at `05-system/indexes/Schedule Outlook.md`
  - `P4-T6` defined reminder and follow-up behavior as governed primary-channel prompts over markdown artifacts
  - reminder behavior now has source rules, task reminder fields, reminder types, primary-channel behavior, noise controls, snooze/dismiss/escalate rules, follow-up rules, update cadence, confirmation rules, and preference-learning boundaries
  - Phase 4 exit gate passed
  - Phase 5 artifact stubs were created
  - `P5-T1` selected the private VPS-hosted browser chat as the first interaction surface and primary communication channel
  - the browser chat owns interaction and session flow, while durable truth remains in markdown artifacts
  - `P5-T2` defined the companion behavior contract: role modes are task lenses, not separate bots, memories, personas, or permission models
  - permissions remain capability-based rather than role-based
  - truth-first behavior applies in every role mode
  - `P5-T3` defined active-context loading through bounded context packets and request-class-specific loading rules
  - durable recovery across sessions comes from markdown artifacts, not chat transcript history
  - `P5-T4` defined output persistence and writeback rules so runtime outputs become durable only through canonical markdown owners
  - runtime outputs may remain ephemeral or become proposals when durable mutation is not safe
  - `P5-T5` defined recurring background jobs and trigger conditions without approving external notifications or side effects
  - background jobs prepare local context, candidates, proposals, and safe visibility updates
  - `P5-T6` defined the operational evidence model for sessions, traces, jobs, reminders, writebacks, proposals, failures, and restart recovery
  - logs are canonical operational evidence, while runtime audit indexes are visibility only
  - `P5-T7` defined model and reasoning-effort routing by consequence, verification, sensitivity, and blast radius
  - exact provider/model choices remain runtime configuration that should be refreshed at implementation time
  - Phase 5 exit gate passed for design purposes
  - Phase 6 artifact stubs now exist
  - `P6-T1` defines bounded GitHub workflows for read/triage, drafting, local PR/CI feedback handling, explicit draft-PR publishing, and approved comments/reviews
  - GitHub side effects require target identity, approval basis, linked evidence, verification status, external result, and rollback/correction path
  - GitHub merge, admin, secrets, webhooks, releases, deployments, CI mutation, and autonomous monitoring remain blocked until later capability records exist
  - `P6-T2` defines automation as governed preparation plus bounded intake
  - approved v1 automation may run local readiness checks, prepare daily and weekly context, surface review packets in the primary channel, receive pre-registered inbound webhooks as evidence, turn GitHub webhook deliveries into local review signals, and run manual/local webhook tests
  - outbound notifications, outgoing webhooks, external workflow dispatch, external service mutation, calendar mutation, autonomous research, deployment/release automation, and automatic replies remain blocked until later capability records exist
  - `P6-T3` defines narrow API mutation records for internal review queue state, internal webhook source registry records, internal provider registry metadata, internal action-audit/log entries, and P6-T1-governed GitHub mutation
  - API tokens, SDKs, connectors, webhook handlers, and endpoints do not create permission without a capability record
  - non-GitHub external API mutations remain blocked until later records exist
  - `P6-T4` defines the reusable capability approval template and execution gate for future side-effectful actions
  - capability records own operational permission boundaries; logs own execution evidence; decisions own approval rationale when needed
  - widening capability scope, targets, triggers, approval mode, autonomy, data intake, routing weakness, or external side effects requires confirmation
  - `P6-T5` defines internal helper/reviewer usage, user-mediated external agent output intake, draft external-agent prompts, and agent result normalization
  - external agent communication, delegation, monitoring, autonomous loops, credentials, external mutation, and direct memory mutation remain blocked without P6-T4 capability records
  - agent output is evidence or proposal material, not truth by itself
  - `P6-T6` defines action-audit and rollback-evidence rules for side-effectful actions
  - allowed side-effectful actions must be inspectable from request/trigger through capability record, approval, execution, verification, durable writeback, and rollback/correction path
  - Phase 6 is complete; Phase 7 has now run one real workflow using an approved internal log/writeback capability and should package the pilot evidence
  - self-improvement research runs remain deferred until governed source scopes and capability records exist
- Why this matters now:
  - the project now has memory, runtime, planning, capability governance, and one completed pilot run; the next step is making the pilot evidence package auditable after the fact

## Blockers

- none

## Open Decisions

- `/intent`-style idea capture inside Codex Brain
- self-evolution evaluator workflow
- scoped self-improvement research capability

## Recent Completions

- `P1-T1 - Rerun the intent interview from the top`
- `P1-T2 - Identify assumptions, gaps, and ambiguous phrases`
- `P1-T3 - Compare first-pass and second-pass conclusions`
- `P1-T4 - Tighten the requirement set and roadmap implications`
- `P1-T5 - Move unresolved cross-phase questions into threads or backlog`
- `P1-T6 - Validate the handoff reading order`
- `P2-T1 - Define canonical note types`
- `P2-T2 - Define folder or namespace conventions`
- `P2-T3 - Define metadata conventions`
- `P2-T4 - Define task, plan, daily-note, and research-note relationships`
- `P2-T5 - Define update invariants for long-lived memory`
- `P3-T1 - Define direct text-to-note ingestion`
- `P3-T2 - Define markdown-file ingestion`
- `P3-T3 - Define URL-to-markdown ingestion for supported web URLs`
- `P3-T4 - Define URL-to-markdown ingestion for YouTube and X links`
- `P3-T5 - Define naming and source-link conventions`
- `P3-T6 - Define post-ingestion normalization`
- `P4-T1 - Define the daily-note structure`
- `P4-T2 - Define the weekly review or synthesis artifact`
- `P4-T3 - Define the active priorities surface`
- `P4-T4 - Define task and plan state transitions`
- `P4-T5 - Define internal calendar-like planning artifacts`
- `P4-T6 - Define reminder and follow-up behavior in the primary channel`
- `P5-T1 - Define the first interaction surface`
- `P5-T2 - Define the companion behavior contract`
- `P5-T3 - Define how the runtime loads active context`
- `P5-T4 - Define how outputs are written back into the knowledge system`
- `P5-T5 - Define recurring background jobs`
- `P5-T6 - Define logs, traces, and inspectability artifacts`
- `P5-T7 - Define model and reasoning-effort routing`
- `P6-T1 - Define the first GitHub workflows`
- `P6-T2 - Define the first automation and webhook workflows`
- `P6-T3 - Define the first explicitly-defined mutating API workflows`
- `P6-T4 - Define the structure for approving a new capability`
- `P6-T5 - Define initial rules for interacting with other agents`
- `P6-T6 - Define logs and evidence for side-effectful actions`
- `P7-T1 - Run one real workflow end to end`
- `P7-T2 - Capture notes, plans, logs, and resulting knowledge changes`
- `P7-T3 - Document friction and rescue points`
- `P7-T4 - Convert recurring friction into candidate improvements`
- `P8-T1 - Choose the implementation stack and repo/app layout`
- `P8-T2 - Scaffold the runtime app`
- `P8-T3 - Implement the markdown vault adapter`
- `P8-T4 - Implement basic artifact discovery`
- `P8-T5 - Implement local writeback safety primitives`
- `P8-T6 - Add baseline tests and developer commands`
- `P9-T1 - Implement request classification`
- `P9-T2 - Implement context packet assembly`
- `P9-T3 - Implement model-tier routing configuration`
- `P9-T4 - Implement routing logs`
- `P9-T5 - Implement response shell`
- `P10-T1 - Scaffold the private chat UI`
- `P10-T2 - Connect chat to the runtime request loop`
- `P10-T3 - Add session logging`
- `P10-T4 - Add VPS-ready configuration`
- `P10-T5 - Add authentication or private-access guard`
- `P11-T1 - Create standalone capability notes for approved v1 workflows`
- `P11-T2 - Implement action-audit entry generation`
- `P11-T3 - Implement confirmation/proposal flow`
- `P11-T4 - Implement rollback/correction baselines`
- `P11-T5 - Implement end-of-task continuity checks`

## Next Actions

1. read `HANDOFF.md`
2. read `STATE.md`
3. read `ROADMAP.md`
4. read `phases/phase-11-writeback-capabilities/SUMMARY.md`
5. create Phase 12 artifact stubs under `phases/phase-12-operating-workflow/`
6. start `P12-T1 - Implement start-of-day sync`

## Read First

1. [HANDOFF.md](HANDOFF.md)
2. [ROADMAP.md](ROADMAP.md)
3. [REQUIREMENTS.md](REQUIREMENTS.md)
4. [phases/phase-11-writeback-capabilities/SUMMARY.md](phases/phase-11-writeback-capabilities/SUMMARY.md)
5. [phases/phase-11-writeback-capabilities/VERIFICATION.md](phases/phase-11-writeback-capabilities/VERIFICATION.md)
6. [runtime/README.md](runtime/README.md)
7. [phases/phase-6-capabilities/SUMMARY.md](phases/phase-6-capabilities/SUMMARY.md)
8. [phases/phase-5-runtime/SUMMARY.md](phases/phase-5-runtime/SUMMARY.md)
9. [threads/runtime-reasoning-and-capability-risk-routing.md](threads/runtime-reasoning-and-capability-risk-routing.md)

## Artifact Focus

- Last completed phase plan: `phases/phase-11-writeback-capabilities/PLAN.md`
- Last completed phase summary: `phases/phase-11-writeback-capabilities/SUMMARY.md`
- Next implementation phase: `Phase 12 - Operating Workflow V0`
- Runtime code home: `runtime/codex_brain_runtime/`
- Runtime config: `codex-brain-runtime.json`
- Active pilot run: `phases/phase-7-pilot/PILOT-RUN-2026-04-14.md`
- Active evidence package: `phases/phase-7-pilot/EVIDENCE-PACKAGE-2026-04-14.md`
- Active friction log: `phases/phase-7-pilot/FRICTION-LOG-2026-04-14.md`
- Active improvement package: `phases/phase-7-pilot/IMPROVEMENTS-2026-04-14.md`
- Active pilot runtime log: `05-system/logs/2026-04-14 Runtime Session - phase-7-pilot.md`
- Related threads: `threads/pre-phase-4-alignment.md`, `threads/self-evolution-and-feedback-loop.md`, `threads/runtime-reasoning-and-capability-risk-routing.md`, `threads/personal-operating-value-pilot.md`
- Related backlog items: `backlog/pilot-friction-hardening.md`, `backlog/later-ingestion-modalities.md`, `backlog/external-calendar-integration.md`, `backlog/scoped-self-improvement-research-runs.md`
- Framework reference: `docs/foundation/framework-reference.md`

## Notes

- this state file is intended to be updated at the end of every substantive session
- every implementation phase must end with an intent-level summary in its `SUMMARY.md`
