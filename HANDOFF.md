# HANDOFF.md

Status: ready-for-next-phase-definition
Last Updated: 2026-04-16
Project: Codex Brain

## Resume Summary

- Current Project Status: Phase 14 completed; private VPS deployment is live and verified
- Active Phase: `Phase 14 - External Capability Pilot And Deployment Hardening` completed
- Active Task: define or confirm the Phase 15 roadmap slice before advancing `STATE.md` to Phase 15
- Resume Confidence: high

## Baseline Save Point

This handoff represents the Phase 14 completion baseline. The project is intentionally paused before Phase 15 so multiple future directions can branch from a known-good state.

Expected Git intent:

- commit this full project state to `main`;
- push `main` to `origin`;
- preserve this point as the branch base for Phase 15 experiments or alternate product directions;
- do not advance `STATE.md` into Phase 15 until the next direction is explicitly chosen.

## Phase 14 Deployment Decisions Captured 2026-04-16

Do not re-ask for these fields unless they stop matching the server state:

- Access mode: `SSH tunnel`
- VPS host/IP: `204.168.209.135`
- SSH username: `root`
- SSH port: `22`
- Token handling: generate a private production token during deployment; do not commit it to the repo
- Repo already exists: yes
- Existing path: `/root/Codex-Brain`
- Service user: use/create `codex` if the final app path permits an unprivileged service; otherwise document any deviation before starting the service
- App path: prefer a service-safe project path such as `/opt/codex-brain` if `/root/Codex-Brain` cannot be read by an unprivileged service
- Persistent storage: store within the deployed project directory, with `05-system/logs/` remaining durable and writable
- Permission granted: SSH into the VPS
- Permission granted: install/update the systemd service
- Permission granted: create/use the service user
- Permission granted: start/restart the Codex Brain service
- Draft PR publish pilot: no; keep `P14-T5` intentionally skipped

## Deployment Result

- SSH authentication works from this workspace using `~/.ssh/codex_brain_vps`.
- The deployable runtime lives at `/opt/codex-brain`.
- The service user is `codex`.
- The systemd unit is `/etc/systemd/system/codex-brain.service`.
- The service is enabled and active as `codex-brain`.
- The runtime binds only to `127.0.0.1:8765` for SSH tunnel access.
- The production token was generated on the VPS and stored only in `/opt/codex-brain/deploy/codex-brain.env`.
- The startup log was fixed so it no longer prints the token, then the token was rotated and the service restarted.
- `05-system/logs/` is writable by `codex` and persisted under the deployed project directory.

## Access Notes

Use an SSH tunnel from a trusted local terminal:

```bash
ssh -i ~/.ssh/codex_brain_vps -o IdentitiesOnly=yes -L 8765:127.0.0.1:8765 -p 22 root@204.168.209.135
```

In another local browser, open `http://127.0.0.1:8765/` and provide the token from the VPS env file. Do not commit or paste the token into project artifacts.

## Next Session Procedure

1. Read `STATE.md`, this handoff, and `phases/phase-14-external-capability-deployment/SUMMARY.md`.
2. Define or confirm the Phase 15 roadmap slice; `ROADMAP.md` currently has no Phase 15 section.
3. Only after Phase 15 is defined, update `STATE.md` to Phase 15 and create its phase artifacts.
4. Keep `P14-T5` skipped unless Mithun later explicitly approves draft PR publication with branch, scope, verification, and rollback details.

## Read First

1. `STATE.md`
2. `phases/phase-14-external-capability-deployment/SUMMARY.md`
3. `phases/phase-14-external-capability-deployment/VERIFICATION.md`
4. `ROADMAP.md`
5. `REQUIREMENTS.md`
6. `runtime/README.md`
7. `threads/runtime-reasoning-and-capability-risk-routing.md`
8. `docs/foundation/intent.md` if deeper intent context is needed

## What Changed Last Session

- Phase 14 deployment completed on 2026-04-16.
- SSH authentication was fixed by copying the Windows-mounted VPS key into Linux `~/.ssh/codex_brain_vps` with safe permissions.
- `/root/Codex-Brain` existed but was empty; `/root` was not service-user-readable.
- the deployed app path is `/opt/codex-brain`, owned by `codex`.
- `codex-brain.service` is installed, enabled, active, and bound to `127.0.0.1:8765`.
- the production token was generated on the VPS, stored in `/opt/codex-brain/deploy/codex-brain.env`, and not committed.
- startup token leakage was fixed in `runtime/codex_brain_runtime/chat_server.py`; the token was rotated after the fix.
- remote verification passed: 37 tests, deployment readiness `ready`, continuity check, health, unauthorized 401, authenticated UI/API, Phase 14 API readiness, and log persistence.
- `P14-T5` remains intentionally skipped because Mithun answered `Run draft PR publish pilot: no`.
- Phase 14 local partial run completed on 2026-04-15 before the 2026-04-16 VPS deployment
- deployment templates were created under `deploy/`
- runtime CLI now supports `phase14 deployment-readiness`, `phase14 provider-refresh`, `phase14 github-triage`, and `phase14 github-draft`
- chat API now includes token-gated `POST /api/phase14`
- `P14-T1` is now completed; the earlier local readiness blocker was resolved by the VPS deployment
- `P14-T2` provider registry refresh completed and updated `codex-brain-runtime.json`
- `P14-T3` GitHub read/triage integration completed with local evidence under `05-system/github/`
- `P14-T4` draft-only GitHub pilot completed as a local proposal under `05-system/proposals/`
- `P14-T5` draft PR publish pilot remains intentionally skipped because Mithun answered `Run draft PR publish pilot: no`
- verification passed: 37 tests, health, Phase 14 continuity, and no local chat server left running
- no GitHub mutation, provider API call, DNS/firewall mutation, public exposure, push, or draft PR publish occurred
- Phase 13 completed on 2026-04-15
- `P13-T1` implemented direct text capture
- `P13-T2` implemented markdown file ingestion
- `P13-T3` implemented inbox review routing
- `P13-T4` implemented supported URL source intake stub
- `P13-T5` implemented post-ingestion normalization proposals
- runtime CLI now supports `ingest text`, `ingest markdown-file`, `ingest url-source`, and `ingest normalize-proposal`
- chat API now includes token-gated `POST /api/ingest`
- verification passed: 32 tests, direct capture, unclassified inbox routing, markdown import, URL source stub, normalization proposal, and continuity check
- no network fetch, external notifications, calendar mutation, GitHub mutation, deployment, or push occurred
- Phase 14 artifact stubs were created under `phases/phase-14-external-capability-deployment/`
- `PROJECT.md`, `STATE.md`, `SESSION-LOG.md`, and `HANDOFF.md` now point to Phase 14 as the next focus
- Phase 12 completed on 2026-04-15
- `P12-T1` implemented start-of-day sync
- `P12-T2` implemented priority review
- `P12-T3` implemented reminder review
- `P12-T4` implemented task/plan update proposals
- `P12-T5` implemented end-of-day review
- runtime CLI now supports `operating start-day`, `operating priority-review`, `operating reminder-review`, `operating task-plan-proposal`, and `operating end-day`
- chat API now includes token-gated `POST /api/operating`
- local operating surfaces now exist at `04-operating/daily/2026-04-15.md`, `05-system/indexes/Active Priorities.md`, and `05-system/indexes/Schedule Outlook.md`
- verification passed: 26 tests, start-of-day sync, priority proposal, reminder review, task/plan proposal, end-of-day proposal, and continuity check
- no external notifications, calendar mutation, GitHub mutation, or deployment side effects occurred
- Phase 13 artifact stubs were created under `phases/phase-13-ingestion-v0/`
- `PROJECT.md`, `STATE.md`, `SESSION-LOG.md`, and `HANDOFF.md` now point to Phase 13 as the next focus
- Phase 11 completed on 2026-04-15
- `P11-T1` created standalone capability notes under `05-system/capabilities/`
- `P11-T2` implemented action-audit entry generation
- `P11-T3` implemented confirmation/proposal flow for governed local writes
- `P11-T4` implemented rollback/correction baselines with pre-write snapshots in tests and proposal/no-op behavior for blocked writes
- `P11-T5` implemented continuity checks for state, handoff, phase artifacts, and logs
- runtime CLI now supports `capabilities`, `governed-write`, and `continuity-check`
- chat API now includes token-gated `POST /api/writeback`
- verification passed: 20 tests, capability discovery, governed dry-run, high-risk proposal, action audit, and continuity check
- `PROJECT.md`, `STATE.md`, `SESSION-LOG.md`, and `HANDOFF.md` now point to Phase 12 as the next focus
- Phase 10 completed on 2026-04-15
- `P10-T1` scaffolded the browser chat UI under `runtime/codex_brain_runtime/static/`
- `P10-T2` connected `/api/chat` to the Phase 9 response path
- `P10-T3` added local chat session logging under `05-system/logs/`
- `P10-T4` added VPS-ready chat config and environment overrides
- `P10-T5` added token-gated private access for UI and API
- runtime CLI now supports `serve`
- verification passed: health, 14 tests with local socket permission, unauthorized 401, authorized UI HTML, authorized chat API response
- the local server is available at `http://127.0.0.1:8765/?token=local-dev-token` when `serve` is running
- `PROJECT.md`, `STATE.md`, `SESSION-LOG.md`, and `HANDOFF.md` now point to Phase 11 as the next focus
- Phase 9 completed on 2026-04-15
- `P9-T1` implemented deterministic request classification for capture, daily sync, priority review, task update, decision support, runtime/admin, and general conversation
- `P9-T2` implemented bounded context packet assembly
- `P9-T3` implemented abstract model-tier route selection from `codex-brain-runtime.json`
- `P9-T4` implemented optional local markdown routing logs
- `P9-T5` implemented the local response shell
- runtime CLI now supports `classify`, `packet`, `route`, and `respond`
- verification passed: health, manifest, 11 unit tests, classification, packet, high-risk route escalation, logged route, and response shell
- `PROJECT.md`, `STATE.md`, `SESSION-LOG.md`, and `HANDOFF.md` now point to Phase 10 as the next focus
- Phase 8 completed on 2026-04-15
- `P8-T1` selected a dependency-light Python runtime package and CLI-first layout
- `P8-T2` scaffolded the runnable `codex_brain_runtime` app
- `P8-T3` implemented a path-safe markdown adapter with frontmatter preservation
- `P8-T4` implemented a bounded context manifest for root artifacts, active phase artifacts, and runtime logs
- `P8-T5` implemented dry-run writeback preview, local write result records, and append-only correction previews
- `P8-T6` added fixture-based unit tests and developer commands
- `codex-brain-runtime.json`, `pyproject.toml`, `runtime/`, and `tests/` now define the Phase 8 code foundation
- this workspace is now a local git repository on `main` with `origin` set to `https://github.com/Eco-Basics/Codex-Brain.git`
- verification passed: health command, manifest command, unit tests, dry-run writeback, and external-side-effect disabled check
- `PROJECT.md`, `STATE.md`, `SESSION-LOG.md`, and `HANDOFF.md` now point to Phase 9 as the next focus
- implementation roadmap was added to `ROADMAP.md`
- `/project-init` now explicitly transitions from design phases into implementation phases
- implementation roadmap now requires every implementation phase to end with an intent-level summary in its `SUMMARY.md`
- Phase 8 through Phase 14 now define the build path: V0 runtime foundation, context/model routing, private chat, writeback/capabilities, operating workflows, ingestion, and external capability/deployment hardening
- `PROJECT.md` now identifies Phase 8 as the next focus
- `STATE.md` advanced to `P8-T1 - Choose the implementation stack and repo/app layout`
- `P7-T4` converted recurring pilot friction into candidate improvements
- `phases/phase-7-pilot/IMPROVEMENTS-2026-04-14.md` now records six candidate improvements mapped to source friction
- `backlog/pilot-friction-hardening.md` now captures deferred implementation hardening for standalone capability notes, rollback baselines, and later external-capability pilots
- `phases/phase-7-pilot/UPGRADES.md` now includes pilot/evidence templates, log ownership boundary, end-of-task consistency checklist, and standalone capability notes as upgrade candidates
- `threads/runtime-reasoning-and-capability-risk-routing.md` now includes Phase 7 pilot learning about standalone capability notes and continuity checks
- `05-system/logs/2026-04-14 Runtime Session - phase-7-pilot.md` now includes P7-T4 trace and action-audit entries
- Phase 7 plan, research, verification, and summary now mark all Phase 7 tasks complete
- `P7-T3` documented pilot friction and rescue points explicitly
- `phases/phase-7-pilot/FRICTION-LOG-2026-04-14.md` now records eight friction items, severity, observed artifacts, why each issue matters, rescue behavior, residual risk, and P7-T4 candidacy
- `05-system/logs/2026-04-14 Runtime Session - phase-7-pilot.md` now includes P7-T3 trace and action-audit entries
- Phase 7 research, plan, verification, and summary now mark `P7-T3` complete and `P7-T4` active
- `STATE.md` advanced to `P7-T4 - Convert recurring friction into candidate improvements`
- `P7-T2` packaged the P7-T1 pilot evidence so the run can be audited from project artifacts alone
- `phases/phase-7-pilot/EVIDENCE-PACKAGE-2026-04-14.md` now maps the audit path, evidence inventory, artifact ownership, resulting knowledge changes, resulting plan changes, and evidence gaps
- `05-system/logs/2026-04-14 Runtime Session - phase-7-pilot.md` now includes P7-T2 trace and action-audit entries
- Phase 7 research, plan, verification, and summary now mark `P7-T2` complete and `P7-T3` active
- `STATE.md` advanced to `P7-T3 - Document friction and rescue points`
- `P7-T1` ran one real workflow end to end using the active handoff/model-routing/writeback session as the pilot
- the pilot recommended `gpt-5.4` with `high` reasoning for Phase 7 and reserved `extra-high` for policy-changing retrospectives
- `phases/phase-7-pilot/PILOT-RUN-2026-04-14.md` now records the pilot workflow, success criteria, run evidence, model route, capability boundary, durable outputs, friction, and rescue points
- `05-system/logs/2026-04-14 Runtime Session - phase-7-pilot.md` now records runtime traces and an action-audit entry for the local writeback
- the pilot used `API-W4 - Internal Action Audit And Log Mutation` style evidence and produced only local markdown writes
- no external notifications, calendar mutation, deployment automation, autonomous research, external agent communication, GitHub publish/comment action, or non-GitHub external API mutation occurred
- Phase 7 context, research, plan, verification, and summary now mark `P7-T1` complete and `P7-T2` active
- `STATE.md` advanced to `P7-T2 - Capture notes, plans, logs, and resulting knowledge changes`
- `P6-T6` defined logs and evidence for side-effectful actions in `phases/phase-6-capabilities/RESEARCH.md`
- action-audit owners, entry template, stable IDs, preflight evidence, approval evidence, execution evidence, post-state verification, rollback/correction evidence, failure evidence, blocked-action evidence, dry-run evidence, privacy/redaction rules, optional action audit index, and walkthrough checks are now defined
- workflow-family evidence rules now cover GitHub, automation/webhooks, API mutation, capability changes, and agent interactions
- Phase 6 exit gate passed for design purposes: the autonomy model is operational enough for a real pilot
- Phase 6 plan, summary, and verification now mark all Phase 6 work complete
- Phase 7 artifact stubs were created in `phases/phase-7-pilot/`
- `STATE.md` advanced to `P7-T1 - Run one real workflow end to end`
- `P6-T5` defined initial rules for interacting with other agents in `phases/phase-6-capabilities/RESEARCH.md`
- agent interaction classes now cover internal helpers, internal reviewers, user-mediated external input, prompt drafting, external communication, external delegation, and autonomous agent loops
- approved v1 agent workflows now cover internal helper analysis/drafting, internal second-pass review, user-mediated external agent output intake, draft external-agent prompts without sending, and agent result normalization
- external agent communication, delegation, monitoring, autonomous loops, direct context sharing, external-agent tool use, and external-agent memory mutation remain blocked without P6-T4 capability records
- agent output trust, context sharing, logging, role-mode, and P6-T4 relationship rules are now defined
- Phase 6 plan, summary, and verification now mark `P6-T5` complete
- `STATE.md` advanced to `P6-T6 - Define logs and evidence for side-effectful actions`
- `P6-T4` defined the structure for approving a new capability in `phases/phase-6-capabilities/RESEARCH.md`
- reusable capability approval structure now covers canonical capability note ownership, lifecycle states, required record template, required fields, approval modes, execution gate, scope rules, trigger rules, evidence/logging rules, failure/rollback rules, review/pause/revocation rules, and capability-change rules
- new side-effectful actions now require an explicit durable capability record before execution
- tools, tokens, installed connectors, automation events, role modes, and model confidence do not grant permission by themselves
- Phase 6 plan, summary, and verification now mark `P6-T4` complete
- `STATE.md` advanced to `P6-T5 - Define initial rules for interacting with other agents`
- `P6-T3` defined the first explicitly-defined mutating API workflows in `phases/phase-6-capabilities/RESEARCH.md`
- first API mutation capability classes now cover internal runtime state, internal config, local log state, GitHub mutation, external service mutation, and admin/security mutation
- approved v1 API mutation records now cover internal review queue mutation, internal webhook source registry mutation, internal provider registry metadata mutation, internal action-audit/log mutation, and the P6-T1 GitHub API mutation bridge
- API mutation evidence requirements now cover workflow ID, capability class, target system/object, mutation type, trigger, approval basis, pre-state, requested change, guard checks, API result, post-state, idempotency key, side effect, owner links, rollback/correction, and failure state
- non-GitHub external API mutations remain blocked, including notifications, calendar, outgoing webhooks, deployment/infrastructure, provider-account/security, payment, automatic replies, autonomous research, and destructive external operations
- Phase 6 plan, summary, and verification now mark `P6-T3` complete
- `STATE.md` advanced to `P6-T4 - Define the structure for approving a new capability`
- `P6-T2` defined the first automation and webhook workflows in `phases/phase-6-capabilities/RESEARCH.md`
- first automation capability classes now cover local scheduled preparation, primary-channel surfacing, inbound webhook capture, inbound webhook signals, local automation writes, outbound notifications, external mutations, and autonomous research
- approved v1 automation workflows now cover runtime readiness checks, daily/weekly local preparation, primary-channel review packet surfacing, inbound webhook capture to review queue, inbound GitHub event signals, and local/manual webhook tests
- automation evidence requirements now cover automation ID, capability class, trigger, trigger source, approval basis, payload/artifacts read, verification, dedupe key, local writes, external side effect, prepared outputs, suppressed outputs, failure state, retry policy, and next review surface
- outbound notifications, outgoing webhooks, external workflow dispatch, calendar mutation, autonomous research, deployment/release automation, and automatic replies remain blocked in P6-T2
- Phase 6 plan, summary, and verification now mark `P6-T2` complete
- `STATE.md` advanced to `P6-T3 - Define the first explicitly-defined mutating API workflows`
- `P6-T1` defined the first GitHub workflows in `phases/phase-6-capabilities/RESEARCH.md`
- first GitHub capability classes now include `github-read`, `github-draft`, `github-workspace-change`, `github-publish`, `github-comment`, `github-status-action`, and `github-admin`
- approved v1 GitHub workflows now cover read/triage, drafting without posting, local PR/CI feedback handling, explicit branch/draft-PR publishing, and approved comments/reviews
- GitHub workflow evidence requirements now cover target identity, approval basis, artifacts read, local changes, verification, external result, and rollback/correction path
- high-risk GitHub actions remain blocked in P6-T1, including merge, repository administration, settings/secrets/webhooks, releases/deployments/packages, CI dispatch/rerun/cancel, and autonomous monitoring
- Phase 6 plan, summary, and verification now mark `P6-T1` complete
- `STATE.md` advanced to `P6-T2 - Define the first automation and webhook workflows`
- `P5-T7` defined model and reasoning-effort routing in `phases/phase-5-runtime/RESEARCH.md`
- routing now uses abstract model tiers: `local-rules`, `economy`, `standard`, `strong`, `frontier`, and `second-pass`
- reasoning effort levels now cover `minimal`, `low`, `medium`, `high`, and `extra-high`
- routing dimensions include task risk, ambiguity, role mode, capability class, memory mutation, data sensitivity, reversibility, downstream blast radius, verification availability, user request, and cost/latency tradeoff
- routine low-risk work may use local rules or low-cost/free models only when verification gates pass
- ambiguous, sensitive, multi-artifact, durable-truth-changing, project-shaping, profile-shaping, runtime-shaping, or capability-adjacent work escalates to stronger reasoning, second-pass review, proposal flow, or Mithun confirmation
- exact provider and model names are runtime configuration, not durable policy; provider registries should be refreshed at implementation time
- model choice does not change memory ownership, truth-first behavior, role-mode unity, writeback rules, confirmation requirements, or capability governance
- routing decisions should be logged when they materially affect durable behavior, sensitive context, escalation, failure, or capability boundaries
- Phase 5 plan, summary, and verification now mark `P5-T7` complete and Phase 5 complete
- Phase 6 artifact stubs were created under `phases/phase-6-capabilities/`
- after Phase 5, `STATE.md` advanced to `P6-T1 - Define the first GitHub workflows`
- `P5-T6` defined logs, traces, and inspectability artifacts in `phases/phase-5-runtime/RESEARCH.md`
- operational evidence is owned by canonical `log` notes under `05-system/logs/`
- traces are structured entries inside log notes, not a new durable note type
- optional runtime audit dashboards are `index` notes that own visibility only
- session logs, background run logs, runtime failure logs, stable trace IDs, context packet evidence, writeback evidence, proposal/confirmation evidence, reminder surfacing/suppression evidence, failure recovery notes, and restart recovery rules are now defined
- logs explain what the runtime did, why it thought the action was allowed, what context it loaded, what artifacts it read, what it wrote or proposed, what it suppressed, and what still needs review
- logs do not replace canonical owners for tasks, plans, projects, decisions, profile facts, research, captures, sources, capabilities, or durable knowledge
- chat transcript history remains operational evidence, not durable memory truth by default
- `P5-T6` reserved routing-evidence fields without choosing model or reasoning policy
- Phase 5 plan, summary, and verification now mark `P5-T6` complete
- `STATE.md` advanced to `P5-T7 - Define model and reasoning-effort routing`
- `P5-T5` defined recurring background jobs in `phases/phase-5-runtime/RESEARCH.md`
- recurring jobs are bounded local maintenance and candidate-generation loops
- jobs may read markdown artifacts, prepare review candidates, initialize low-risk operating artifacts from templates, refresh visibility indexes when owners are clear, create proposals or review signals, and prepare prompts for the next primary-channel interaction
- jobs may not send external notifications, contact people or agents, execute side-effectful tools, resolve ambiguity, or change consequential durable truth
- v1 jobs now include runtime startup check, daily anchor preparation, reminder candidate scan, schedule visibility refresh, active-priorities staleness check, review-after scan, inbox triage scan, weekly review preparation, orphaned proposal scan, and runtime contract drift check
- recurring jobs inherit P5-T4 writeback rules
- direct job writes are limited to low-risk blank daily/weekly templates, safe visibility refreshes, obvious review reasons, and daily review signals
- reminder jobs prepare candidates; they do not nag, send out-of-channel notifications, or update `Last surfaced` until shown
- Phase 5 plan, summary, and verification now mark `P5-T5` complete
- after `P5-T5`, `STATE.md` advanced to `P5-T6 - Define logs, traces, and inspectability artifacts`
- `P5-T4` defined output persistence and writeback rules in `phases/phase-5-runtime/RESEARCH.md`
- every runtime output now routes to one of three paths: ephemeral response, proposal pending confirmation, or durable writeback
- chat responses are not durable truth by themselves
- durable truth exists only after the runtime creates or updates the correct markdown owner with evidence links, metadata updates, and required confirmation
- direct writeback is allowed only when Mithun requested it or it is a low-risk consequence of the workflow, ownership is clear, required context was loaded, evidence is clear, the edit is additive/routine, and no consequential truth change is hidden
- proposals are required for unapproved recommendations, consequential changes, unclear owners, incomplete/conflicting/stale evidence, self-evolution recommendations, recurring behavior, or external side-effect implications
- confirmation is required for stable profile truth, project direction, roadmap/requirements/runtime/capability changes, consequential state transitions, ambiguous merges/corrections/archives, and durable deletion
- writeback owner rules now cover captures, daily notes, tasks, plans, projects, decisions, profile, research, knowledge notes, indexes, capabilities, and logs
- origin note `## Outputs` links are added only after downstream notes actually exist
- indexes and dashboards receive visibility updates only; they do not own truth
- capability writeback can record proposals or records, but Phase 5 does not approve side-effectful execution
- Phase 5 plan, summary, and verification now mark `P5-T4` complete
- after `P5-T4`, `STATE.md` advanced to `P5-T5 - Define recurring background jobs`
- `P5-T3` defined active-context loading in `phases/phase-5-runtime/RESEARCH.md`
- active context loading now assembles bounded context packets from runtime contracts, session anchors, explicit request context, active operating artifacts, owning notes, and evidence links
- the context packet fields are request, session, runtime contract, operating context, owners, evidence, and omissions
- session anchors include current date/timezone, today's daily note, Active Priorities, current weekly review, Schedule Outlook when present, and runtime/session logs as defined by `P5-T6`
- context loading follows ownership and current relevance, not broad semantic similarity alone
- request classes define minimum context for general conversation, capture, start-of-day sync, end-of-day review, priority review, reminder review, task update, plan update, project or roadmap decision, profile/preference question, research/synthesis, and runtime/admin questions
- Active Priorities and Schedule Outlook provide visibility, while tasks, plans, projects, decisions, profile notes, research, sources, and captures own truth
- chat transcript history can support local session coherence but is not durable memory
- missing or conflicting context should be surfaced when it affects confidence or durable mutation
- Phase 5 plan, summary, and verification now mark `P5-T3` complete
- after `P5-T3`, `STATE.md` advanced to `P5-T4 - Define how outputs are written back into the knowledge system`
- `P5-T2` defined the companion behavior contract in `phases/phase-5-runtime/RESEARCH.md`
- cofounder, coach, assistant, and friend are task lenses inside one companion, not separate bots, memories, personas, or permission models
- role mode changes functional emphasis, not companion identity, memory context, truth standards, permission boundaries, or durable artifact ownership
- every role mode uses the same Obsidian-compatible markdown memory system, active-priorities model, truth-first standard, provenance expectations, confirmation rules, primary channel, and later model-routing policy
- cofounder mode handles strategy and project tradeoffs but cannot rewrite durable project truth without decision discipline
- coach mode handles accountability and repeated friction but cannot infer stable profile truth from one signal
- assistant mode handles execution and organization but cannot silently perform side-effectful actions
- friend mode handles personal continuity but remains direct and truth-first rather than becoming agreement mode
- preference learning remains `observed signal -> inferred preference candidate -> repeated evidence or explicit confirmation -> stable profile update`
- Phase 5 plan, summary, and verification now mark `P5-T2` complete
- after `P5-T2`, `STATE.md` advanced to `P5-T3 - Define how the runtime loads active context`
- `P5-T1` defined the first interaction surface in `phases/phase-5-runtime/RESEARCH.md`
- the first interaction surface is a private VPS-hosted browser chat
- the v1 primary operating path is `Mithun -> private VPS chat surface -> Codex Brain runtime -> markdown artifacts -> response in the same chat surface`
- the browser chat is the primary communication channel for general conversation, captures, start-of-day sync, end-of-day review, priority review, reminder review, task/plan updates, decision support, and runtime/admin questions
- browser chat owns interaction, responses, short-lived conversational state, surfaced reminder prompts, and artifact links
- browser chat does not own durable memory truth, task state, project truth, profile facts, decisions, schedule truth, reminder records, capability approvals, or model routing policy
- Obsidian remains the source of truth for long-lived memory
- chat transcripts are operational evidence, not durable memory truth by default
- reminder prompts now have a concrete primary channel: the private VPS browser chat
- external channels such as email, SMS, chat bots, external calendar, OS notifications, and voice are not v1 primary surfaces
- `P5-T1` leaves exact context loading, writeback, background jobs, logs/traces, and model routing to later Phase 5 tasks
- Phase 5 plan, summary, and verification now mark `P5-T1` complete
- after `P5-T1`, `STATE.md` advanced to `P5-T2 - Define the companion behavior contract`
- pre-Phase-4 alignment captured Mithun's additions before starting `P4-T1`
- `threads/pre-phase-4-alignment.md` now records the alignment checkpoint
- `threads/self-evolution-and-feedback-loop.md` now records project feedback and evaluator/self-improvement workflow boundaries
- `threads/runtime-reasoning-and-capability-risk-routing.md` now includes model-agnostic runtime principles, free-model default direction, explicit frontier escalation, and routing-log questions
- `threads/personal-operating-value-pilot.md` now includes preference-learning guardrails
- `backlog/scoped-self-improvement-research-runs.md` now captures qualified-source self-improvement research runs for later
- Phase 4 context now tells `P4-T1` to leave room for project feedback, friction signals, profile candidates, `/intent`-style ideas, and evaluator inputs
- `P4-T1` defined the daily-note structure in `phases/phase-4-daily-sync/RESEARCH.md`
- daily notes now use `04-operating/daily/YYYY-MM-DD.md`
- daily notes now have a flat frontmatter template using existing Phase 2 fields and statuses
- daily notes now have body sections for day context, top priorities, schedule notes, active work, open loops, captures/sources, review signals, proposed durable changes, work log, and end-of-day review
- daily sync cadence now covers start-of-day setup, during-day updates, and end-of-day review
- daily note promotion, normalization, carry-forward, and anti-pattern rules are now recorded
- Phase 4 plan now marks `P4-T1` complete and `STATE.md` advances to `P4-T2`
- `P4-T2` defined the weekly review structure in `phases/phase-4-daily-sync/RESEARCH.md`
- weekly reviews use the existing `plan` note type, not a new `weekly` type
- weekly reviews now use `04-operating/plans/YYYY-Www Weekly Review.md`
- weekly reviews now have a flat frontmatter template using existing Phase 2 fields and statuses
- weekly reviews now have body sections for review window, week snapshot, priority review, daily-note signals, normalization queue, decisions needed, knowledge/research outputs, next-week setup, and outputs
- weekly review cadence now covers gathering inputs, reviewing work, reviewing signals, normalizing outputs, and setting next week
- weekly review promotion, normalization, carry-forward, and anti-pattern rules are now recorded
- Phase 4 plan now marks `P4-T2` complete and `STATE.md` advances to `P4-T3`
- `P4-T3` defined the active priorities surface in `phases/phase-4-daily-sync/RESEARCH.md`
- active priorities uses the existing `index` note type, not a new `priority` type
- active priorities uses `05-system/indexes/Active Priorities.md`
- active priorities now have a flat frontmatter template using existing Phase 2 fields and statuses
- active priorities now have body sections for last reviewed context, now, next, this week, waiting/blocked, watchlist, proposed priority changes, and review links
- active priorities update cadence now covers start-of-day sync, during-day changes, end-of-day review, and weekly review
- active priorities selection, priority change, relationship, and anti-pattern rules are now recorded
- Phase 4 plan now marks `P4-T3` complete and `STATE.md` advances to `P4-T4`
- `P4-T4` defined task and plan state transitions in `phases/phase-4-daily-sync/RESEARCH.md`
- task and plan execution states now live in body sections under `## State`, not as new frontmatter statuses
- task execution states now include `proposed`, `active`, `waiting`, `blocked`, `deferred`, `done`, `cancelled`, and `superseded`
- plan execution states now include `proposed`, `active`, `paused`, `blocked`, `deferred`, `completed`, `cancelled`, and `superseded`
- transition events now cover create, promote, pause, wait, block, defer, carry-forward, split, merge, complete, cancel, supersede, and reopen
- create/promote/defer/block/wait/carry-forward/close/reopen rules and confirmation rules are now recorded
- Phase 4 plan now marks `P4-T4` complete and `STATE.md` advances to `P4-T5`
- `P4-T5` defined internal calendar-like planning artifacts in `phases/phase-4-daily-sync/RESEARCH.md`
- internal schedule awareness now uses linked markdown planning, not a calendar subsystem
- schedule awareness uses existing `daily`, `plan`, `task`, `project`, `index`, and `decision` note types only
- optional Schedule Outlook uses `type: index` at `05-system/indexes/Schedule Outlook.md`
- daily notes own today-level manual schedule context
- plans own week and project schedule structure
- tasks own date-bound action details
- projects own durable schedule truth
- Schedule Outlook owns visibility only and links outward to owning notes
- P4-T5 explicitly does not add external calendar read/write, event import, invite creation, attendee management, event reminders, calendar note type, calendar folder, or hidden scheduling automation
- `P4-T6` defined reminder and follow-up behavior in `phases/phase-4-daily-sync/RESEARCH.md`
- reminders are governed primary-channel prompts over markdown artifacts, not external notification side effects
- reminder behavior now has source rules, body-level task reminder fields, reminder types, primary-channel behavior, noise controls, snooze/dismiss/escalate behavior, confirmation rules, and preference-learning boundaries
- P4-T6 explicitly does not add notification services, push messages, SMS, email, chat app alerts, external calendar reminders, background polling, OS alarms, autonomous outreach, a `reminder` note type, or a reminder folder
- Phase 4 plan, summary, and verification now mark all Phase 4 work complete
- Phase 4 exit gate passed: the planning layer is useful enough to support a real pilot
- Phase 5 artifact stubs were created in `phases/phase-5-runtime/`
- `STATE.md` advanced to `P5-T1 - Define the first interaction surface`

## Current Truths That Matter

- Phase 1 intent revalidation is complete
- canonical note types now cover capture, source, entity, concept, synthesis, research, project, plan, task, daily, profile, decision, capability, log, and index notes
- canonical note types now map to a shallow vault layout: `00-inbox/`, `01-captures/`, `02-sources/`, `03-knowledge/`, `04-operating/`, `05-system/`, and `99-archive/`
- if note classification is ambiguous or in conflict, Codex Brain should ask Mithun to categorize the note or confirm the proposed classification before promotion
- promoted durable notes use flat YAML frontmatter for type, status, source/provenance, recency, priority, and confidence filtering
- relationship rules use ordinary Obsidian body links; daily notes surface the day, plans organize execution, tasks own actions, research notes own investigations, and durable knowledge notes own reusable understanding
- update invariants protect provenance, recency, safe edits, merges, correction, conflict handling, normalization, and archival
- raw evidence should be preserved; synthesis should not replace captures or sources
- direct text ingestion preserves raw input as a `capture` first
- direct text with cleanup, splitting, deduplication, transcription, or provenance issues goes to inbox review
- direct text with consequential canonical-type ambiguity goes to unclassified inbox until Mithun confirms placement
- initial direct text ingestion does not silently promote text into tasks, profile facts, decisions, concepts, or synthesis
- markdown files are already inside the durable markdown/text boundary, but their upstream schema is not automatically trusted
- markdown-file ingestion classifies imports as `capture` or `source` before durable placement
- markdown-file ingestion uses `source_kind: imported-markdown` and preserves the original file reference in `source_ref`
- imported upstream frontmatter should be preserved, not silently discarded or blindly trusted
- supported web URL ingestion uses Obsidian Web Clipper as the default converter
- supported web URL ingestion creates `source` notes in `02-sources/`
- supported web URL ingestion preserves original URL provenance through `source_ref`
- questionable clips go to inbox review; failed or unsupported URLs preserve failure context without becoming durable source notes
- YouTube and X links use source-specific ingestion rules, not the generic web URL path
- YouTube and X links still create `source` notes rather than media-specific durable note types
- Obsidian Web Clipper can expose YouTube transcripts in Reader and save/copy markdown when transcripts are available
- YouTube transcript status, X captured scope, quote/thread context, and media limitations must be explicit
- ingested note names should be readable Obsidian link targets, not metadata containers
- direct text captures use `01-captures/YYYY-MM-DD short-capture-title.md`
- external source notes generally use readable source titles in `02-sources/`
- YouTube notes may use video title or `Channel - Video Title` when disambiguation is needed
- X notes use `X Post - handle - YYYY-MM-DD.md` or `X Thread - handle - YYYY-MM-DD.md` because titles are absent or unstable
- `source_ref` is the canonical provenance pointer for imported files and external URLs
- downstream knowledge, task, decision, research, and synthesis notes should link back to preserved capture/source notes as evidence
- filename collisions must not overwrite existing notes; check `source_ref`, disambiguate minimally, or route to review
- post-ingestion normalization is a second step after ingestion, not part of raw capture
- normalization uses existing Phase 2 statuses; do not introduce a new `normalized` status
- normalization may create or update tasks, decisions, profile facts, concepts, entities, synthesis, research, projects, plans, daily notes, capabilities, logs, and indexes only when ownership is clear
- origin notes should preserve raw evidence and add `## Outputs` only after downstream outputs exist
- Phase 3 is complete and Phase 4 is complete
- Phase 4 must preserve `R9`: v1 calendar support is internal planning and artifact management, not external calendar integration
- Phase 4 should keep daily notes as day-level context, not the permanent home for durable facts
- daily notes are day-level operating surfaces, not permanent homes for durable facts
- daily notes start as `status: active`, may become `status: stable` after daily close review, and stay `recency: time-bound`
- same-day open loops can live in daily notes, but cross-day actions, reminders, commitments, and follow-ups become `task` notes
- durable project truth, stable profile facts, decisions, research conclusions, and synthesis must move to their canonical owners
- feedback, friction, preference candidates, `/intent`-style ideas, and evaluator inputs are captured as review signals first and normalized later
- weekly reviews are `plan` notes in `04-operating/plans/YYYY-Www Weekly Review.md`
- weekly reviews summarize daily-note signals but do not replace daily notes or become a second project database
- weekly reviews normalize repeated signals into owned artifacts such as tasks, decisions, profile candidates, project updates, research notes, synthesis updates, backlog items, or upgrades
- weekly reviews may list candidate next-week priorities, but the active-priorities surface remains `P4-T3`
- active priorities is an `index` note in `05-system/indexes/Active Priorities.md`
- active priorities owns visibility and attention order only
- active priorities should keep one to three items in `Now` by default
- active priorities links to the task, plan, project, daily, weekly review, decision, and profile notes that own truth
- priority changes that imply task state, plan sequence, project truth, durable decisions, inferred preference, reminder behavior, or consequential deferral/cancellation require owning-note updates or Mithun confirmation
- task and plan execution state lives in note bodies, not frontmatter
- existing Phase 2 statuses remain the only frontmatter lifecycle statuses
- daily notes, weekly reviews, and active priorities can trigger transitions, but owning task and plan notes record actual state changes
- completed, cancelled, and superseded work is preserved through `archived`, `stable`, or `superseded`, not deleted
- consequential cancellation, indefinite deferral, project-direction change, inferred-preference transition, or capability/runtime/self-evolution transition requires Mithun confirmation
- internal schedule awareness is local, manual, and artifact-based
- no `calendar` note type or calendar-specific folder exists in v1
- Schedule Outlook is an index for visibility, not the source of truth for commitments, deadlines, milestones, or follow-ups
- reminder behavior uses existing markdown artifacts only
- reminder candidates come from tasks, schedule fields, review dates, daily notes, weekly reviews, active priorities, Schedule Outlook, project constraints, and explicit Mithun requests
- reminder outcomes update owning notes such as tasks, plans, projects, decisions, profile candidates, daily notes, weekly reviews, or dashboards
- runtime delivery of reminders belongs to Phase 5
- side-effectful reminder capabilities belong to Phase 6 and require capability records
- `/intent` inside Codex Brain should be a workflow, not a new durable note type
- project feedback should flow through capture, evaluation, proposal, decision/backlog/upgrade/task, and approved artifact changes
- self-evolution must be visible and proposal-driven; hidden self-modification is not allowed
- self-improvement research runs should use scoped qualified sources such as selected GitHub or X sources, not general web scraping by default
- preference learning should distinguish observed signals, inferred preference candidates, and confirmed preferences
- multiple-model use is acceptable only if durable behavior is governed by contracts, schemas, evidence links, verification checks, and decisions
- free OpenRouter-or-similar models may be the low-risk default later, but actual model choice belongs to Phase 5 runtime design and should be checked when implemented
- frontier model use should be explicit or justified by task risk, ambiguity, memory mutation, or downstream blast radius
- consequential ambiguous classification, merge, correction, archive, or deletion choices should be confirmed with Mithun
- v1 explicitly avoids role-specific, media-specific, and calendar-specific durable note types
- session continuity is explicit through `STATE.md`, `SESSION-LOG.md`, and `HANDOFF.md`
- `/intent` and `/project-init` framework evaluation belongs in `C:\Codex Documentation Home`
- Codex Brain should reference that framework rather than copying it
- phase-boundary context clearing is now part of the `/project-init` framework: complete durable handoff artifacts first, then clear active chat context before the next phase begins
- the second-pass review confirmed the core intent and added sharper requirements
- `R16`, `R17`, `R18`, and `R19` are now part of the requirement set
- Phase 2 defined the knowledge model before ingestion expands
- Codex Brain runtime-design ambiguity should be handled in later product phases, not in the framework docs
- `P1-T4` already made the justified requirement and roadmap edits
- cross-phase threads now exist for runtime reasoning/capability-risk routing and personal operating value
- backlog entries now exist for later ingestion modalities and external calendar integration
- Phase 4 is complete; the planning layer now includes daily notes, weekly reviews, active priorities, task and plan transitions, internal schedule awareness, and reminder/follow-up behavior
- Phase 5 is complete; the runtime and persistence design now includes primary surface, one-companion behavior, context loading, writeback, recurring jobs, inspectability, and routing
- `P5-T1` selected private VPS-hosted browser chat as the v1 first interaction surface
- primary operating path is `Mithun -> private VPS chat surface -> Codex Brain runtime -> markdown artifacts -> response in the same chat surface`
- the browser chat owns interaction and session flow, not durable truth
- Obsidian and markdown artifacts remain the source of truth for long-lived memory
- chat transcripts are operational evidence only unless normalized into canonical artifacts
- reminders now surface through the private VPS browser chat during explicit requests or natural review moments
- external notification channels remain deferred to Phase 6 capability records
- `P5-T2` defined the companion behavior contract
- role modes are task lenses inside one companion, not separate durable systems
- truth-first behavior applies across cofounder, coach, assistant, and friend modes
- permissions are capability-based rather than role-based
- profile and preference updates still require repeated evidence or explicit confirmation when they become stable truth
- `P5-T3` defined active-context loading
- context loading uses bounded context packets rather than whole-vault dumps
- session continuity is recovered through markdown artifacts, not unbounded chat transcript memory
- current operating context loads from today's daily note, Active Priorities, current weekly review, Schedule Outlook when relevant, linked owners, and evidence links
- `P5-T4` defined output persistence and writeback
- runtime outputs may stay ephemeral, become proposals, or write to canonical markdown owners
- direct writeback is bounded by explicit request, clear ownership, loaded context, evidence, low-risk/additive edit, and no hidden consequential truth change
- consequential changes require confirmation or proposal
- writeback must preserve provenance and update origin `## Outputs` only after downstream notes exist
- `P5-T5` defined recurring background jobs and trigger conditions
- jobs are local preparation, not hidden autonomy
- recurring jobs may prepare candidates, proposals, review signals, and safe visibility updates
- recurring jobs may not notify externally, execute side effects, resolve ambiguity, or mutate consequential truth
- `P5-T6` defined logs, traces, and inspectability artifacts
- logs are canonical operational evidence under `05-system/logs/`
- traces are structured entries inside log notes, not a new note type
- logs cover sessions, context packets, writebacks, proposals, confirmations, background job runs, reminder surfacing/suppression, failures, partial writes, and restart recovery
- optional runtime audit dashboards are `index` notes that own visibility only
- `P5-T7` defined model and reasoning-effort routing
- routing is based on consequence, ambiguity, sensitivity, capability class, verification, and blast radius
- exact provider/model choices remain runtime configuration, not durable behavior policy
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
- Phase 6 is complete
- `P7-T1` is complete
- `P7-T2` is complete
- `P7-T3` is complete
- `P7-T4` is complete
- Phase 7 is complete for this design pass

## Blockers

- none

## Immediate Next Steps

1. create Phase 12 artifact stubs under `phases/phase-12-operating-workflow/`
2. start `P12-T1 - Implement start-of-day sync`
3. use governed writeback and proposal flow for any daily note, priority, reminder, task, or plan updates
4. keep external notifications and calendar mutation disabled

## Watchouts

- clear active chat context at the end of each phase only after `STATE.md`, `SESSION-LOG.md`, `HANDOFF.md`, and phase summaries are complete
- preserve the markdown/text durable memory boundary
- direct text ingestion should land as `capture` unless it clearly belongs in inbox review or needs classification
- imported markdown should not trust arbitrary upstream frontmatter as active Codex Brain metadata
- generic supported web URL ingestion should not be used for YouTube or X links; those are `P3-T4`
- selection-only or highlight-only clips must not be treated as full-source evidence
- YouTube descriptions are not transcript evidence; use the Web Clipper Reader transcript when available
- X media is not durable evidence unless represented as text or durable links
- filenames must not be treated as proof of source identity; use `source_ref` and body context
- downstream notes should cite internal preserved evidence notes, not only external URLs
- duplicate titles may indicate a merge or deduplication question, not just a filename suffix problem
- raw input should remain recoverable after cleanup or promotion
- normalization should not promote every interesting sentence; promote only when an output has a clear canonical owner and future use
- daily notes should link to durable notes rather than becoming their permanent home
- daily notes can surface profile candidates and project feedback, but stable profile/project changes require normalization and evidence
- weekly review should summarize and normalize daily-note signals without becoming a second project database
- active priorities should stay visible without duplicating task, plan, project, daily-note, or weekly-review ownership
- task and plan state transitions should update owning task and plan notes, not only daily, weekly, or dashboard surfaces
- internal calendar-like planning should stay local to markdown artifacts and must not imply external calendar integration
- reminder behavior should use local markdown schedule and task data, but must not imply external calendar, notification, background polling, OS alarm, autonomous outreach, or chat-alert integration unless later capability records approve it
- Phase 5 should not weaken Phase 4 ownership boundaries; daily notes, weekly reviews, active priorities, task/plan states, schedule awareness, and reminders must still link to owning artifacts
- do not introduce hidden behavior drift in the first runtime surface
- do not turn model selection into hidden behavior drift; durable contracts remain model-agnostic
- do not let scoped self-improvement research become unrestricted scraping
- reminder behavior should reduce friction, not create noise
- treat ambiguous note classification as a user-confirmation workflow, not as a reason to invent a new note type or folder
- include intent-level summaries at the end of task summaries
- every implementation phase must end with an intent-level summary in its `SUMMARY.md`
- keep personal operating value visible, not only knowledge correctness

## Optional Resume Prompt

Continue Codex Brain from `Phase 12 - Operating Workflow V0`. Read `HANDOFF.md`, `STATE.md`, `ROADMAP.md`, `REQUIREMENTS.md`, `phases/phase-11-writeback-capabilities/SUMMARY.md`, `phases/phase-11-writeback-capabilities/VERIFICATION.md`, `runtime/README.md`, and `phases/phase-4-daily-sync/SUMMARY.md` first. Create Phase 12 artifact stubs under `phases/phase-12-operating-workflow/`, then begin `P12-T1 - Implement start-of-day sync`. Use Phase 11 governed writeback for any durable updates, keep external notifications/calendar mutation disabled, and keep ambiguous operating changes as proposals.
