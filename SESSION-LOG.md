# Session Log

Use reverse chronological order. Add one section per substantive session.

---

## Session: 2026-04-16 phase-14-vps-deployment

- Active Phase: `Phase 14 - External Capability Pilot And Deployment Hardening`
- Active Task: `P14-T1 - Deploy the private chat runtime to the VPS`
- Session Status: completed

### Goals For This Session

- process Mithun's Phase 14 deployment decisions
- verify SSH authentication
- deploy and verify the private VPS runtime
- keep Phase 14 artifacts current

### Work Completed

- captured SSH tunnel deployment mode, VPS host, SSH user/port, existing repo path, token handling, service permissions, persistent storage preference, and draft PR publish decision
- verified initial SSH auth failure, found the Windows-mounted key, copied it into Linux `~/.ssh/codex_brain_vps` with safe permissions, and verified SSH access
- inspected the VPS and found `/root/Codex-Brain` empty and `/root` not service-user-readable
- created service user `codex`
- deployed the app under `/opt/codex-brain`
- generated the production token on the VPS and stored it only in `/opt/codex-brain/deploy/codex-brain.env`
- installed, enabled, and started `codex-brain.service`
- fixed runtime startup logging so it does not print the token
- rotated the production token after the startup log fix
- verified localhost-only bind, auth gating, authenticated UI/API, Phase 14 API readiness, and log persistence
- updated Phase 14 artifacts from partial/blocked to completed

### Artifacts Created Or Updated

- `runtime/codex_brain_runtime/chat_server.py`
- `HANDOFF.md`
- `STATE.md`
- `PROJECT.md`
- `SESSION-LOG.md`
- `phases/phase-14-external-capability-deployment/RESEARCH.md`
- `phases/phase-14-external-capability-deployment/PLAN.md`
- `phases/phase-14-external-capability-deployment/VERIFICATION.md`
- `phases/phase-14-external-capability-deployment/SUMMARY.md`

### Decisions Made

- Generate the production token during deployment and keep it out of committed project files.
- Keep `P14-T5` intentionally skipped because Mithun answered `Run draft PR publish pilot: no`.
- Use `/opt/codex-brain` as the deployed app path because `/root/Codex-Brain` was empty and `/root` is not readable by the unprivileged service user.

### Verification Performed

- `ssh -o BatchMode=yes -o StrictHostKeyChecking=accept-new -o ConnectTimeout=8 -p 22 root@204.168.209.135 ...`
- `ssh -i ~/.ssh/codex_brain_vps -o IdentitiesOnly=yes -p 22 root@204.168.209.135 ...`
- `PYTHONPATH=runtime python3 -m unittest discover -s tests`
- `PYTHONPATH=runtime python3 -m codex_brain_runtime phase14 deployment-readiness`
- `PYTHONPATH=runtime python3 -m codex_brain_runtime continuity-check --expected-phase "Phase 14 - External Capability Pilot And Deployment Hardening" --expected-task "P14-T1 - Deploy the private chat runtime to the VPS" --phase-dir phases/phase-14-external-capability-deployment`
- remote `python3 -m unittest discover -s tests` passed with 37 tests
- remote `phase14 deployment-readiness` passed with status `ready`
- remote continuity check passed
- `systemctl is-active codex-brain` returned `active`
- `curl http://127.0.0.1:8765/health` passed
- unauthenticated UI request returned HTTP 401
- authenticated UI, chat API, and Phase 14 API requests passed
- `journalctl -u codex-brain -n 3` showed startup logging without the token

### Blockers Or Open Questions

- Phase 15 is not defined in `ROADMAP.md`.
- The repository still has no baseline commit.

### Recommended Next Action

- define or confirm the Phase 15 roadmap slice before advancing `STATE.md`.

---

## Session: 2026-04-15 phase-14-external-capability-deployment

- Active Phase: `Phase 14 - External Capability Pilot And Deployment Hardening`
- Active Task: `P14-T1` through `P14-T4`; `P14-T5` not run
- Session Status: partial

### Goals For This Session

- prepare private deployment hardening
- refresh provider registry metadata
- implement GitHub read/triage integration
- run a draft-only GitHub pilot
- only run draft PR publish with explicit approval

### Work Completed

- added `runtime/codex_brain_runtime/phase14.py`
- added `phase14` CLI workflows
- added token-gated `POST /api/phase14`
- added Phase 14 tests
- created deployment templates under `deploy/`
- refreshed `codex-brain-runtime.json` provider registry
- inspected `Eco-Basics/Codex-Brain` through the GitHub connector without mutation
- wrote read-only GitHub triage evidence under `05-system/github/`
- created a draft-only GitHub proposal under `05-system/proposals/`
- filled Phase 14 artifacts under `phases/phase-14-external-capability-deployment/`
- created canonical runtime log `05-system/logs/2026-04-15 Runtime Session - phase-14-external-capability-deployment.md`

### Artifacts Created Or Updated

- `deploy/README.md`
- `deploy/codex-brain.env.example`
- `deploy/codex-brain.service.example`
- `runtime/codex_brain_runtime/phase14.py`
- `runtime/codex_brain_runtime/cli.py`
- `runtime/codex_brain_runtime/chat_server.py`
- `runtime/README.md`
- `tests/test_phase14.py`
- `codex-brain-runtime.json`
- `05-system/github/triage-20260415T105135Z-Eco-Basics-Codex-Brain.md`
- `05-system/proposals/github-draft-20260415T105140Z-Eco-Basics-Codex-Brain.md`
- `phases/phase-14-external-capability-deployment/CONTEXT.md`
- `phases/phase-14-external-capability-deployment/RESEARCH.md`
- `phases/phase-14-external-capability-deployment/PLAN.md`
- `phases/phase-14-external-capability-deployment/UPGRADES.md`
- `phases/phase-14-external-capability-deployment/VERIFICATION.md`
- `phases/phase-14-external-capability-deployment/SUMMARY.md`
- `05-system/logs/2026-04-15 Runtime Session - phase-14-external-capability-deployment.md`
- `PROJECT.md`
- `STATE.md`
- `SESSION-LOG.md`
- `HANDOFF.md`

### Decisions Made

- Actual VPS deployment cannot be marked complete without production token and target details.
- Provider/model choices remain runtime configuration and do not invoke providers.
- GitHub read/triage is allowed through the active read-only capability.
- Draft-only GitHub output remains local proposal text until explicit posting or publishing approval exists.
- Draft PR publishing was correctly skipped.

### Verification Performed

- `PYTHONPATH=runtime python3 -m unittest discover -s tests`
- `PYTHONPATH=runtime python3 -m codex_brain_runtime phase14 deployment-readiness`
- `PYTHONPATH=runtime python3 -m codex_brain_runtime phase14 provider-refresh --apply`
- GitHub connector read of `Eco-Basics/Codex-Brain`
- `PYTHONPATH=runtime python3 -m codex_brain_runtime phase14 github-triage ...`
- `PYTHONPATH=runtime python3 -m codex_brain_runtime phase14 github-draft ...`
- `PYTHONPATH=runtime python3 -m codex_brain_runtime continuity-check --expected-phase "Phase 14 - External Capability Pilot And Deployment Hardening" --expected-task "P14-T1 - Deploy the private chat runtime to the VPS" --phase-dir phases/phase-14-external-capability-deployment`

### Recommended Next Action

- provide production SSH authentication and rerun `P14-T1`

---

## Session: 2026-04-15 phase-13-ingestion-v0

- Active Phase: `Phase 13 - Ingestion V0`
- Active Task: `P13-T1` through `P13-T5`
- Session Status: completed

### Goals For This Session

- implement direct text capture
- implement markdown file ingestion
- implement inbox review routing
- implement supported URL source intake stub
- implement post-ingestion normalization proposals

### Work Completed

- added `runtime/codex_brain_runtime/ingestion.py`
- added `ingest` CLI workflows
- added token-gated `POST /api/ingest`
- added ingestion workflow tests
- updated runtime command documentation
- created local direct-capture, unclassified-inbox, source, and normalization proposal verification artifacts
- filled Phase 13 artifacts under `phases/phase-13-ingestion-v0/`
- created Phase 14 artifact stubs under `phases/phase-14-external-capability-deployment/`
- updated `PROJECT.md`, `STATE.md`, and `HANDOFF.md` to move the next focus to Phase 14
- created canonical runtime log `05-system/logs/2026-04-15 Runtime Session - phase-13-ingestion-v0.md`

### Artifacts Created Or Updated

- `runtime/codex_brain_runtime/ingestion.py`
- `runtime/codex_brain_runtime/cli.py`
- `runtime/codex_brain_runtime/chat_server.py`
- `runtime/README.md`
- `tests/test_ingestion.py`
- `00-inbox/unclassified/2026-04-15 phase-13-ambiguous-intake.md`
- `01-captures/2026-04-15 phase-13-direct-capture.md`
- `02-sources/phase-13-verification-source.md`
- `02-sources/phase-13-url-stub-source.md`
- `05-system/proposals/ingestion-20260415T104233Z-01-captures-2026-04-15-phase-13-direct-capture-md-task.md`
- `phases/phase-13-ingestion-v0/CONTEXT.md`
- `phases/phase-13-ingestion-v0/RESEARCH.md`
- `phases/phase-13-ingestion-v0/PLAN.md`
- `phases/phase-13-ingestion-v0/UPGRADES.md`
- `phases/phase-13-ingestion-v0/VERIFICATION.md`
- `phases/phase-13-ingestion-v0/SUMMARY.md`
- `05-system/logs/2026-04-15 Runtime Session - phase-13-ingestion-v0.md`
- `phases/phase-14-external-capability-deployment/CONTEXT.md`
- `phases/phase-14-external-capability-deployment/RESEARCH.md`
- `phases/phase-14-external-capability-deployment/PLAN.md`
- `phases/phase-14-external-capability-deployment/UPGRADES.md`
- `phases/phase-14-external-capability-deployment/VERIFICATION.md`
- `phases/phase-14-external-capability-deployment/SUMMARY.md`
- `PROJECT.md`
- `STATE.md`
- `SESSION-LOG.md`
- `HANDOFF.md`

### Decisions Made

- Direct text ingestion creates raw captures by default.
- Ambiguous canonical ownership routes to `00-inbox/unclassified/`.
- Imported markdown frontmatter is preserved as evidence, not trusted as active schema.
- URL source intake is a stub for already-converted markdown only; it does not fetch URLs.
- Normalization is proposal-first and does not mutate downstream owner truth.

### Verification Performed

- `PYTHONPATH=runtime python3 -m unittest discover -s tests`
- `PYTHONPATH=runtime python3 -m codex_brain_runtime ingest text ...`
- `PYTHONPATH=runtime python3 -m codex_brain_runtime ingest text --route unclassified ...`
- `PYTHONPATH=runtime python3 -m codex_brain_runtime ingest markdown-file ...`
- `PYTHONPATH=runtime python3 -m codex_brain_runtime ingest url-source ...`
- `PYTHONPATH=runtime python3 -m codex_brain_runtime ingest normalize-proposal ...`
- `PYTHONPATH=runtime python3 -m codex_brain_runtime continuity-check --expected-phase "Phase 13 - Ingestion V0" --expected-task "P13-T1 - Implement direct text capture" --phase-dir phases/phase-13-ingestion-v0`

### Recommended Next Action

- start `P14-T1 - Deploy the private chat runtime to the VPS`

---

## Session: 2026-04-15 phase-12-operating-workflow

- Active Phase: `Phase 12 - Operating Workflow V0`
- Active Task: `P12-T1` through `P12-T5`
- Session Status: completed

### Goals For This Session

- implement start-of-day sync
- implement priority review
- implement reminder review
- implement task/plan update proposals
- implement end-of-day review

### Work Completed

- added `runtime/codex_brain_runtime/operating.py`
- added `operating` CLI workflows
- added token-gated `POST /api/operating`
- added operating workflow tests
- created local daily and operating index surfaces
- created proposal-only paths for priority refresh, task/plan update, and end-of-day carry-forward
- created Phase 12 artifacts under `phases/phase-12-operating-workflow/`
- created Phase 13 artifact stubs under `phases/phase-13-ingestion-v0/`
- updated `PROJECT.md`, `STATE.md`, and `HANDOFF.md` to move the next focus to Phase 13
- created canonical runtime log `05-system/logs/2026-04-15 Runtime Session - phase-12-operating-workflow.md`

### Artifacts Created Or Updated

- `runtime/codex_brain_runtime/operating.py`
- `runtime/codex_brain_runtime/cli.py`
- `runtime/codex_brain_runtime/chat_server.py`
- `runtime/README.md`
- `tests/test_operating.py`
- `codex-brain-runtime.json`
- `04-operating/daily/2026-04-15.md`
- `05-system/indexes/Active Priorities.md`
- `05-system/indexes/Schedule Outlook.md`
- `05-system/logs/2026-04-15 Action Audit.md`
- `05-system/proposals/operating-20260415T102631Z-Active-Priorities-Refresh-05-system-indexes-Active-Priorities.md.md`
- `05-system/proposals/operating-20260415T102638Z-Task-Or-Plan-Update-04-operating-tasks-phase-12-follow-up.md.md`
- `05-system/proposals/operating-20260415T102640Z-End-Of-Day-Carry-Forward-04-operating-daily-2026-04-15.md.md`
- `phases/phase-12-operating-workflow/CONTEXT.md`
- `phases/phase-12-operating-workflow/RESEARCH.md`
- `phases/phase-12-operating-workflow/PLAN.md`
- `phases/phase-12-operating-workflow/UPGRADES.md`
- `phases/phase-12-operating-workflow/VERIFICATION.md`
- `phases/phase-12-operating-workflow/SUMMARY.md`
- `05-system/logs/2026-04-15 Runtime Session - phase-12-operating-workflow.md`
- `phases/phase-13-ingestion-v0/CONTEXT.md`
- `phases/phase-13-ingestion-v0/RESEARCH.md`
- `phases/phase-13-ingestion-v0/PLAN.md`
- `phases/phase-13-ingestion-v0/UPGRADES.md`
- `phases/phase-13-ingestion-v0/VERIFICATION.md`
- `phases/phase-13-ingestion-v0/SUMMARY.md`
- `PROJECT.md`
- `STATE.md`
- `SESSION-LOG.md`
- `HANDOFF.md`

### Decisions Made

- Phase 12 operating workflows are local markdown workflows only.
- Start-of-day sync may create missing safe operating surfaces through governed writeback.
- Active Priorities and Schedule Outlook remain visibility indexes, not owner truth.
- Reminder review surfaces bounded candidates in the primary channel without external notifications.
- Task/plan and end-of-day durable changes are proposal-first.

### Verification Performed

- `PYTHONPATH=runtime python3 -m unittest discover -s tests`
- `PYTHONPATH=runtime python3 -m codex_brain_runtime operating start-day`
- `PYTHONPATH=runtime python3 -m codex_brain_runtime operating priority-review --proposed-refresh ...`
- `PYTHONPATH=runtime python3 -m codex_brain_runtime operating reminder-review`
- `PYTHONPATH=runtime python3 -m codex_brain_runtime operating task-plan-proposal ...`
- `PYTHONPATH=runtime python3 -m codex_brain_runtime operating end-day`
- `PYTHONPATH=runtime python3 -m codex_brain_runtime continuity-check --expected-phase "Phase 12 - Operating Workflow V0" --expected-task "P12-T1 - Implement start-of-day sync" --phase-dir phases/phase-12-operating-workflow`

### Recommended Next Action

- start `P13-T1 - Implement direct text capture`

---

## Session: 2026-04-15 phase-11-writeback-capabilities

- Active Phase: `Phase 11 - Durable Writeback, Logs, And Capability Records`
- Active Task: `P11-T1` through `P11-T5`
- Session Status: completed

### Goals For This Session

- create standalone capability notes
- implement action-audit entry generation
- implement proposal versus direct-write behavior
- implement rollback/correction baselines
- implement end-of-task continuity checks

### Work Completed

- created six standalone capability notes under `05-system/capabilities/`
- implemented capability discovery
- implemented governed local markdown writeback
- implemented action-audit logs
- implemented proposal creation for high-risk or unclear writes
- implemented pre-write snapshots for applied writes
- implemented continuity checks
- added `capabilities`, `governed-write`, and `continuity-check` CLI commands
- added token-gated `/api/writeback`
- added tests for capability discovery, governed writeback, proposals, snapshots, continuity, and chat writeback
- created Phase 11 artifacts under `phases/phase-11-writeback-capabilities/`
- updated `PROJECT.md`, `STATE.md`, and `HANDOFF.md` to move the next focus to Phase 12
- created canonical runtime log `05-system/logs/2026-04-15 Runtime Session - phase-11-writeback-capabilities.md`

### Artifacts Created Or Updated

- `05-system/capabilities/internal-action-audit-log-mutation.md`
- `05-system/capabilities/local-markdown-writeback.md`
- `05-system/capabilities/github-read-triage.md`
- `05-system/capabilities/github-draft-output.md`
- `05-system/capabilities/github-draft-pr-publish.md`
- `05-system/capabilities/github-approved-comments-reviews.md`
- `runtime/codex_brain_runtime/capabilities.py`
- `runtime/codex_brain_runtime/action_audit.py`
- `runtime/codex_brain_runtime/governed_writeback.py`
- `runtime/codex_brain_runtime/continuity.py`
- `runtime/codex_brain_runtime/cli.py`
- `runtime/codex_brain_runtime/chat_server.py`
- `runtime/README.md`
- `tests/test_governed_writeback.py`
- `tests/test_chat.py`
- `phases/phase-11-writeback-capabilities/CONTEXT.md`
- `phases/phase-11-writeback-capabilities/RESEARCH.md`
- `phases/phase-11-writeback-capabilities/PLAN.md`
- `phases/phase-11-writeback-capabilities/UPGRADES.md`
- `phases/phase-11-writeback-capabilities/VERIFICATION.md`
- `phases/phase-11-writeback-capabilities/SUMMARY.md`
- `05-system/logs/2026-04-15 Action Audit.md`
- `05-system/proposals/proposal-20260415T101908Z-ROADMAP.md.md`
- `05-system/logs/2026-04-15 Runtime Session - phase-11-writeback-capabilities.md`
- `PROJECT.md`
- `STATE.md`
- `SESSION-LOG.md`
- `HANDOFF.md`

### Decisions Made

- Phase 11 governs local markdown writes through capability records and action-audit logs.
- High-risk or unclear writes create proposal notes instead of mutating targets.
- Applied writes create pre-write snapshots when the target exists.
- GitHub capability notes are inspectable boundaries only; Phase 11 does not execute GitHub side effects.
- Continuity checking is a CLI command rather than a hidden background behavior.

### Verification Performed

- `PYTHONPATH=runtime python3 -m unittest discover -s tests`
- `PYTHONPATH=runtime python3 -m codex_brain_runtime capabilities`
- `PYTHONPATH=runtime python3 -m codex_brain_runtime governed-write HANDOFF.md --text preview --trigger "Phase 11 verification dry run"`
- `PYTHONPATH=runtime python3 -m codex_brain_runtime governed-write ROADMAP.md --text preview --risk high --trigger "Phase 11 verification proposal"`
- `PYTHONPATH=runtime python3 -m codex_brain_runtime continuity-check --expected-phase "Phase 11 - Durable Writeback, Logs, And Capability Records" --expected-task "P11-T1 - Create standalone capability notes for approved v1 workflows" --phase-dir phases/phase-11-writeback-capabilities`

### Recommended Next Action

- create Phase 12 artifacts and start `P12-T1 - Implement start-of-day sync`

---

## Session: 2026-04-15 phase-10-private-chat

- Active Phase: `Phase 10 - Private Chat Surface V0`
- Active Task: `P10-T1` through `P10-T5`
- Session Status: completed

### Goals For This Session

- scaffold the private browser chat UI
- connect chat requests to the Phase 9 runtime response path
- add local chat session logging
- add VPS-ready host, port, and token configuration
- add minimum private-access protection

### Work Completed

- created Phase 10 artifacts under `phases/phase-10-private-chat/`
- added chat config to `codex-brain-runtime.json`
- implemented a Python standard-library HTTP chat server
- implemented token-gated UI and API access
- implemented `/api/chat`
- connected chat turns to context packet, route selection, route logs, and response shell
- implemented local chat session logs
- added static UI assets
- added `serve` CLI command
- added chat tests
- updated `PROJECT.md`, `STATE.md`, and `HANDOFF.md` to move the next focus to Phase 11
- created canonical runtime log `05-system/logs/2026-04-15 Runtime Session - phase-10-private-chat.md`

### Artifacts Created Or Updated

- `codex-brain-runtime.json`
- `runtime/README.md`
- `runtime/codex_brain_runtime/chat_server.py`
- `runtime/codex_brain_runtime/chat_session.py`
- `runtime/codex_brain_runtime/static/index.html`
- `runtime/codex_brain_runtime/static/styles.css`
- `runtime/codex_brain_runtime/static/app.js`
- `runtime/codex_brain_runtime/cli.py`
- `runtime/codex_brain_runtime/config.py`
- `tests/test_chat.py`
- `phases/phase-10-private-chat/CONTEXT.md`
- `phases/phase-10-private-chat/RESEARCH.md`
- `phases/phase-10-private-chat/PLAN.md`
- `phases/phase-10-private-chat/UPGRADES.md`
- `phases/phase-10-private-chat/VERIFICATION.md`
- `phases/phase-10-private-chat/SUMMARY.md`
- `05-system/logs/2026-04-15 Chat Session Log.md`
- `05-system/logs/2026-04-15 Runtime Session - phase-10-private-chat.md`
- `PROJECT.md`
- `STATE.md`
- `SESSION-LOG.md`
- `HANDOFF.md`

### Decisions Made

- Phase 10 uses the Python standard library HTTP server rather than adding a web framework.
- The chat server binds to `127.0.0.1:8765` by default.
- The v0 private-access guard is a static token supplied through query string or `X-Codex-Brain-Token`.
- Chat turns use the Phase 9 response shell and do not call external model providers.
- Session logs are local markdown operational evidence, not durable truth owners.

### Verification Performed

- `PYTHONPATH=runtime python3 -m codex_brain_runtime health`
- `PYTHONPATH=runtime python3 -m unittest discover -s tests`
- `PYTHONPATH=runtime python3 -m codex_brain_runtime serve`
- unauthorized `GET /` returned 401
- authorized `GET /?token=local-dev-token` returned HTML
- authorized `POST /api/chat` returned a runtime response and wrote a chat session log

### Recommended Next Action

- create Phase 11 artifacts and start `P11-T1 - Create standalone capability notes for approved v1 workflows`

---

## Session: 2026-04-15 phase-9-context-routing

- Active Phase: `Phase 9 - Context Packet And Model Routing Engine`
- Active Task: `P9-T1` through `P9-T5`
- Session Status: completed

### Goals For This Session

- implement request classification
- implement bounded context packet assembly
- implement abstract model-tier routing from runtime config
- implement local routing logs
- implement response shell for the future private chat surface

### Work Completed

- created Phase 9 artifacts under `phases/phase-9-context-routing/`
- added deterministic request classification
- added bounded context packet assembly
- added abstract model route selection and config registry shape
- added optional local routing log writes
- added response shell output
- added CLI commands: `classify`, `packet`, `route`, `respond`
- added tests for classification, packets, routing, response shell, and routing logs
- updated `PROJECT.md`, `STATE.md`, and `HANDOFF.md` to move the next focus to Phase 10
- created canonical runtime log `05-system/logs/2026-04-15 Runtime Session - phase-9-context-routing.md`

### Artifacts Created Or Updated

- `codex-brain-runtime.json`
- `runtime/README.md`
- `runtime/codex_brain_runtime/classification.py`
- `runtime/codex_brain_runtime/context_packet.py`
- `runtime/codex_brain_runtime/routing.py`
- `runtime/codex_brain_runtime/routing_log.py`
- `runtime/codex_brain_runtime/response.py`
- `runtime/codex_brain_runtime/cli.py`
- `runtime/codex_brain_runtime/config.py`
- `tests/test_classification.py`
- `tests/test_context_routing.py`
- `phases/phase-9-context-routing/CONTEXT.md`
- `phases/phase-9-context-routing/RESEARCH.md`
- `phases/phase-9-context-routing/PLAN.md`
- `phases/phase-9-context-routing/UPGRADES.md`
- `phases/phase-9-context-routing/VERIFICATION.md`
- `phases/phase-9-context-routing/SUMMARY.md`
- `05-system/logs/2026-04-15 Routing Log.md`
- `05-system/logs/2026-04-15 Runtime Session - phase-9-context-routing.md`
- `PROJECT.md`
- `STATE.md`
- `SESSION-LOG.md`
- `HANDOFF.md`

### Decisions Made

- Phase 9 classification is deterministic and fixture-tested.
- Context packets include artifact records and owner references, not full artifact bodies.
- Provider/model registry entries remain runtime configuration placeholders until deployment-time refresh.
- Route logging is local and opt-in via `--log`.
- The response shell does not call external model providers.

### Verification Performed

- `PYTHONPATH=runtime python3 -m codex_brain_runtime health`
- `PYTHONPATH=runtime python3 -m codex_brain_runtime manifest`
- `PYTHONPATH=runtime python3 -m unittest discover -s tests`
- `PYTHONPATH=runtime python3 -m codex_brain_runtime classify "Run Phase 9"`
- `PYTHONPATH=runtime python3 -m codex_brain_runtime packet "Run Phase 9"`
- `PYTHONPATH=runtime python3 -m codex_brain_runtime route "Help me decide the model routing policy"`
- `PYTHONPATH=runtime python3 -m codex_brain_runtime route "Run Phase 9" --log`
- `PYTHONPATH=runtime python3 -m codex_brain_runtime respond "Run Phase 9" --log`

### Recommended Next Action

- create Phase 10 artifacts and start `P10-T1 - Scaffold the private chat UI`

---

## Session: 2026-04-15 phase-8-v0-runtime

- Active Phase: `Phase 8 - V0 Runtime Foundation`
- Active Task: `P8-T1` through `P8-T6`
- Session Status: completed

### Goals For This Session

- use `https://github.com/Eco-Basics/Codex-Brain.git` as the project repository
- create Phase 8 artifacts
- choose the runtime stack and layout
- scaffold a runnable local runtime foundation
- prove safe markdown read/write behavior with tests and dry-run writeback

### Work Completed

- initialized this workspace as a local git repo on `main`
- set `origin` to `https://github.com/Eco-Basics/Codex-Brain.git`
- created Phase 8 artifacts under `phases/phase-8-v0-runtime/`
- selected a dependency-light Python package and CLI-first layout
- created `codex-brain-runtime.json`, `pyproject.toml`, `runtime/`, and `tests/`
- implemented health, bounded manifest, markdown adapter, artifact discovery, dry-run writeback preview, and append-correction preview
- added fixture-based unit tests
- updated `PROJECT.md`, `STATE.md`, and `HANDOFF.md` to move the next focus to Phase 9
- created canonical runtime log `05-system/logs/2026-04-15 Runtime Session - phase-8-v0-runtime.md`

### Artifacts Created Or Updated

- `codex-brain-runtime.json`
- `pyproject.toml`
- `.gitignore`
- `runtime/README.md`
- `runtime/codex_brain_runtime/`
- `tests/`
- `phases/phase-8-v0-runtime/CONTEXT.md`
- `phases/phase-8-v0-runtime/RESEARCH.md`
- `phases/phase-8-v0-runtime/PLAN.md`
- `phases/phase-8-v0-runtime/UPGRADES.md`
- `phases/phase-8-v0-runtime/VERIFICATION.md`
- `phases/phase-8-v0-runtime/SUMMARY.md`
- `05-system/logs/2026-04-15 Runtime Session - phase-8-v0-runtime.md`
- `PROJECT.md`
- `STATE.md`
- `SESSION-LOG.md`
- `HANDOFF.md`

### Decisions Made

- Phase 8 v0 runtime uses Python 3.12 standard library only.
- Runtime code lives under `runtime/codex_brain_runtime/`.
- Writeback commands are dry-run by default.
- Exact provider/model names remain runtime configuration, not durable policy.
- External side effects remain disabled and unreachable in Phase 8.

### Verification Performed

- `PYTHONPATH=runtime python3 -m codex_brain_runtime health`
- `PYTHONPATH=runtime python3 -m codex_brain_runtime manifest`
- `PYTHONPATH=runtime python3 -m unittest discover -s tests`
- `PYTHONPATH=runtime python3 -m codex_brain_runtime write-preview HANDOFF.md --text preview`

### Recommended Next Action

- start `P9-T1 - Implement request classification`

---

## Session: 2026-04-14 implementation-roadmap-layout

- Active Phase: `Post-Phase 7 Roadmap`
- Active Task: `Lay out implementation roadmap`
- Session Status: completed

### Goals For This Session

- answer whether `/project-init` defined implementation phases
- add a concrete implementation roadmap before coding starts
- move the project from completed design/pilot work into Phase 8 implementation

### Work Completed

- confirmed the existing roadmap ended at Phase 7 and did not define implementation phases
- added an `Implementation Roadmap` section to `ROADMAP.md`
- added the rule that every implementation phase must end with an intent-level summary in its `SUMMARY.md`
- defined Phase 8 through Phase 14:
  - Phase 8: V0 Runtime Foundation
  - Phase 9: Context Packet And Model Routing Engine
  - Phase 10: Private Chat Surface V0
  - Phase 11: Durable Writeback, Logs, And Capability Records
  - Phase 12: Operating Workflow V0
  - Phase 13: Ingestion V0
  - Phase 14: External Capability Pilot And Deployment Hardening
- updated `PROJECT.md` to identify Phase 8 as the next focus
- updated `STATE.md` and `HANDOFF.md` to resume from `P8-T1`

### Artifacts Created Or Updated

- `ROADMAP.md`
- `PROJECT.md`
- `STATE.md`
- `SESSION-LOG.md`
- `HANDOFF.md`

### Decisions Made

- `/project-init` is complete as a design scaffold; implementation starts with Phase 8
- Phase 8 should create the actual runtime foundation before private chat or external capabilities
- the first implementation task is `P8-T1 - Choose the implementation stack and repo/app layout`
- every implementation phase summary must include an intent-level summary connecting the implemented slice back to Codex Brain's core purpose and requirements

### Verification Performed

- checked roadmap boundary after Phase 7
- checked implementation phases include goals, tasks, tests, and exit gates
- checked state and handoff now point to Phase 8

### Recommended Next Action

- create Phase 8 artifact stubs and start `P8-T1`

---

## Session: 2026-04-14 p7-t4-candidate-improvements

- Active Phase: `Phase 7 - Integrated Pilot And Retrospective`
- Active Task: `P7-T4 - Convert recurring friction into candidate improvements`
- Session Status: completed

### Goals For This Session

- convert recurring pilot friction into candidate improvements
- capture candidates as backlog items, thread entries, upgrade entries, or rule proposals
- avoid treating candidates as approved runtime or capability policy

### Work Completed

- created `phases/phase-7-pilot/IMPROVEMENTS-2026-04-14.md`
- created `backlog/pilot-friction-hardening.md`
- updated `phases/phase-7-pilot/UPGRADES.md` with low-effort, high-value candidates
- updated `threads/runtime-reasoning-and-capability-risk-routing.md` with Phase 7 pilot learning
- appended P7-T4 trace and action-audit entries to the canonical runtime log
- updated Phase 7 research, plan, verification, and summary
- marked Phase 7 complete for this design pass

### Artifacts Created Or Updated

- `phases/phase-7-pilot/IMPROVEMENTS-2026-04-14.md`
- `backlog/pilot-friction-hardening.md`
- `phases/phase-7-pilot/UPGRADES.md`
- `threads/runtime-reasoning-and-capability-risk-routing.md`
- `05-system/logs/2026-04-14 Runtime Session - phase-7-pilot.md`
- `phases/phase-7-pilot/RESEARCH.md`
- `phases/phase-7-pilot/PLAN.md`
- `phases/phase-7-pilot/VERIFICATION.md`
- `phases/phase-7-pilot/SUMMARY.md`
- `STATE.md`
- `SESSION-LOG.md`
- `HANDOFF.md`

### Decisions Made

- P7-T4 candidates are not approved durable runtime/capability changes
- standalone capability notes, rollback baselines, and external-capability follow-up pilots should be deferred as implementation hardening
- pilot/evidence templates, log ownership boundary, and end-of-task consistency checklist are low-effort upgrade candidates
- Phase 7 is complete for this design pass

### Verification Performed

- checked improvement package exists and maps candidate improvements to friction IDs
- checked backlog hardening item exists and includes why it matters, linked requirements, deferred improvements, and why deferred
- checked upgrades file contains the Phase 7 candidate improvements
- checked runtime/capability thread has additive Phase 7 pilot learning
- checked runtime log includes P7-T4 trace and action-audit entries
- checked Phase 7 plan marks all P7 tasks complete

### Blockers Or Open Questions

- none blocking
- next roadmap decision should choose whether to promote candidates into implementation tasks, decisions, or a next phase

### Recommended Next Action

- decide the next roadmap action after Phase 7: implementation hardening, selected candidate promotion, or next-phase definition

### Handoff Notes

- Phase 7 is complete for this design pass
- do not treat P7-T4 candidates as approved policy without a decision or task owner
- highest-value candidates are pilot/evidence templates, log ownership boundary, standalone capability notes, rollback baselines, and end-of-task consistency checks

---

## Session: 2026-04-14 p7-t3-friction-rescue-log

- Active Phase: `Phase 7 - Integrated Pilot And Retrospective`
- Active Task: `P7-T3 - Document friction and rescue points`
- Session Status: completed

### Goals For This Session

- document the weak spots observed during the P7-T1/P7-T2 pilot
- record rescue behavior without prematurely converting it into improvements
- advance the project to P7-T4 candidate-improvement conversion

### Work Completed

- created `phases/phase-7-pilot/FRICTION-LOG-2026-04-14.md`
- documented eight friction items with severity, observed artifact, why it matters, rescue used, residual risk, and P7-T4 candidacy
- captured rescue pattern summary
- appended P7-T3 trace and action-audit entries to the canonical runtime log
- updated Phase 7 research, plan, verification, and summary
- advanced active work to `P7-T4 - Convert recurring friction into candidate improvements`

### Artifacts Created Or Updated

- `phases/phase-7-pilot/FRICTION-LOG-2026-04-14.md`
- `05-system/logs/2026-04-14 Runtime Session - phase-7-pilot.md`
- `phases/phase-7-pilot/RESEARCH.md`
- `phases/phase-7-pilot/PLAN.md`
- `phases/phase-7-pilot/VERIFICATION.md`
- `phases/phase-7-pilot/SUMMARY.md`
- `STATE.md`
- `SESSION-LOG.md`
- `HANDOFF.md`

### Decisions Made

- P7-T3 should remain diagnostic and not create backlog items, thread entries, or rule proposals directly
- all eight friction items are candidates for P7-T4 review
- stale-reference risk and overlapping log surfaces are the highest-risk recurring operational issues
- standalone capability notes are the most important implementation-facing issue before external side-effect pilots

### Verification Performed

- checked the friction log exists
- checked it includes eight named friction items and rescue behavior
- checked it marks P7-T4 candidacy without creating improvements directly
- checked the runtime log includes P7-T3 trace and action-audit entries
- checked Phase 7 plan marks P7-T1, P7-T2, and P7-T3 complete and P7-T4 active

### Blockers Or Open Questions

- none blocking
- P7-T4 must decide which friction items become backlog items, thread entries, or rule proposals

### Recommended Next Action

- run `P7-T4 - Convert recurring friction into candidate improvements`

### Handoff Notes

- continue Phase 7 from `P7-T4`
- read the friction log before creating improvements
- preserve the distinction between observed friction and approved changes

---

## Session: 2026-04-14 p7-t2-pilot-evidence-package

- Active Phase: `Phase 7 - Integrated Pilot And Retrospective`
- Active Task: `P7-T2 - Capture notes, plans, logs, and resulting knowledge changes`
- Session Status: completed

### Goals For This Session

- package the P7-T1 pilot evidence so the run can be audited after the fact
- capture notes, plans, logs, resulting knowledge changes, evidence gaps, and next task
- preserve Phase 6 capability boundaries while doing local markdown writeback only

### Work Completed

- created `phases/phase-7-pilot/EVIDENCE-PACKAGE-2026-04-14.md`
- mapped the P7-T1 audit path from handoff through session log
- inventoried evidence needs and captured status
- mapped artifact ownership across pilot run, evidence package, runtime log, phase artifacts, state, session log, and handoff
- captured resulting knowledge changes and plan changes
- recorded evidence gaps and limits
- appended P7-T2 trace and action-audit entries to the canonical runtime log
- updated Phase 7 research, plan, verification, and summary
- advanced active work to `P7-T3 - Document friction and rescue points`

### Artifacts Created Or Updated

- `phases/phase-7-pilot/EVIDENCE-PACKAGE-2026-04-14.md`
- `05-system/logs/2026-04-14 Runtime Session - phase-7-pilot.md`
- `phases/phase-7-pilot/RESEARCH.md`
- `phases/phase-7-pilot/PLAN.md`
- `phases/phase-7-pilot/VERIFICATION.md`
- `phases/phase-7-pilot/SUMMARY.md`
- `STATE.md`
- `SESSION-LOG.md`
- `HANDOFF.md`

### Decisions Made

- P7-T2 should create a separate evidence package rather than overloading the P7-T1 pilot-run record
- the evidence package owns the audit map, while the canonical runtime log owns trace/action-audit evidence
- P7-T3 should handle friction and rescue points rather than resolving them inside P7-T2

### Verification Performed

- checked the evidence package exists
- checked it includes audit path, evidence inventory, ownership map, resulting knowledge changes, plan changes, gaps, and next task
- checked the runtime log includes P7-T2 trace and action-audit entries
- checked Phase 7 plan marks P7-T1 and P7-T2 complete and P7-T3 active
- checked state and handoff now resume from P7-T3

### Blockers Or Open Questions

- none blocking
- P7-T3 should turn the observed artifact-shape, dual-log-surface, and standalone-capability-note issues into an explicit friction/rescue log

### Recommended Next Action

- run `P7-T3 - Document friction and rescue points`

### Handoff Notes

- continue Phase 7 from `P7-T3`
- read the P7-T1 pilot run and P7-T2 evidence package before writing the friction log
- preserve P7-T2's ownership separation: evidence package maps evidence, runtime log owns traces/actions, state/handoff own continuity

---

## Session: 2026-04-14 p7-t1-integrated-pilot-run

- Active Phase: `Phase 7 - Integrated Pilot And Retrospective`
- Active Task: `P7-T1 - Run one real workflow end to end`
- Session Status: completed

### Goals For This Session

- run the first real Phase 7 workflow end to end
- preserve Phase 6 capability boundaries while producing durable pilot evidence
- advance the project to the pilot evidence-packaging task

### Work Completed

- used the active handoff/model-routing/writeback session as the first integrated pilot workflow
- loaded handoff, state, roadmap, requirements, Phase 7 artifacts, P5-T7 routing rules, and Phase 6 capability/logging rules
- recommended `gpt-5.4` with `high` reasoning for Phase 7 because the work is multi-artifact, capability-adjacent, and potentially runtime-shaping
- selected `API-W4 - Internal Action Audit And Log Mutation` as the approved capability boundary for the pilot writeback
- created a dedicated Phase 7 pilot-run artifact
- created a canonical runtime log note with trace entries and an action-audit entry
- updated Phase 7 context, research, plan, verification, and summary
- advanced active work to `P7-T2 - Capture notes, plans, logs, and resulting knowledge changes`

### Artifacts Created Or Updated

- `phases/phase-7-pilot/PILOT-RUN-2026-04-14.md`
- `05-system/logs/2026-04-14 Runtime Session - phase-7-pilot.md`
- `phases/phase-7-pilot/CONTEXT.md`
- `phases/phase-7-pilot/RESEARCH.md`
- `phases/phase-7-pilot/PLAN.md`
- `phases/phase-7-pilot/VERIFICATION.md`
- `phases/phase-7-pilot/SUMMARY.md`
- `STATE.md`
- `SESSION-LOG.md`
- `HANDOFF.md`

### Decisions Made

- the first Phase 7 pilot should be the active handoff-driven runtime/admin workflow rather than an external side-effect workflow
- `gpt-5.4` with `high` reasoning is the recommended route for Phase 7 execution
- `extra-high` reasoning should be reserved for retrospective outputs that would change runtime, capability, model-routing, or self-evolution policy
- canonical runtime logs under `05-system/logs/` should coexist with top-level `SESSION-LOG.md` during the pilot because they serve different continuity needs

### Verification Performed

- checked the pilot has a recorded input, loaded context, selected route, capability boundary, durable outputs, and next task
- checked no external notifications, calendar mutation, deployment automation, autonomous research, external agent communication, GitHub publish/comment action, or non-GitHub external API mutation occurred
- checked Phase 7 plan now marks `P7-T1` complete and `P7-T2` active
- checked Phase 7 verification includes a P7-T1 walkthrough
- checked the canonical runtime log contains trace and action-audit evidence

### Blockers Or Open Questions

- none blocking
- `P7-T2` should clarify the evidence package and the relationship between project-control logs and canonical runtime logs
- `P7-T2` or `P7-T4` should decide whether Phase 6 approved workflow definitions should become standalone capability notes under `05-system/capabilities/`

### Recommended Next Action

- run `P7-T2 - Capture notes, plans, logs, and resulting knowledge changes`

### Handoff Notes

- continue Phase 7 from `P7-T2`
- read the pilot run artifact and canonical runtime log before adding new findings
- preserve the Phase 7 boundary: do not add external side effects unless a capability record covers the target, trigger, approval mode, evidence, and rollback/correction path

---

## Session: 2026-04-14 p6-t6-action-audit-evidence

- Active Phase: `Phase 6 - Capability Boundary And Explicit Actions`
- Active Task: `P6-T6 - Define logs and evidence for side-effectful actions`
- Session Status: completed

### Goals For This Session

- complete `P6-T6` by defining action-audit and rollback-evidence rules
- consolidate evidence requirements across GitHub, automation/webhooks, API mutation, capability records, and agent interactions
- close Phase 6 and prepare Phase 7

### Work Completed

- defined action-audit owners under canonical `log` notes
- defined action-audit entry template, stable action IDs, preflight evidence, approval evidence, execution evidence, post-state and verification evidence, rollback/correction evidence, failure evidence, blocked-action evidence, and dry-run evidence
- defined workflow-family evidence rules for GitHub, automation/webhooks, API mutation, capability changes, and agent interactions
- defined privacy/redaction rules and optional Capability Action Audit index behavior
- defined allowed and blocked capability walkthrough paths
- marked Phase 6 complete for design purposes
- created Phase 7 artifact stubs under `phases/phase-7-pilot/`
- advanced active work to `P7-T1 - Run one real workflow end to end`

### Artifacts Created Or Updated

- `phases/phase-6-capabilities/RESEARCH.md`
- `phases/phase-6-capabilities/PLAN.md`
- `phases/phase-6-capabilities/VERIFICATION.md`
- `phases/phase-6-capabilities/SUMMARY.md`
- `phases/phase-7-pilot/CONTEXT.md`
- `phases/phase-7-pilot/RESEARCH.md`
- `phases/phase-7-pilot/PLAN.md`
- `phases/phase-7-pilot/UPGRADES.md`
- `phases/phase-7-pilot/VERIFICATION.md`
- `phases/phase-7-pilot/SUMMARY.md`
- `STATE.md`
- `SESSION-LOG.md`
- `HANDOFF.md`

### Decisions Made

- action logs own execution evidence, while capability records own permission boundaries
- side-effectful actions require preflight, approval, execution, verification, failure, and rollback/correction evidence
- blocked side-effect attempts should be logged when meaningful
- dry-run success does not automatically activate a capability
- optional action audit indexes own visibility only
- Phase 7 should run one real workflow using an approved capability and capture pilot evidence

### Verification Performed

- checked action-audit owners and entry template are defined
- checked preflight, approval, execution, post-state, verification, rollback/correction, failure, blocked-action, and dry-run evidence rules are defined
- checked workflow-family evidence rules cover GitHub, automation/webhooks, API mutation, capability changes, and agent interactions
- checked privacy/redaction rules prevent logs from becoming sensitive data dumps
- checked optional audit index owns visibility only
- checked allowed and blocked capability walkthrough paths are defined
- checked Phase 6 exit checks are represented in verification

### Blockers Or Open Questions

- none blocking
- Phase 7 must choose the pilot workflow and approved capability before running it

### Recommended Next Action

- run `P7-T1 - Run one real workflow end to end`

### Handoff Notes

- continue from Phase 7
- preserve all Phase 6 capability boundaries during the pilot
- pick a real workflow that exercises memory, interaction, planning, and one approved capability

---

## Session: 2026-04-14 p6-t5-agent-interaction-rules

- Active Phase: `Phase 6 - Capability Boundary And Explicit Actions`
- Active Task: `P6-T5 - Define initial rules for interacting with other agents`
- Session Status: completed

### Goals For This Session

- complete `P6-T5` by defining initial rules for interacting with other agents
- separate internal helper/reviewer behavior from external agent communication, delegation, monitoring, or outreach
- keep agent outputs subordinate to Codex Brain's evidence, ownership, writeback, and capability rules

### Work Completed

- defined agent interaction classes for internal helpers, internal reviewers, user-mediated external input, prompt drafting, external communication, external delegation, and autonomous agent loops
- defined approved v1 workflows for internal helper analysis/drafting, internal second-pass review, user-mediated external agent output intake, draft external-agent prompts without sending, and agent result normalization
- defined core agent rules, blocked external interactions, context sharing rules, output trust rules, logging requirements, relationship to role modes, and relationship to P6-T4 capability records
- explicitly blocked direct external agent communication, external delegation, monitoring, autonomous loops, credential sharing, external-agent tool use, external-agent service mutation, and direct memory mutation
- advanced active work to `P6-T6 - Define logs and evidence for side-effectful actions`

### Artifacts Created Or Updated

- `phases/phase-6-capabilities/RESEARCH.md`
- `phases/phase-6-capabilities/PLAN.md`
- `phases/phase-6-capabilities/VERIFICATION.md`
- `phases/phase-6-capabilities/SUMMARY.md`
- `STATE.md`
- `SESSION-LOG.md`
- `HANDOFF.md`

### Decisions Made

- internal helper/reviewer agents may support bounded analysis, drafting, and critique but do not create separate companions, memories, permissions, or truth standards
- external agent output provided by Mithun is evidence or proposal material, not truth by itself
- Codex Brain may draft prompts for Mithun to send manually, but may not send them
- external agent communication, delegation, monitoring, and autonomous loops are side-effectful capabilities requiring P6-T4 records
- role modes do not create agent permissions

### Verification Performed

- checked agent interaction classes are defined
- checked approved v1 agent workflows are named and bounded
- checked internal helper/reviewer behavior is separated from external agent communication or delegation
- checked user-mediated external agent output is treated as evidence, not truth
- checked external agent communication, delegation, monitoring, autonomous loops, credentials, external mutation, and direct memory mutation remain blocked without P6-T4 records
- checked role modes do not create agent permissions

### Blockers Or Open Questions

- none blocking
- side-effect action audit and rollback-evidence rules remain undefined until `P6-T6`

### Recommended Next Action

- run `P6-T6 - Define logs and evidence for side-effectful actions`

### Handoff Notes

- continue Phase 6 from `P6-T6`
- preserve P6-T5's agent boundary while defining action-audit and rollback evidence
- P6-T6 should consolidate evidence requirements across GitHub, automation/webhooks, API mutation, capability records, and agent interactions

---

## Session: 2026-04-14 p6-t4-capability-approval-structure

- Active Phase: `Phase 6 - Capability Boundary And Explicit Actions`
- Active Task: `P6-T4 - Define the structure for approving a new capability`
- Session Status: completed

### Goals For This Session

- complete `P6-T4` by defining the reusable capability approval structure
- make new side-effectful actions impossible to add without an explicit operational record
- generalize P6-T1 through P6-T3 into a capability-definition template

### Work Completed

- defined canonical capability record ownership and recommended path
- defined capability lifecycle states: `proposed`, `drafting`, `review-needed`, `approved-for-dry-run`, `approved-limited`, `active`, `paused`, `superseded`, and `revoked`
- defined required capability record template covering summary, lifecycle, scope, triggers, approval mode, context, evidence, verification, failure behavior, rollback/correction, logs, routing, dry run, examples, and open questions
- defined required fields for a complete capability record
- defined approval modes: `blocked`, `draft-only`, `dry-run-only`, `explicit-request`, `confirmed-action`, `confirmed-config`, `per-run-approval`, and `limited-autonomous`
- defined capability approval flow, execution gate, scope rules, trigger rules, evidence/logging rules, failure/rollback rules, review/pause/revocation rules, and capability-change rules
- advanced active work to `P6-T5 - Define initial rules for interacting with other agents`

### Artifacts Created Or Updated

- `phases/phase-6-capabilities/RESEARCH.md`
- `phases/phase-6-capabilities/PLAN.md`
- `phases/phase-6-capabilities/VERIFICATION.md`
- `phases/phase-6-capabilities/SUMMARY.md`
- `STATE.md`
- `SESSION-LOG.md`
- `HANDOFF.md`

### Decisions Made

- capability records own operational permission boundaries
- decision notes own consequential approval rationale when needed
- log notes own execution evidence
- tools, tokens, installed connectors, automation events, role modes, and model confidence do not grant permission by themselves
- widening scope, targets, triggers, approval mode, autonomy, data intake, routing weakness, or external side effects requires confirmation
- failed execution-gate checks block the action or turn it into a proposal

### Verification Performed

- checked capability record owner and path convention are defined
- checked lifecycle states are defined
- checked required capability template covers scope, triggers, approval mode, evidence, failure behavior, rollback/correction, logging, routing, dry-run path, and review conditions
- checked execution gate blocks side-effectful action when any required capability check fails
- checked capability changes that widen scope or autonomy require confirmation
- checked tools, tokens, connectors, automation events, role modes, and model confidence do not grant permission by themselves

### Blockers Or Open Questions

- none blocking
- agent interaction rules remain undefined until `P6-T5`

### Recommended Next Action

- run `P6-T5 - Define initial rules for interacting with other agents`

### Handoff Notes

- continue Phase 6 from `P6-T5`
- preserve P6-T4's capability approval gate for any side-effectful agent interaction
- P6-T5 should separate internal helper/subagent behavior from external agent communication, delegation, or outreach

---

## Session: 2026-04-14 p6-t3-mutating-api-workflows

- Active Phase: `Phase 6 - Capability Boundary And Explicit Actions`
- Active Task: `P6-T3 - Define the first explicitly-defined mutating API workflows`
- Session Status: completed

### Goals For This Session

- complete `P6-T3` by defining the first mutating API capability records
- make allowed mutating API calls explicit rather than implied by available tokens, SDKs, connectors, endpoints, or automation
- preserve P6-T1 GitHub boundaries and P6-T2 automation/webhook boundaries

### Work Completed

- defined API mutation capability classes for internal runtime state, internal config, local log state, GitHub mutation, external service mutation, and admin/security mutation
- defined approved v1 API records for internal review queue mutation, internal webhook source registry mutation, internal provider registry metadata mutation, internal action-audit/log mutation, and the P6-T1 GitHub API mutation bridge
- defined API approval modes: direct internal evidence, explicit request, confirmed config change, confirmed external mutation, and blocked
- defined API evidence requirements for target system/object, mutation type, trigger, approval basis, pre-state, requested change, guard checks, result, post-state, idempotency key, owner links, rollback/correction, and failure state
- defined idempotency, safety, routing, and relationship rules between P6-T2 automation and P6-T3 API mutation
- explicitly blocked non-GitHub external API mutations such as notifications, calendar, outgoing webhooks, deployment/infrastructure, provider-account/security, payment, automatic replies, autonomous research, and destructive external operations
- advanced active work to `P6-T4 - Define the structure for approving a new capability`

### Artifacts Created Or Updated

- `phases/phase-6-capabilities/RESEARCH.md`
- `phases/phase-6-capabilities/PLAN.md`
- `phases/phase-6-capabilities/VERIFICATION.md`
- `phases/phase-6-capabilities/SUMMARY.md`
- `STATE.md`
- `SESSION-LOG.md`
- `HANDOFF.md`

### Decisions Made

- API availability is not permission
- GitHub API mutation remains governed by P6-T1 only
- automation/webhook triggers do not imply permission to mutate APIs
- v1 non-GitHub mutating API approval is limited to private Codex Brain runtime state/config/log mutations
- external API mutations require future capability records with explicit approval, evidence, idempotency, and rollback/correction behavior

### Verification Performed

- checked approved mutating API workflows are named and bounded
- checked each approved API mutation has target, trigger, approval mode, evidence requirements, idempotency, and rollback/correction rules
- checked internal runtime mutations are separated from external service mutations
- checked GitHub API mutation is constrained to P6-T1 workflows
- checked automation and webhook triggers do not imply API mutation permission
- checked non-GitHub external API mutations remain blocked until later capability records exist

### Blockers Or Open Questions

- none blocking
- a reusable capability approval template remains undefined until `P6-T4`

### Recommended Next Action

- run `P6-T4 - Define the structure for approving a new capability`

### Handoff Notes

- continue Phase 6 from `P6-T4`
- preserve P6-T3's API boundary: internal queue/config/log mutations and P6-T1-governed GitHub mutations are in scope; non-GitHub external API mutations are blocked without records
- P6-T4 should generalize the pattern into a capability-definition template

---

## Session: 2026-04-14 p6-t2-automation-webhooks

- Active Phase: `Phase 6 - Capability Boundary And Explicit Actions`
- Active Task: `P6-T2 - Define the first automation and webhook workflows`
- Session Status: completed

### Goals For This Session

- complete `P6-T2` by defining the first automation and webhook workflows
- create a pre-defined automation catalog with written trigger, approval, evidence, and failure boundaries
- keep automation as governed preparation and bounded intake rather than hidden external action

### Work Completed

- defined automation capability classes for local scheduled preparation, primary-channel surfacing, inbound webhook capture, inbound webhook signals, local automation writes, outbound notifications, external mutations, and autonomous research
- defined approved v1 workflows for runtime readiness checks, daily/weekly local preparation, primary-channel review packet surfacing, inbound webhook capture to review queue, inbound GitHub event signals, and local/manual webhook tests
- defined source registration requirements for inbound webhooks, including source owner, endpoint purpose, verification method, accepted event types, payload allowlist, dedupe key, destination mapping, retention policy, and fallback path
- defined automation trigger rules, evidence requirements, idempotency, retry behavior, routing expectations, and failure boundaries
- explicitly blocked outbound notifications, outgoing webhooks, external workflow dispatch, calendar mutation, autonomous research, deployment/release automation, and automatic replies
- advanced active work to `P6-T3 - Define the first explicitly-defined mutating API workflows`

### Artifacts Created Or Updated

- `phases/phase-6-capabilities/RESEARCH.md`
- `phases/phase-6-capabilities/PLAN.md`
- `phases/phase-6-capabilities/VERIFICATION.md`
- `phases/phase-6-capabilities/SUMMARY.md`
- `STATE.md`
- `SESSION-LOG.md`
- `HANDOFF.md`

### Decisions Made

- approved v1 automation may prepare, capture, queue, log, and surface through the primary channel
- inbound webhooks are allowed only from pre-registered, verified sources with payload allowlists and dedupe behavior
- GitHub webhook deliveries may become local review signals, but may not trigger GitHub actions automatically
- local scheduled jobs remain bounded by P5-T5 and P5-T4
- outbound notifications, outgoing webhooks, workflow dispatch, external service mutation, autonomous research, and automatic replies require later capability records

### Verification Performed

- checked approved automation and webhook workflows are named and bounded
- checked each approved automation has trigger rules, approval mode, evidence requirements, and failure behavior
- checked local preparation, primary-channel surfacing, inbound webhook capture, and external side effects are separated
- checked inbound webhooks require source registration, verification, payload allowlist, dedupe, and destination mapping
- checked disallowed automation categories remain explicit

### Blockers Or Open Questions

- none blocking
- mutating external API calls remain undefined until `P6-T3`

### Recommended Next Action

- run `P6-T3 - Define the first explicitly-defined mutating API workflows`

### Handoff Notes

- continue Phase 6 from `P6-T3`
- preserve P6-T2's automation boundary: local preparation, primary-channel surfacing, and bounded inbound capture are in scope; outbound notifications, outgoing webhooks, external workflow dispatch, external service mutation, autonomous research, and automatic replies are blocked
- P6-T3 should define explicit API mutation records rather than treating automation triggers as API permission

---

## Session: 2026-04-14 p6-t1-github-workflows

- Active Phase: `Phase 6 - Capability Boundary And Explicit Actions`
- Active Task: `P6-T1 - Define the first GitHub workflows`
- Session Status: completed

### Goals For This Session

- complete `P6-T1` by defining approved GitHub actions and evidence requirements
- make project GitHub work explicit and bounded
- preserve Phase 5 writeback, logging, routing, and capability boundaries

### Work Completed

- defined first GitHub capability classes: `github-read`, `github-draft`, `github-workspace-change`, `github-publish`, `github-comment`, `github-status-action`, and `github-admin`
- defined approved v1 workflows for reading/triaging GitHub context, drafting without posting, addressing PR feedback or CI findings locally, publishing scoped branches and draft PRs on explicit request, and posting approved comments or reviews
- defined approval modes for read-only, draft, local workspace, publish, and comment/review paths
- defined evidence requirements for target identity, approval basis, artifacts read, local changes, verification, external results, and rollback/correction paths
- explicitly blocked higher-risk GitHub actions such as merge, repo administration, secrets/webhooks, releases/deployments/packages, CI mutation, and autonomous monitoring
- advanced active work to `P6-T2 - Define the first automation and webhook workflows`

### Artifacts Created Or Updated

- `phases/phase-6-capabilities/RESEARCH.md`
- `phases/phase-6-capabilities/PLAN.md`
- `phases/phase-6-capabilities/VERIFICATION.md`
- `phases/phase-6-capabilities/SUMMARY.md`
- `STATE.md`
- `SESSION-LOG.md`
- `HANDOFF.md`

### Decisions Made

- GitHub read/triage is allowed when Mithun identifies a target or asks for GitHub context
- GitHub drafts are proposals until posted
- local PR/CI fixes may be made from GitHub evidence, but external push/comment actions require the relevant approval mode
- branch publishing and draft PR creation require explicit request or confirmation for the target and scope
- comments and reviews require approval of the final target and body unless Mithun supplies exact text and target
- GitHub merge, admin, CI mutation, release/deployment, and autonomous monitoring remain blocked until later capability records exist

### Verification Performed

- checked approved GitHub workflows are named and bounded
- checked each approved workflow has an approval mode and evidence requirements
- checked read, draft, local-change, publish, and comment/review paths are separated
- checked disallowed GitHub actions are explicit
- checked GitHub workflows preserve P5-T4 writeback rules, P5-T6 logging expectations, and P5-T7 routing by consequence

### Blockers Or Open Questions

- none blocking
- automation and webhook side effects remain undefined until `P6-T2`

### Recommended Next Action

- run `P6-T2 - Define the first automation and webhook workflows`

### Handoff Notes

- continue Phase 6 from `P6-T2`
- preserve P6-T1's GitHub boundary: read, draft, local edit, explicit draft-PR publishing, and approved comments/reviews are in scope; merge, admin, secrets/webhooks, releases/deployments, CI mutation, and autonomous monitoring are blocked
- P6-T2 should separate local/background preparation from external automation triggers and webhook side effects

---

## Session: 2026-04-14 p5-t7-model-reasoning-routing

- Active Phase: `Phase 5 - Companion Runtime And Persistence`
- Active Task: `P5-T7 - Define model and reasoning-effort routing`
- Session Status: completed

### Goals For This Session

- complete `P5-T7` by defining model and reasoning-effort routing
- route routine work, deep reasoning work, and high-risk decisions explicitly
- keep durable behavior model-agnostic and governed by project contracts
- avoid hardcoding unstable provider/model choices as durable policy
- close Phase 5 and prepare Phase 6 capability governance

### Work Completed

- defined routing dimensions: task risk, ambiguity, role mode, capability class, memory mutation, data sensitivity, reversibility, downstream blast radius, verification availability, user request, and cost/latency tradeoff
- defined abstract model tiers: `local-rules`, `economy`, `standard`, `strong`, `frontier`, and `second-pass`
- defined reasoning effort levels: `minimal`, `low`, `medium`, `high`, and `extra-high`
- defined default routing for conversation, capture, classification, ingestion triage, daily sync, reminders, task/plan updates, Active Priorities, project decisions, profile candidates, research synthesis, runtime/admin work, background jobs, audit summaries, self-evolution proposals, and capability execution
- defined escalation rules, verification gates, provider/cost policy, sensitive-context boundaries, role-mode routing, background-job routing, writeback routing, routing log fields, user override rules, failure/fallback behavior, capability boundaries, and self-evolution routing
- closed Phase 5 as completed
- created Phase 6 artifact stubs
- advanced active work to `P6-T1 - Define the first GitHub workflows`

### Artifacts Created Or Updated

- `phases/phase-5-runtime/RESEARCH.md`
- `phases/phase-5-runtime/PLAN.md`
- `phases/phase-5-runtime/VERIFICATION.md`
- `phases/phase-5-runtime/SUMMARY.md`
- `phases/phase-6-capabilities/CONTEXT.md`
- `phases/phase-6-capabilities/RESEARCH.md`
- `phases/phase-6-capabilities/PLAN.md`
- `phases/phase-6-capabilities/UPGRADES.md`
- `phases/phase-6-capabilities/VERIFICATION.md`
- `phases/phase-6-capabilities/SUMMARY.md`
- `threads/runtime-reasoning-and-capability-risk-routing.md`
- `STATE.md`
- `SESSION-LOG.md`
- `HANDOFF.md`

### Decisions Made

- route by consequence, not by role-label or habit
- routine low-risk work may use local rules or low-cost/free models only when verification gates pass
- ambiguous, sensitive, multi-artifact, durable-truth-changing, project-shaping, profile-shaping, runtime-shaping, or capability-adjacent work escalates to stronger reasoning, second-pass review, proposal flow, or Mithun confirmation
- exact provider/model choices are runtime configuration and should be refreshed at implementation time
- model choice never changes memory ownership, truth-first behavior, role-mode unity, writeback rules, confirmation requirements, or capability governance
- routing decisions should be logged when they materially affect durable behavior, sensitive context, escalation, failure, or capability boundaries

### Verification Performed

- checked routine, deep reasoning, and high-risk work have explicit routing expectations
- checked routing is model-agnostic and does not hardcode unstable provider choices
- checked role mode does not override risk or permission boundaries
- checked lower-cost routes require verification gates before durable mutation
- checked sensitive context and provider boundaries are explicit
- checked routing decisions are inspectable
- checked Phase 5 exit gate for runtime design completeness

### Blockers Or Open Questions

- none blocking
- Phase 6 must define explicit capability records before side-effectful actions are allowed

### Recommended Next Action

- run `P6-T1 - Define the first GitHub workflows`

### Handoff Notes

- continue from Phase 6
- preserve the full Phase 5 runtime contract
- P6-T1 should define approved GitHub actions, approval modes, evidence requirements, failure behavior, and boundaries for disallowed GitHub actions

---

## Session: 2026-04-14 p5-t6-logs-traces-inspectability

- Active Phase: `Phase 5 - Companion Runtime And Persistence`
- Active Task: `P5-T6 - Define logs, traces, and inspectability artifacts`
- Session Status: completed

### Goals For This Session

- complete `P5-T6` by defining logs, traces, and inspectability artifacts
- make runtime behavior auditable after sessions, background jobs, writebacks, proposals, reminders, failures, and restarts
- preserve canonical ownership so logs do not become task, project, profile, decision, or transcript memory
- leave model and reasoning-effort routing policy to `P5-T7`

### Work Completed

- defined operational evidence as canonical `log` notes under `05-system/logs/`
- defined traces as structured entries inside log notes, not a new durable note type
- defined optional runtime audit dashboards as `index` notes that own visibility only
- defined trace IDs, run IDs, write IDs, failure IDs, and minimum log-entry fields
- defined session logs, context packet evidence, writeback evidence, proposal/confirmation evidence, background job logs, reminder inspectability, failure and partial-write logs, runtime audit indexes, privacy/noise rules, restart recovery, and Phase 6 evidence boundaries
- reserved routing-evidence fields for `P5-T7` without choosing model or reasoning policy
- advanced the active task to `P5-T7 - Define model and reasoning-effort routing`

### Artifacts Created Or Updated

- `phases/phase-5-runtime/RESEARCH.md`
- `phases/phase-5-runtime/PLAN.md`
- `phases/phase-5-runtime/VERIFICATION.md`
- `phases/phase-5-runtime/SUMMARY.md`
- `STATE.md`
- `SESSION-LOG.md`
- `HANDOFF.md`

### Decisions Made

- operational evidence is owned by `log` notes under `05-system/logs/`
- traces are entries inside logs, not a `trace` note type
- background jobs, reminders, writebacks, proposals, suppressions, and failures must be inspectable through stable IDs and linked evidence
- runtime audit indexes may summarize recent sessions, jobs, failures, proposals, and drift warnings, but they own visibility only
- logs summarize operational basis and link to evidence; they should not store hidden chain-of-thought, full transcript dumps by default, or copied source material
- chat transcripts remain operational evidence, not durable memory truth by default
- restart recovery must use state, handoff, active contracts, latest logs, open proposals, today's daily note, and Active Priorities rather than transcript memory alone

### Verification Performed

- checked operational evidence has a canonical owner
- checked traces do not create a new durable note type
- checked context, writebacks, proposals, jobs, reminders, and failures are inspectable
- checked logs do not become durable truth owners
- checked restart recovery does not depend on chat transcript memory alone
- checked model-routing evidence is prepared without choosing routing policy

### Blockers Or Open Questions

- none blocking
- `P5-T7` must define model and reasoning-effort routing by task risk, ambiguity, role mode, capability class, and downstream blast radius

### Recommended Next Action

- run `P5-T7 - Define model and reasoning-effort routing`

### Handoff Notes

- continue Phase 5 from `P5-T7`
- preserve P5-T6's rule that logs explain runtime behavior but do not own durable truth
- P5-T7 should use the routing-evidence fields created by P5-T6 without letting model choice change memory ownership, role identity, permission boundaries, or confirmation rules

---

## Session: 2026-04-14 p5-t5-recurring-background-jobs

- Active Phase: `Phase 5 - Companion Runtime And Persistence`
- Active Task: `P5-T5 - Define recurring background jobs`
- Session Status: completed

### Goals For This Session

- complete `P5-T5` by defining recurring background jobs and trigger conditions
- keep recurring runtime work explicit and bounded
- avoid turning background jobs into notification infrastructure, hidden autonomy, or side-effectful capability execution
- preserve P5-T4 writeback rules and Phase 4 reminder/noise boundaries

### Work Completed

- defined recurring jobs as local maintenance and candidate-generation loops
- defined allowed job outputs: prepared prompts, daily review signals, task/plan candidates, visibility refreshes, review queue items, proposals, and later operational evidence
- defined v1 jobs: runtime startup check, daily anchor preparation, reminder candidate scan, schedule visibility refresh, active-priorities staleness check, review-after scan, inbox triage scan, weekly review preparation, orphaned proposal scan, and runtime contract drift check
- defined natural review jobs versus background jobs
- defined trigger rules and conservative cadence
- defined write permissions by job
- defined reminder-job rules that prepare candidates without nagging
- defined job state, idempotency, and failure handling
- clarified relationship to `P5-T6` logs/traces and Phase 6 capability records
- advanced the active task to `P5-T6 - Define logs, traces, and inspectability artifacts`

### Artifacts Created Or Updated

- `phases/phase-5-runtime/RESEARCH.md`
- `phases/phase-5-runtime/PLAN.md`
- `phases/phase-5-runtime/VERIFICATION.md`
- `phases/phase-5-runtime/SUMMARY.md`
- `STATE.md`
- `SESSION-LOG.md`
- `HANDOFF.md`

### Decisions Made

- recurring jobs are not notification infrastructure
- jobs may prepare local context, candidates, proposals, and safe visibility updates
- jobs may not send external notifications, contact people or agents, execute side-effectful tools, resolve ambiguity, or change consequential durable truth
- direct job writes are limited to low-risk blank daily/weekly templates, safe visibility refreshes, obvious review reasons, and daily review signals
- reminder scans prepare one to three candidates by default and do not update `Last surfaced` until the reminder is shown
- Phase 6 is still required before external notifications, external calendar read/write, side-effectful tools, outreach, or autonomous research runs

### Verification Performed

- checked recurring jobs are explicit and bounded
- checked jobs are not notification infrastructure
- checked jobs inherit P5-T4 writeback limits
- checked reminder jobs prepare candidates without nagging
- checked Phase 6 side effects remain deferred

### Blockers Or Open Questions

- none blocking
- `P5-T6` must define logs, traces, run IDs, context packet evidence, prompt/candidate inspection, failure records, and audit surfaces

### Recommended Next Action

- run `P5-T6 - Define logs, traces, and inspectability artifacts`

### Handoff Notes

- continue Phase 5 from `P5-T6`
- preserve P5-T5's rule that jobs are local preparation, not hidden action
- P5-T6 should define how to inspect job runs, context packets, candidates, writebacks, proposals, suppressions, and failures after the fact

---

## Session: 2026-04-14 p5-t4-output-persistence-writeback

- Active Phase: `Phase 5 - Companion Runtime And Persistence`
- Active Task: `P5-T4 - Define how outputs are written back into the knowledge system`
- Session Status: completed

### Goals For This Session

- complete `P5-T4` by defining output persistence and writeback rules
- make clear when runtime outputs stay ephemeral, become proposals, or become durable writes
- preserve Phase 2 ownership and update invariants, Phase 3 normalization/provenance rules, Phase 4 operating boundaries, and P5-T3 context-loading rules
- prevent chat responses from becoming hidden durable memory

### Work Completed

- defined the three output paths: ephemeral response, proposal pending confirmation, and durable writeback
- defined output path decision flow
- defined writeback classes for capture, daily, task, plan, project, decision, profile, research, knowledge, index, capability, and log outputs
- defined owner mapping for common runtime outputs
- defined direct-write criteria
- defined proposal-required and confirmation-required cases
- defined evidence and provenance requirements for durable writeback
- defined metadata writeback rules using existing Phase 2 statuses only
- defined daily, task, plan, Active Priorities, Schedule Outlook, profile, decision, project, research, knowledge, and capability writeback rules
- defined user-facing writeback reporting shape
- defined atomicity and partial-failure handling
- advanced the active task to `P5-T5 - Define recurring background jobs`

### Artifacts Created Or Updated

- `phases/phase-5-runtime/RESEARCH.md`
- `phases/phase-5-runtime/PLAN.md`
- `phases/phase-5-runtime/VERIFICATION.md`
- `phases/phase-5-runtime/SUMMARY.md`
- `STATE.md`
- `SESSION-LOG.md`
- `HANDOFF.md`

### Decisions Made

- a chat response is not durable truth
- runtime outputs persist only when they have clear future use, owner, evidence basis, or explicit Mithun request
- direct writeback is allowed only for clear, low-risk, additive/routine writes with loaded context and clear evidence
- consequential changes require confirmation or proposal
- origin note `## Outputs` links are added only after downstream notes actually exist
- indexes and dashboards receive visibility updates only; they do not own truth
- capability writeback can record proposals or records, but Phase 5 does not approve side-effectful execution

### Verification Performed

- checked outputs have explicit persistence paths
- checked durable writeback uses canonical owners
- checked direct writeback is bounded
- checked consequential changes require confirmation or proposal
- checked evidence and provenance survive writeback

### Blockers Or Open Questions

- none blocking
- `P5-T5` must define recurring background jobs and trigger conditions without introducing unapproved side effects or noisy reminder behavior

### Recommended Next Action

- run `P5-T5 - Define recurring background jobs`

### Handoff Notes

- continue Phase 5 from `P5-T5`
- preserve P5-T4's three-path output rule: ephemeral, proposal, durable writeback
- recurring jobs should produce inspectable candidates, prompts, proposals, or safe writes only within the existing writeback rules

---

## Session: 2026-04-14 p5-t3-active-context-loading

- Active Phase: `Phase 5 - Companion Runtime And Persistence`
- Active Task: `P5-T3 - Define how the runtime loads active context`
- Session Status: completed

### Goals For This Session

- complete `P5-T3` by defining active-context loading rules
- make recent notes, priorities, plans, reminders, and relevant durable context recoverable predictably
- prevent chat transcript history, broad vault dumps, or semantic search from becoming the durable source of truth
- preserve P5-T1 primary channel and P5-T2 one-companion behavior contract

### Work Completed

- defined active context loading as a bounded context packet
- defined context packet fields: request, session, runtime contract, operating context, owners, evidence, and omissions
- defined the compact always-available runtime contract
- defined session anchors: current date/timezone, today's daily note, Active Priorities, current weekly review, Schedule Outlook, and later runtime/session logs once P5-T6 defines them
- defined request-class-specific minimum context for general conversation, capture, daily sync, reviews, reminders, task/plan updates, project decisions, profile questions, research, and runtime/admin questions
- defined operating-context loading order from daily note and Active Priorities through linked tasks, plans, projects, and decisions
- defined bounded link expansion rules
- defined recency, priority, confidence, and review-date filters
- defined reminder, profile, project/decision, and research/knowledge context loading rules
- defined session continuity rules that keep durable recovery in markdown artifacts rather than chat transcripts
- defined context budget rules and missing/conflicting-context handling
- advanced the active task to `P5-T4 - Define how outputs are written back into the knowledge system`

### Artifacts Created Or Updated

- `phases/phase-5-runtime/RESEARCH.md`
- `phases/phase-5-runtime/PLAN.md`
- `phases/phase-5-runtime/VERIFICATION.md`
- `phases/phase-5-runtime/SUMMARY.md`
- `STATE.md`
- `SESSION-LOG.md`
- `HANDOFF.md`

### Decisions Made

- context loading follows ownership and current relevance, not broad semantic similarity alone
- the runtime starts narrow and expands through explicit links, metadata, owning artifacts, and evidence links
- chat transcript history can help within one session but is not durable memory
- Active Priorities and Schedule Outlook are visibility surfaces, not truth owners
- tasks, plans, projects, decisions, profile notes, research, captures, and sources own durable truth depending on the subject
- missing or conflicting context should be surfaced when it affects confidence or durable mutation

### Verification Performed

- checked active context has a bounded loading order
- checked session anchors recover current work predictably
- checked loading follows Phase 2 through Phase 4 ownership boundaries
- checked chat history is not treated as durable memory
- checked request classes define minimum context instead of loading the whole vault

### Blockers Or Open Questions

- none blocking
- `P5-T4` must define how runtime outputs are written back into canonical markdown artifacts without violating ownership, confirmation, provenance, or normalization rules

### Recommended Next Action

- run `P5-T4 - Define how outputs are written back into the knowledge system`

### Handoff Notes

- continue Phase 5 from `P5-T4`
- preserve the P5-T3 context packet model
- output writeback should use the loaded owner and evidence context, but must still define its own persistence, confirmation, and artifact-update rules

---

## Session: 2026-04-14 p5-t2-companion-behavior-contract

- Active Phase: `Phase 5 - Companion Runtime And Persistence`
- Active Task: `P5-T2 - Define the companion behavior contract`
- Session Status: completed

### Goals For This Session

- complete `P5-T2` by defining the companion behavior contract
- preserve one companion identity across cofounder, coach, assistant, and friend modes
- define shared memory context, stable truth-first behavior, role-mode switching, and permission consistency
- keep role modes from creating separate bots, personas, memories, durable note types, or permission models

### Work Completed

- defined cofounder, coach, assistant, and friend as task lenses inside one companion
- defined the core contract: one shared markdown memory system, active-priorities model, truth-first standard, permission boundary, provenance standard, confirmation rule set, primary channel, and later model-routing policy
- defined functional emphasis, expected behavior, and prohibited behavior for each mode
- defined lightweight mode selection from explicit request, task context, and active artifact context
- defined mode switching rules that change response emphasis without resetting memory or permissions
- defined shared memory and canonical artifact ownership rules for outputs from any mode
- defined truth-first behavior across modes
- defined permission consistency: permissions remain capability-based, not role-based
- defined preference and profile handling through observed signal, inferred candidate, repeated evidence or explicit confirmation, and stable profile update
- defined role-mode persistence boundaries and multi-model boundaries
- added verification scenarios for role-mode behavior
- advanced the active task to `P5-T3 - Define how the runtime loads active context`

### Artifacts Created Or Updated

- `phases/phase-5-runtime/RESEARCH.md`
- `phases/phase-5-runtime/PLAN.md`
- `phases/phase-5-runtime/VERIFICATION.md`
- `phases/phase-5-runtime/SUMMARY.md`
- `STATE.md`
- `SESSION-LOG.md`
- `HANDOFF.md`

### Decisions Made

- role modes are task lenses, not separate identities
- role mode changes functional emphasis, not memory context, truth standard, permission boundary, or durable ownership
- cofounder mode handles strategy and project tradeoffs but cannot rewrite durable project truth without decision discipline
- coach mode handles accountability and repeated friction but cannot infer stable profile truth from one signal
- assistant mode handles execution and organization but cannot silently perform side-effectful actions
- friend mode handles personal continuity but remains direct and truth-first
- model routing remains owned by `P5-T7`; model changes cannot change the companion behavior contract

### Verification Performed

- checked role modes preserve one companion identity
- checked role modes share the same canonical memory and artifact ownership rules
- checked truth-first behavior remains stable across modes
- checked permission boundaries are role-independent and still capability-based
- checked profile and preference updates remain governed by evidence or confirmation

### Blockers Or Open Questions

- none blocking
- `P5-T3` must define how the runtime loads active context predictably without overloading prompts or losing current work

### Recommended Next Action

- run `P5-T3 - Define how the runtime loads active context`

### Handoff Notes

- continue Phase 5 from `P5-T3`
- preserve the P5-T1 primary channel: private VPS-hosted browser chat
- preserve the P5-T2 behavior contract: role modes are task lenses inside one companion
- context loading must respect canonical artifact ownership and not rely on chat transcript memory as durable truth

---

## Session: 2026-04-14 p5-t1-first-interaction-surface

- Active Phase: `Phase 5 - Companion Runtime And Persistence`
- Active Task: `P5-T1 - Define the first interaction surface`
- Session Status: completed

### Goals For This Session

- complete `P5-T1` by defining the first runtime surface
- choose one primary Mithun-to-companion operating path
- preserve Phase 2 markdown ownership, Phase 3 ingestion/normalization boundaries, and Phase 4 operating contracts
- keep side-effectful channels and external notifications deferred to Phase 6 capability records
- keep model and reasoning-effort routing open for `P5-T7`

### Work Completed

- selected a private VPS-hosted browser chat as the first interaction surface
- defined the v1 primary operating path as `Mithun -> private VPS chat surface -> Codex Brain runtime -> markdown artifacts -> response in the same chat surface`
- defined what the browser chat owns: inbound messages, companion responses, explicit requests, surfaced reminder prompts, short-lived conversational state, and artifact links
- defined what the browser chat does not own: durable memory truth, task state, project truth, profile facts, decisions, schedule truth, reminder records, capability approvals, or model routing policy
- defined the default interaction loop from inbound message through coarse intent classification, context loading, response, durable write/proposal, and operational evidence
- defined the first supported interaction intents: general conversation, capture, start-of-day sync, end-of-day review, priority review, reminder review, task or plan update, decision support, and runtime/admin question
- clarified that P4-T6 reminders surface through the private VPS browser chat during explicit requests or natural review moments
- recorded non-primary surfaces and anti-patterns
- advanced the active task to `P5-T2 - Define the companion behavior contract`

### Artifacts Created Or Updated

- `phases/phase-5-runtime/RESEARCH.md`
- `phases/phase-5-runtime/PLAN.md`
- `phases/phase-5-runtime/VERIFICATION.md`
- `phases/phase-5-runtime/SUMMARY.md`
- `STATE.md`
- `SESSION-LOG.md`
- `HANDOFF.md`

### Decisions Made

- the v1 primary channel is a private VPS-hosted browser chat
- Obsidian is not the primary interaction surface, though it remains the source of truth for durable memory
- chat transcripts are operational evidence, not durable memory truth by default
- external channels such as email, SMS, chat bots, external calendar, OS notifications, and voice are not v1 primary surfaces
- reminders should surface in the browser chat only when Mithun asks, during natural review moments, or when the current conversation touches a relevant artifact
- exact context loading, writeback, background jobs, logs/traces, and model routing remain owned by later Phase 5 tasks

### Verification Performed

- checked `P5-T1` has one primary operating path
- checked the channel does not replace markdown/Obsidian as durable truth
- checked side-effectful notification channels remain deferred
- checked the design leaves `P5-T3` through `P5-T7` boundaries intact

### Blockers Or Open Questions

- none blocking
- `P5-T2` must define the companion behavior contract so role modes preserve one identity, shared memory context, truth-first behavior, and stable permissions

### Recommended Next Action

- run `P5-T2 - Define the companion behavior contract`

### Handoff Notes

- start from `phases/phase-5-runtime/RESEARCH.md`, then continue into `P5-T2`
- treat the private VPS browser chat as the primary channel for Phase 5 design
- do not make chat history the durable memory source of truth
- keep reminders inside the primary channel unless Phase 6 capability records approve an external channel

---

## Session: 2026-04-13 p4-t6-reminder-follow-up-boundaries

- Active Phase: `Phase 4 - Daily Sync, Planning, And Priority`
- Active Task: `P4-T6 - Define reminder and follow-up behavior in the primary channel`
- Session Status: completed

### Goals For This Session

- complete `P4-T6` by defining reminder and follow-up behavior
- preserve Phase 2 note ownership, metadata, relationship, and update invariants
- preserve Phase 3 normalization and evidence-link rules
- keep reminders accountable to local markdown artifacts
- avoid implementing notifications, external calendar reminders, or autonomous side effects
- close Phase 4 and create Phase 5 artifact stubs

### Work Completed

- defined reminders as governed primary-channel prompts over markdown artifacts
- defined reminder boundaries and non-goals
- defined reminder candidate sources across tasks, daily notes, weekly reviews, active priorities, Schedule Outlook, projects, and explicit Mithun requests
- defined task `## Reminder` body fields
- defined reminder types: check-in, follow-up, deadline, blocker, carry-forward, preference-review, and project-feedback
- defined primary-channel surfacing behavior, noise controls, snooze/dismiss/escalate rules, follow-up rules, update cadence, confirmation rules, and preference-learning boundaries
- clarified Phase 5 and Phase 6 responsibilities for runtime delivery and side-effectful reminder capabilities
- marked `P4-T6` complete
- passed the Phase 4 exit gate
- created Phase 5 artifact stubs and advanced the active task to `P5-T1 - Define the first interaction surface`

### Artifacts Created Or Updated

- `phases/phase-4-daily-sync/RESEARCH.md`
- `phases/phase-4-daily-sync/PLAN.md`
- `phases/phase-4-daily-sync/VERIFICATION.md`
- `phases/phase-4-daily-sync/SUMMARY.md`
- `phases/phase-5-runtime/CONTEXT.md`
- `phases/phase-5-runtime/RESEARCH.md`
- `phases/phase-5-runtime/PLAN.md`
- `phases/phase-5-runtime/UPGRADES.md`
- `phases/phase-5-runtime/VERIFICATION.md`
- `phases/phase-5-runtime/SUMMARY.md`
- `STATE.md`
- `SESSION-LOG.md`
- `HANDOFF.md`

### Decisions Made

- reminders use existing `task`, `daily`, `plan`, `project`, `index`, `decision`, and `profile` note types only
- no `reminder` note type or reminder folder is added
- reminder behavior is primary-channel review behavior, not notification infrastructure
- reminders should surface one to three relevant items by default
- reminder outcomes update owning notes
- recurring or high-frequency reminder preferences require confirmation before becoming stable profile truth
- runtime delivery belongs to Phase 5
- side-effectful reminder delivery belongs to Phase 6 capability records

### Verification Performed

- checked no new canonical note type, folder family, frontmatter status, notification service, external calendar reminder, background polling job, OS alarm, or autonomous outreach was introduced
- checked reminder behavior preserves Phase 2 ownership and Phase 3 normalization boundaries
- checked reminder behavior uses P4-T1 through P4-T5 operating contracts
- checked Phase 4 exit gate passes
- checked Phase 5 stubs exist

### Blockers Or Open Questions

- none blocking
- Phase 5 must define the first interaction surface, runtime persistence, context loading, writeback, recurring background jobs, logs/traces, and model routing
- Phase 6 must define capability records before side-effectful reminders or external notifications become operational

### Recommended Next Action

- run `P5-T1 - Define the first interaction surface`

### Handoff Notes

- start Phase 5 from `phases/phase-5-runtime/CONTEXT.md` and `phases/phase-5-runtime/PLAN.md`
- use Phase 4 `RESEARCH.md` as the operating-layer contract
- do not add side-effectful reminder delivery before capability records exist
- keep model routing explicit and model-agnostic until `P5-T7`

---

## Session: 2026-04-13 p4-t5-internal-calendar-like-planning

- Active Phase: `Phase 4 - Daily Sync, Planning, And Priority`
- Active Task: `P4-T5 - Define internal calendar-like planning artifacts`
- Session Status: completed

### Goals For This Session

- complete `P4-T5` by defining local schedule-awareness artifacts
- preserve `R9`: v1 calendar support is internal planning and artifact management, not external calendar integration
- use existing Phase 2 note types only
- preserve Phase 3 evidence and normalization boundaries
- keep reminder delivery out of scope for `P4-T6`

### Work Completed

- defined internal schedule awareness as linked markdown planning, not a calendar subsystem
- defined non-goals: no external calendar read/write, event import, invite creation, attendee management, event reminders, calendar note type, calendar folder, or hidden scheduling automation
- defined artifact layers for day schedule, week/plan schedule, date-bound work, and schedule outlook
- defined optional Schedule Outlook index at `05-system/indexes/Schedule Outlook.md`
- defined daily schedule notes, plan schedule context, date-bound task fields, and project schedule context
- defined schedule update cadence for start-of-day sync, during-day changes, end-of-day review, and weekly review
- defined schedule conflict and risk rules
- clarified relationship to active priorities and reminder behavior
- advanced the active task to `P4-T6 - Define reminder and follow-up behavior in the primary channel`

### Artifacts Created Or Updated

- `phases/phase-4-daily-sync/RESEARCH.md`
- `phases/phase-4-daily-sync/PLAN.md`
- `phases/phase-4-daily-sync/VERIFICATION.md`
- `phases/phase-4-daily-sync/SUMMARY.md`
- `STATE.md`
- `SESSION-LOG.md`
- `HANDOFF.md`

### Decisions Made

- internal schedule awareness uses existing `daily`, `plan`, `task`, `project`, `index`, and `decision` note types only
- no `calendar` note type is added
- no calendar-specific folder is added
- Schedule Outlook is an optional `index`, not a source of truth
- daily notes own today-level manual schedule context
- plans own week and project schedule structure
- tasks own date-bound action details
- projects own durable schedule truth
- reminder delivery remains for `P4-T6`

### Verification Performed

- checked the schedule model against `R9`
- checked no new canonical note type, folder family, frontmatter status, or external calendar integration was introduced
- checked Schedule Outlook links outward and does not own commitments, deadlines, milestones, or follow-ups
- checked schedule fields stay body-level in tasks and plans for v1

### Blockers Or Open Questions

- none blocking
- reminder and follow-up boundaries remain open for `P4-T6`

### Recommended Next Action

- run `P4-T6 - Define reminder and follow-up behavior in the primary channel`

### Handoff Notes

- start `P4-T6` from `phases/phase-4-daily-sync/RESEARCH.md`
- use `P4-T1` through `P4-T5` as operating contracts
- reminder behavior should use local markdown schedule and task data, but must not imply external calendar or notification integration unless later capability records approve it

---

## Session: 2026-04-13 p4-t4-task-plan-state-transitions

- Active Phase: `Phase 4 - Daily Sync, Planning, And Priority`
- Active Task: `P4-T4 - Define task and plan state transitions`
- Session Status: completed

### Goals For This Session

- complete `P4-T4` by defining task and plan state transitions
- preserve Phase 2 frontmatter lifecycle statuses
- define execution movement in owning task and plan notes
- preserve daily, weekly, and active-priorities ownership boundaries
- keep v1 calendar support internal and out of this transition contract

### Work Completed

- defined metadata boundary: execution state lives in task and plan note bodies, not new YAML statuses
- defined task execution states: `proposed`, `active`, `waiting`, `blocked`, `deferred`, `done`, `cancelled`, and `superseded`
- defined plan execution states: `proposed`, `active`, `paused`, `blocked`, `deferred`, `completed`, `cancelled`, and `superseded`
- defined recommended `## State` and `## State History` sections for tasks and plans
- defined transition events: create, promote, pause, wait, block, defer, carry-forward, split, merge, complete, cancel, supersede, and reopen
- defined create, promote, defer, block/wait, carry-forward, close, reopen, and confirmation rules
- advanced the active task to `P4-T5 - Define internal calendar-like planning artifacts`

### Artifacts Created Or Updated

- `phases/phase-4-daily-sync/RESEARCH.md`
- `phases/phase-4-daily-sync/PLAN.md`
- `phases/phase-4-daily-sync/VERIFICATION.md`
- `phases/phase-4-daily-sync/SUMMARY.md`
- `STATE.md`
- `SESSION-LOG.md`
- `HANDOFF.md`

### Decisions Made

- do not introduce new frontmatter statuses such as `done`, `blocked`, or `deferred`
- task and plan execution state is recorded in the body under `## State`
- existing Phase 2 frontmatter statuses remain the lifecycle filter
- daily notes, weekly reviews, and active priorities can trigger transitions, but owning task and plan notes record the actual state change
- completed or cancelled work is preserved through `archived`, `stable`, or `superseded`; it is not deleted
- consequential cancellation, indefinite deferral, project-direction change, inferred-preference transition, or capability/runtime/self-evolution transition requires Mithun confirmation

### Verification Performed

- checked the transition model against Phase 2 task and plan ownership rules
- checked the transition model against Phase 2 metadata and update invariants
- checked the transition model against Phase 3 normalization and evidence-link rules
- checked no new canonical note type, frontmatter status, folder family, or external calendar integration was introduced
- checked daily, weekly, and active-priority surfaces remain visibility and trigger layers rather than owners of task or plan state

### Blockers Or Open Questions

- none blocking
- internal calendar-like planning artifacts remain open for `P4-T5`
- reminder and follow-up boundaries remain open for `P4-T6`

### Recommended Next Action

- run `P4-T5 - Define internal calendar-like planning artifacts`

### Handoff Notes

- start `P4-T5` from `phases/phase-4-daily-sync/RESEARCH.md`
- use `P4-T1` through `P4-T4` as operating contracts
- internal calendar-like planning should stay local to markdown artifacts and must not imply external calendar integration

---

## Session: 2026-04-13 p4-t3-active-priorities-surface

- Active Phase: `Phase 4 - Daily Sync, Planning, And Priority`
- Active Task: `P4-T3 - Define the active priorities surface`
- Session Status: completed

### Goals For This Session

- complete `P4-T3` by defining the active priorities surface
- use the `P4-T1` daily-note contract and `P4-T2` weekly-review contract as inputs
- preserve Phase 2 canonical note types, metadata, relationships, and update invariants
- preserve Phase 3 normalization and evidence-link rules
- avoid creating a new `priority` note type or duplicate task/project ownership

### Work Completed

- defined active priorities purpose and ownership boundary
- decided active priorities uses the existing `index` note type
- defined active priorities path and filename convention: `05-system/indexes/Active Priorities.md`
- defined active priorities frontmatter using existing Phase 2 fields and statuses
- defined the body template for last reviewed context, now, next, this week, waiting/blocked, watchlist, proposed priority changes, and review links
- defined update cadence for daily sync, during-day changes, end-of-day review, and weekly review
- defined priority selection, priority change, relationship, and anti-pattern rules
- advanced the active task to `P4-T4 - Define task and plan state transitions`

### Artifacts Created Or Updated

- `phases/phase-4-daily-sync/RESEARCH.md`
- `phases/phase-4-daily-sync/PLAN.md`
- `phases/phase-4-daily-sync/VERIFICATION.md`
- `phases/phase-4-daily-sync/SUMMARY.md`
- `STATE.md`
- `SESSION-LOG.md`
- `HANDOFF.md`

### Decisions Made

- active priorities is an `index` note, not a new `priority` note type
- active priorities uses `05-system/indexes/Active Priorities.md`
- active priorities begins and remains `status: active` while it is the live dashboard
- active priorities uses `recency: current` and should have `review_after`
- `Now` should contain one to three active priorities by default
- the dashboard owns visibility and attention order only
- task state stays in task notes, plan sequence stays in plan notes, project truth stays in project notes, and durable rationale stays in decision notes
- priority changes that imply consequential deferral, cancellation, inferred preference, project intent, capability boundary, or self-evolution behavior require owning-note updates or Mithun confirmation

### Verification Performed

- checked the active priorities structure against Phase 2 index-note ownership, metadata, relationship, and update rules
- checked the active priorities structure against Phase 3 normalization and evidence-link rules
- checked no new canonical note type, status, folder family, or external calendar integration was introduced
- checked the active priorities surface does not duplicate task, plan, project, daily-note, weekly-review, profile, or decision ownership

### Blockers Or Open Questions

- none blocking
- task and plan state transitions remain open for `P4-T4`
- internal calendar-like artifacts and reminder boundaries remain open for later Phase 4 tasks

### Recommended Next Action

- run `P4-T4 - Define task and plan state transitions`

### Handoff Notes

- start `P4-T4` from `phases/phase-4-daily-sync/RESEARCH.md`
- use `P4-T1` as the daily-note contract, `P4-T2` as the weekly-review contract, and `P4-T3` as the active-priorities contract
- state transitions should update owning task and plan notes, not only daily, weekly, or dashboard surfaces
- keep v1 calendar support internal

---

## Session: 2026-04-13 p4-t2-weekly-review-structure

- Active Phase: `Phase 4 - Daily Sync, Planning, And Priority`
- Active Task: `P4-T2 - Define the weekly review or synthesis artifact`
- Session Status: completed

### Goals For This Session

- complete `P4-T2` by defining the weekly review structure
- use the `P4-T1` daily-note contract as the input surface
- preserve Phase 2 canonical note types, metadata, relationships, and update invariants
- preserve Phase 3 normalization and evidence-link rules
- avoid creating a new `weekly` note type or external calendar integration

### Work Completed

- defined weekly review purpose and ownership boundary
- decided weekly review uses the existing `plan` note type
- defined weekly review path and filename convention: `04-operating/plans/YYYY-Www Weekly Review.md`
- defined weekly review frontmatter using existing Phase 2 fields and statuses
- defined the body template for review window, week snapshot, priority review, daily-note signals, normalization queue, decisions needed, knowledge/research outputs, next-week setup, and outputs
- defined the weekly review cadence: gather inputs, review work, review signals, normalize outputs, and set next week
- defined promotion, normalization, carry-forward, and anti-pattern rules
- advanced the active task to `P4-T3 - Define the active priorities surface`

### Artifacts Created Or Updated

- `phases/phase-4-daily-sync/RESEARCH.md`
- `phases/phase-4-daily-sync/PLAN.md`
- `phases/phase-4-daily-sync/VERIFICATION.md`
- `phases/phase-4-daily-sync/SUMMARY.md`
- `STATE.md`
- `SESSION-LOG.md`
- `HANDOFF.md`

### Decisions Made

- weekly review is a `plan` note, not a new `weekly` note type
- weekly reviews use `04-operating/plans/YYYY-Www Weekly Review.md`
- weekly reviews begin as `status: active` and may become `status: stable` after outputs are moved to owning notes
- weekly reviews remain `recency: time-bound`
- weekly reviews summarize daily notes but do not replace them
- durable outputs from weekly review must move to canonical owners with evidence links
- weekly review can propose next-week priorities, but the persistent active-priorities surface remains for `P4-T3`
- weekly review can propose task and plan state changes, but transition rules remain for `P4-T4`
- weekly review can record internal schedule-like constraints, but detailed internal calendar-like planning remains for `P4-T5`

### Verification Performed

- checked the weekly review structure against Phase 2 plan-note ownership, metadata, relationship, and update rules
- checked the weekly review structure against Phase 3 normalization and evidence-link rules
- checked no new canonical note type, status, folder family, or external calendar integration was introduced
- checked weekly review captures pre-Phase-4 feedback, friction, preference, intent-style, and evaluator signals as review candidates rather than durable truth

### Blockers Or Open Questions

- none blocking
- active priorities surface remains open for `P4-T3`
- task/plan transitions, internal calendar-like artifacts, and reminder boundaries remain open for later Phase 4 tasks

### Recommended Next Action

- run `P4-T3 - Define the active priorities surface`

### Handoff Notes

- start `P4-T3` from `phases/phase-4-daily-sync/RESEARCH.md`
- use `P4-T1` as the daily-note contract and `P4-T2` as the weekly-review contract
- active priorities should stay visible without duplicating task, plan, project, or weekly review ownership
- keep v1 calendar support internal

---

## Session: 2026-04-13 p4-t1-daily-note-structure

- Active Phase: `Phase 4 - Daily Sync, Planning, And Priority`
- Active Task: `P4-T1 - Define the daily-note structure`
- Session Status: completed

### Goals For This Session

- resume from `HANDOFF.md`
- complete `P4-T1` by defining the daily-note structure
- preserve Phase 2 note ownership, metadata, relationship, and update invariants
- preserve Phase 3 ingestion, source-link, and normalization boundaries
- keep Phase 4 calendar support internal and leave external calendar integration out of scope

### Work Completed

- recorded daily note purpose and ownership boundary
- defined daily note path and filename convention: `04-operating/daily/YYYY-MM-DD.md`
- defined daily note frontmatter using existing Phase 2 fields and statuses
- defined the body template for day context, top priorities, schedule notes, active work, open loops, captures/sources, review signals, proposed durable changes, work log, and end-of-day review
- defined start-of-day, during-day, and end-of-day sync cadence
- defined promotion, normalization, carry-forward, and anti-pattern rules
- captured feedback, friction, preference candidates, `/intent`-style ideas, and evaluator inputs as daily review signals rather than durable truth
- advanced the active task to `P4-T2 - Define the weekly review or synthesis artifact`

### Artifacts Created Or Updated

- `phases/phase-4-daily-sync/RESEARCH.md`
- `phases/phase-4-daily-sync/PLAN.md`
- `phases/phase-4-daily-sync/VERIFICATION.md`
- `phases/phase-4-daily-sync/SUMMARY.md`
- `STATE.md`
- `SESSION-LOG.md`
- `HANDOFF.md`

### Decisions Made

- daily notes are day-level operating surfaces, not permanent homes for durable facts
- daily notes use `04-operating/daily/YYYY-MM-DD.md`
- daily notes begin as `status: active` and may become `status: stable` after daily close review
- daily notes remain `recency: time-bound`
- same-day open loops can live in daily notes, but cross-day actions become task notes
- durable project truth, stable profile facts, decisions, research conclusions, and synthesis must move to their canonical owners
- internal schedule notes are manual planning context only and do not imply external calendar integration
- project feedback, friction, preference candidates, intent-style ideas, and evaluator inputs stay as review signals until normalized

### Verification Performed

- checked the daily-note structure against Phase 2 note types, folder conventions, metadata, relationships, and update invariants
- checked the daily-note structure against Phase 3 ingestion, source-link, and normalization contracts
- checked no new canonical note type, status, folder family, or external calendar integration was introduced
- checked daily notes can surface pre-Phase-4 alignment signals without silently mutating project, profile, runtime, or capability truth

### Blockers Or Open Questions

- none blocking
- weekly review structure remains open for `P4-T2`
- active priorities, task/plan transitions, internal calendar-like artifacts, and reminder boundaries remain open for later Phase 4 tasks

### Recommended Next Action

- run `P4-T2 - Define the weekly review or synthesis artifact`

### Handoff Notes

- start `P4-T2` from `phases/phase-4-daily-sync/RESEARCH.md`
- use the `P4-T1 - Daily-Note Structure` section as the daily-note contract
- weekly review should summarize and normalize daily-note signals without becoming a second project database
- keep v1 calendar support internal

---

## Session: 2026-04-13 pre-phase-4-alignment

- Active Phase: `Phase 4 - Daily Sync, Planning, And Priority`
- Active Task: `P4-T1 - Define the daily-note structure`
- Session Status: completed

### Goals For This Session

- capture Mithun's pre-Phase-4 ideas before starting `P4-T1`
- stress test those ideas against the current intent, requirements, Phase 2 memory contract, and Phase 3 ingestion/normalization contract
- record the alignment checkpoint so it can be referenced later
- update Phase 4 context without expanding Phase 4 into runtime or capability implementation

### Work Completed

- created a referenceable pre-Phase-4 alignment thread
- created a self-evolution and feedback-loop thread
- updated the runtime reasoning and capability-risk routing thread with model-agnostic runtime principles
- updated the personal operating value pilot thread with preference-learning guardrails
- added a backlog item for scoped self-improvement research runs
- updated Phase 4 context to include project feedback, friction signals, profile candidates, `/intent`-style ideas, and evaluator inputs as daily operating signals
- updated Phase 4 summary, `STATE.md`, and `HANDOFF.md`

### Artifacts Created Or Updated

- `threads/pre-phase-4-alignment.md`
- `threads/self-evolution-and-feedback-loop.md`
- `threads/runtime-reasoning-and-capability-risk-routing.md`
- `threads/personal-operating-value-pilot.md`
- `backlog/scoped-self-improvement-research-runs.md`
- `phases/phase-4-daily-sync/CONTEXT.md`
- `phases/phase-4-daily-sync/SUMMARY.md`
- `STATE.md`
- `SESSION-LOG.md`
- `HANDOFF.md`

### Decisions Made

- `/intent` inside Codex Brain should be a workflow, not a new durable note type
- project feedback should route through capture, evaluation, proposal, decision/backlog/upgrade/task, and approved artifact changes
- self-evolution should be visible and proposal-driven, not hidden self-modification
- self-improvement research runs should be scoped to qualified sources such as selected GitHub or X sources, not general web scraping by default
- preference learning should distinguish observed signals, inferred preference candidates, and confirmed preferences
- multiple-model use is acceptable only when durable behavior is governed by contracts, schemas, evidence links, verification checks, and decisions
- free OpenRouter-or-similar models may become the low-risk default later, while explicit frontier escalation remains available when requested or justified
- no new requirement is needed yet; current requirements are sufficient for this alignment

### Verification Performed

- checked the alignment fits existing requirements `R5`, `R12`, `R13`, `R14`, `R16`, `R17`, and `R19`
- checked no new canonical note type was introduced
- checked Phase 4 remains focused on daily sync and does not implement runtime routing or self-improvement research yet
- checked `STATE.md` and `HANDOFF.md` still point to `P4-T1`

### Blockers Or Open Questions

- none blocking
- Phase 5 still needs the actual model-routing policy and current model availability check
- Phase 6 still needs capability records before self-improvement research runs or side-effectful evaluator workflows become operational

### Recommended Next Action

- clear active context, then run `P4-T1 - Define the daily-note structure`

### Handoff Notes

- read `threads/pre-phase-4-alignment.md` before `P4-T1`
- keep Phase 4 daily-note design aware of feedback capture, preference candidates, and evaluator inputs
- do not implement general web scraping, external calendar integration, hidden self-modification, or model-routing behavior during `P4-T1`

---

## Session: 2026-04-13 p3-t6-post-ingestion-normalization

- Active Phase: `Phase 3 - Ingestion And Normalization`
- Active Task: `P3-T6 - Define post-ingestion normalization`
- Session Status: completed

### Goals For This Session

- define post-ingestion cleanup and promotion flow into the Phase 2 knowledge model
- preserve the ingestion, naming, and source-link boundaries from `P3-T1` through `P3-T5`
- close Phase 3 after the first ingestion flows satisfy the memory contract
- create Phase 4 artifact stubs
- advance the active phase to `Phase 4 - Daily Sync, Planning, And Priority`

### Work Completed

- defined post-ingestion normalization as a second step after raw ingestion
- defined normalization goals, triggers, readiness checks, edit classes, and workflow
- defined promotion rules by canonical output type
- defined evidence-link requirements between downstream notes and origin captures/sources
- defined status and metadata updates using existing Phase 2 statuses
- defined inbox review and unclassified inbox processing
- defined split, merge, dedupe, correction, conflict, review cadence, and archive rules
- recorded examples for capture-to-task, source-to-concept/synthesis, and ambiguous profile update flows
- marked `P3-T6` complete and Phase 3 complete
- created Phase 4 artifact stubs
- advanced the active task to `P4-T1 - Define the daily-note structure`

### Artifacts Created Or Updated

- `phases/phase-3-ingestion/RESEARCH.md`
- `phases/phase-3-ingestion/PLAN.md`
- `phases/phase-3-ingestion/CONTEXT.md`
- `phases/phase-3-ingestion/VERIFICATION.md`
- `phases/phase-3-ingestion/SUMMARY.md`
- `phases/phase-4-daily-sync/CONTEXT.md`
- `phases/phase-4-daily-sync/RESEARCH.md`
- `phases/phase-4-daily-sync/PLAN.md`
- `phases/phase-4-daily-sync/UPGRADES.md`
- `phases/phase-4-daily-sync/VERIFICATION.md`
- `phases/phase-4-daily-sync/SUMMARY.md`
- `PROJECT.md`
- `STATE.md`
- `SESSION-LOG.md`
- `HANDOFF.md`

### Decisions Made

- normalization is a second step after ingestion, not part of initial raw capture
- raw `capture` and `source` notes remain recoverable after downstream promotion
- downstream notes must link back to preserved evidence
- origin notes should list outputs only after those outputs exist
- normalization uses existing Phase 2 statuses and does not introduce `normalized`
- not every interesting sentence should be promoted; promotion requires a clear owner and future use
- Phase 4 starts with daily sync artifacts while preserving v1's no-external-calendar boundary

### Verification Performed

- checked `P3-T6` covers cleanup, promotion, split, merge, correction, conflict, review, and archive behavior
- checked normalization preserves Phase 2 note types, metadata, relationships, and update invariants
- checked Phase 3 verification now passes the exit gate
- checked Phase 3 summary and plan are marked complete
- checked Phase 4 artifact stubs exist
- checked `STATE.md` and `HANDOFF.md` now point to `P4-T1`

### Blockers Or Open Questions

- none blocking
- Phase 4 must define daily sync, weekly review, active priorities, task/plan state transitions, internal calendar-like planning, and reminder/follow-up behavior

### Recommended Next Action

- run `P4-T1` to define the daily-note structure

### Handoff Notes

- start from `HANDOFF.md`, `STATE.md`, `phases/phase-3-ingestion/SUMMARY.md`, `phases/phase-4-daily-sync/CONTEXT.md`, and `phases/phase-4-daily-sync/PLAN.md`
- use Phase 2 and Phase 3 research as detailed contract references when daily sync touches durable memory or ingested evidence
- keep v1 calendar support internal during Phase 4

---

## Session: 2026-04-13 p3-t5-naming-source-links

- Active Phase: `Phase 3 - Ingestion And Normalization`
- Active Task: `P3-T5 - Define naming and source-link conventions`
- Session Status: completed

### Goals For This Session

- define shared naming conventions for ingested notes
- define source-link conventions that preserve provenance consistently
- preserve the ingestion boundaries from `P3-T1` through `P3-T4`
- continue intent-level task summaries
- update Phase 3 artifacts and continuity files

### Work Completed

- defined ingested note filenames as stable, human-readable Obsidian link targets
- defined filename normalization rules for safe, readable markdown paths
- defined filename shapes for direct text captures, markdown-file imports, supported web URL sources, YouTube sources, X sources, and inbox review items
- defined collision handling that checks `source_ref`, avoids overwrites, and routes merge ambiguity to review
- defined `source_ref` usage by ingestion path
- defined downstream evidence-link rules that prefer internal capture/source note links over external URLs alone
- added the `P3-T5` intent-level summary
- advanced the active task to `P3-T6 - Define post-ingestion normalization`

### Artifacts Created Or Updated

- `phases/phase-3-ingestion/RESEARCH.md`
- `phases/phase-3-ingestion/PLAN.md`
- `phases/phase-3-ingestion/CONTEXT.md`
- `phases/phase-3-ingestion/VERIFICATION.md`
- `phases/phase-3-ingestion/SUMMARY.md`
- `STATE.md`
- `SESSION-LOG.md`
- `HANDOFF.md`

### Decisions Made

- filenames are link targets and browsing aids, not hidden metadata containers
- source provenance is preserved through `source_kind`, `source_ref`, body context, and evidence links
- direct captures use date-prefixed capture filenames
- source notes use readable titles, with minimal human disambiguation only when needed
- X notes use post/thread, handle, and date because stable titles are usually unavailable
- downstream notes should link to preserved internal source or capture notes as evidence
- filename collisions should never overwrite existing notes

### Verification Performed

- checked naming rules cover all defined ingestion paths from `P3-T1` through `P3-T4`
- checked conventions preserve Phase 2 metadata and relationship rules
- checked collision handling protects provenance, merge review, and safe edits
- checked no source-specific folders, durable media-specific note types, or relationship metadata layers were introduced
- checked Phase 3 summary includes the `P3-T5` intent-level summary

### Blockers Or Open Questions

- none blocking
- post-ingestion normalization remains open for `P3-T6`

### Recommended Next Action

- run `P3-T6` to define cleanup and promotion flow into the knowledge model

### Handoff Notes

- resume from `HANDOFF.md`, `STATE.md`, `phases/phase-3-ingestion/CONTEXT.md`, `phases/phase-3-ingestion/PLAN.md`, and `phases/phase-3-ingestion/RESEARCH.md`
- preserve the `P3-T5` boundary: names are stable human links, while provenance lives in `source_ref`, body context, and evidence links
- continue adding intent-level summaries at the end of task summaries

---

## Session: 2026-04-13 p3-t4-youtube-transcript-correction

- Active Phase: `Phase 3 - Ingestion And Normalization`
- Active Task: `P3-T5 - Define naming and source-link conventions`
- Session Status: completed

### Goals For This Session

- verify Mithun's correction about Obsidian Web Clipper YouTube transcript support
- update `P3-T4` without changing the active task advancement to `P3-T5`

### Work Completed

- checked the official `obsidianmd/obsidian-clipper` repository
- checked release `1.4.0`, which added YouTube transcript UI in Reader
- checked source files showing dedicated transcript UI wiring and Reader save/copy markdown flows
- corrected `P3-T4` to treat YouTube transcript capture as a first-class Web Clipper Reader capability when transcripts are available
- preserved the review boundary for unavailable, partial, inaccessible, or unreliable transcripts

### Artifacts Created Or Updated

- `phases/phase-3-ingestion/RESEARCH.md`
- `phases/phase-3-ingestion/VERIFICATION.md`
- `phases/phase-3-ingestion/SUMMARY.md`
- `SESSION-LOG.md`
- `HANDOFF.md`

### Decisions Made

- YouTube transcript capture is part of the supported Web Clipper Reader path, not merely a fragile community-template possibility
- "any video" should not be stated as a durable guarantee; support depends on the extension exposing a usable transcript for that video
- non-YouTube videos and YouTube videos without accessible transcripts remain review/failure cases

### Verification Performed

- checked GitHub release notes for `obsidianmd/obsidian-clipper` `1.4.0`
- checked `src/utils/reader-transcript.ts`
- checked Reader source includes markdown copy/save flows around Reader content

### Recommended Next Action

- continue with `P3-T5 - Define naming and source-link conventions`

---

## Session: 2026-04-13 p3-t4-youtube-x-ingestion

- Active Phase: `Phase 3 - Ingestion And Normalization`
- Active Task: `P3-T4 - Define URL-to-markdown ingestion for YouTube and X links`
- Session Status: completed

### Goals For This Session

- define source-specific URL-to-markdown ingestion for YouTube and X links
- preserve the Phase 2 knowledge contract during media-platform ingestion design
- keep YouTube and X complexity out of durable note types
- continue intent-level task summaries
- update Phase 3 artifacts and continuity files

### Work Completed

- reviewed official Obsidian Web Clipper docs and existing YouTube template examples
- defined YouTube and X ingestion as source-specific `source` note routes
- defined YouTube supported URL shapes, metadata requirements, transcript rules, review cases, and failure cases
- defined X/Twitter status URL support, post text requirements, captured scope rules, review cases, and failure cases
- defined active frontmatter and body templates for YouTube and X source notes
- defined source-specific routing rules and failure handling
- recorded examples for normalized YouTube and X markdown source artifacts
- added the `P3-T4` intent-level summary
- advanced the active task to `P3-T5 - Define naming and source-link conventions`

### Artifacts Created Or Updated

- `phases/phase-3-ingestion/RESEARCH.md`
- `phases/phase-3-ingestion/PLAN.md`
- `phases/phase-3-ingestion/CONTEXT.md`
- `phases/phase-3-ingestion/VERIFICATION.md`
- `phases/phase-3-ingestion/SUMMARY.md`
- `STATE.md`
- `SESSION-LOG.md`
- `HANDOFF.md`

### Decisions Made

- YouTube links route to `source` notes with `source_kind: youtube`
- X/Twitter status links route to `source` notes with `source_kind: x`
- both source-specific routes land in `02-sources/`
- YouTube source notes must make transcript status explicit
- X source notes must make captured scope explicit
- media-only evidence is not durable unless represented as text or durable links
- prompt variables may be used for X only as an explicit fallback because of cost, speed, and privacy tradeoffs

### Verification Performed

- checked YouTube and X routes preserve Phase 2 canonical note types and folders
- checked source-specific metadata preserves provenance through `source_ref`
- checked transcript, thread, quote, reply, media, access, and dynamic-rendering uncertainties route to review or failure
- checked no new durable media-specific note types were introduced
- checked Phase 3 summary includes the `P3-T4` intent-level summary

### Blockers Or Open Questions

- none blocking
- naming and source-link conventions remain open for `P3-T5`

### Recommended Next Action

- run `P3-T5` to define naming and source-link conventions

### Handoff Notes

- resume from `HANDOFF.md`, `STATE.md`, `phases/phase-3-ingestion/CONTEXT.md`, `phases/phase-3-ingestion/PLAN.md`, and `phases/phase-3-ingestion/RESEARCH.md`
- preserve the `P3-T4` boundary: YouTube and X are source-specific ingestion paths, not durable media-specific note families
- continue adding intent-level summaries at the end of task summaries

---

## Session: 2026-04-13 p3-t3-supported-web-url-ingestion

- Active Phase: `Phase 3 - Ingestion And Normalization`
- Active Task: `P3-T3 - Define URL-to-markdown ingestion for supported web URLs`
- Session Status: completed

### Goals For This Session

- define supported web URL-to-markdown ingestion
- verify current Obsidian Web Clipper behavior from official sources
- preserve the Phase 2 knowledge contract during web source ingestion design
- add intent-level task summaries per Mithun's request
- update Phase 3 artifacts and continuity files

### Work Completed

- reviewed official Obsidian Web Clipper documentation for capture behavior, templates, variables, highlights, and image handling
- defined the supported web URL ingestion decision: ordinary extractable web pages route through Obsidian Web Clipper into `source` notes
- defined the supported and unsupported URL boundary for generic web URLs
- defined a Codex Brain Web Clipper template shape for active source frontmatter and clipped body content
- defined routing rules for success, inbox review, and failure results
- defined review and failure reasons for poor clipper output, malformed URLs, unsupported source types, login/paywall constraints, and empty content
- deferred YouTube and X links to `P3-T4`
- added intent-level task summaries to the Phase 3 summary
- advanced the active task to `P3-T4 - Define URL-to-markdown ingestion for YouTube and X links`

### Artifacts Created Or Updated

- `phases/phase-3-ingestion/RESEARCH.md`
- `phases/phase-3-ingestion/PLAN.md`
- `phases/phase-3-ingestion/CONTEXT.md`
- `phases/phase-3-ingestion/VERIFICATION.md`
- `phases/phase-3-ingestion/SUMMARY.md`
- `STATE.md`
- `SESSION-LOG.md`
- `HANDOFF.md`

### Decisions Made

- supported web URL ingestion uses Obsidian Web Clipper as the default converter
- successful generic web clips route to `source` notes in `02-sources/`
- supported web clips use `source_kind: web` and preserve original URL provenance in `source_ref`
- selection or highlight clips must be marked as partial captured scope
- questionable clips route to `00-inbox/review/`
- failed or unsupported clips should preserve attempted URL and failure reason without creating misleading durable source notes
- prompt variables and Interpreter output should not be the default source content when ordinary extraction is sufficient

### Verification Performed

- checked supported web URLs route through Obsidian Web Clipper into `type: source`
- checked successful clips land in `02-sources/`
- checked Web Clipper template fields preserve URL provenance and captured scope
- checked review and failure paths prevent bad clips from becoming durable source notes
- checked YouTube and X links are deferred to `P3-T4`
- checked Phase 3 summary includes intent-level task summaries

### Blockers Or Open Questions

- none blocking
- YouTube and X ingestion remains open for `P3-T4`

### Recommended Next Action

- run `P3-T4` to define URL-to-markdown ingestion for YouTube and X links

### Handoff Notes

- resume from `HANDOFF.md`, `STATE.md`, `phases/phase-3-ingestion/CONTEXT.md`, `phases/phase-3-ingestion/PLAN.md`, and `phases/phase-3-ingestion/RESEARCH.md`
- preserve the `P3-T3` boundary: supported web URL ingestion is source preservation, not automatic synthesis or bad-clip acceptance
- continue adding intent-level summaries at the end of task summaries

---

## Session: 2026-04-13 p3-t2-markdown-file-ingestion

- Active Phase: `Phase 3 - Ingestion And Normalization`
- Active Task: `P3-T2 - Define markdown-file ingestion`
- Session Status: completed

### Goals For This Session

- define markdown-file ingestion
- preserve the direct text capture boundary from `P3-T1`
- preserve the Phase 2 knowledge contract during markdown import design
- update Phase 3 artifacts and continuity files

### Work Completed

- defined the markdown-file ingestion decision: imported markdown is classified and normalized before durable placement
- defined capture routing for Mithun-authored markdown, raw markdown drops, exported personal notes, and direct markdown imports
- defined source routing for external markdown documents, converted articles, transcripts, clipped pages, and imported source material
- defined validation rules for `.md` and `.markdown` text files
- defined active Codex Brain frontmatter normalization and upstream frontmatter preservation
- defined inbox review and unclassified inbox fallback rules for cleanup-needed or ambiguous markdown imports
- defined a minimum normalization rule that preserves original markdown content without summarizing, splitting, merging, or promoting during initial ingestion
- verified the markdown-file example against the Phase 2 note type, folder, metadata, relationship, and update contracts
- advanced the active task to `P3-T3 - Define URL-to-markdown ingestion for supported web URLs`

### Artifacts Created Or Updated

- `phases/phase-3-ingestion/RESEARCH.md`
- `phases/phase-3-ingestion/PLAN.md`
- `phases/phase-3-ingestion/CONTEXT.md`
- `phases/phase-3-ingestion/VERIFICATION.md`
- `phases/phase-3-ingestion/SUMMARY.md`
- `STATE.md`
- `SESSION-LOG.md`
- `HANDOFF.md`

### Decisions Made

- markdown files are accepted only as readable `.md` or `.markdown` text files
- Mithun-authored markdown and raw markdown drops route to `capture` in `01-captures/`
- external markdown documents and converted source material route to `source` in `02-sources/`
- imported markdown uses `source_kind: imported-markdown` and preserves the original file path or source description in `source_ref`
- arbitrary upstream frontmatter is not trusted as active Codex Brain schema
- upstream frontmatter should be preserved under `## Imported Frontmatter` when present and not safely adopted

### Verification Performed

- checked markdown-file ingestion accepts `.md` and `.markdown` text files only
- checked capture/source routing matches the Phase 2 canonical type map
- checked imported files keep provenance through `source_ref`
- checked upstream frontmatter preservation avoids schema drift
- checked minimum normalization preserves raw imported content

### Blockers Or Open Questions

- none blocking
- supported web URL ingestion remains open for `P3-T3`

### Recommended Next Action

- run `P3-T3` to define URL-to-markdown ingestion for supported web URLs

### Handoff Notes

- resume from `HANDOFF.md`, `STATE.md`, `phases/phase-3-ingestion/CONTEXT.md`, `phases/phase-3-ingestion/PLAN.md`, and `phases/phase-3-ingestion/RESEARCH.md`
- preserve the `P3-T2` boundary: markdown-file ingestion is import normalization, not blind schema adoption or automatic synthesis

---

## Session: 2026-04-13 p3-t1-direct-text-ingestion

- Active Phase: `Phase 3 - Ingestion And Normalization`
- Active Task: `P3-T1 - Define direct text-to-note ingestion`
- Session Status: completed

### Goals For This Session

- define direct text-to-note ingestion
- preserve the Phase 2 knowledge contract during ingestion design
- update Phase 3 artifacts and continuity files

### Work Completed

- defined the direct text capture decision: pasted or typed text becomes `type: capture` by default
- defined input scope for direct typed text, pasted snippets, speech-to-text output, pasted markdown, and conversation excerpts
- defined exclusions for markdown-file ingestion, URL clipping, source conversion, and automatic downstream promotion
- defined routing rules for durable captures, inbox review, and unclassified inbox
- defined storage convention, filename shape, default frontmatter, inbox frontmatter, and body template
- defined the promotion boundary so downstream tasks, profile facts, decisions, concepts, or synthesis must preserve links to the capture
- verified the direct text example against the Phase 2 note type, folder, metadata, relationship, and update contracts
- advanced the active task to `P3-T2 - Define markdown-file ingestion`

### Artifacts Created Or Updated

- `phases/phase-3-ingestion/RESEARCH.md`
- `phases/phase-3-ingestion/PLAN.md`
- `phases/phase-3-ingestion/CONTEXT.md`
- `phases/phase-3-ingestion/VERIFICATION.md`
- `phases/phase-3-ingestion/SUMMARY.md`
- `STATE.md`
- `SESSION-LOG.md`
- `HANDOFF.md`

### Decisions Made

- direct text ingestion lands in `01-captures/` as `type: capture` by default
- cleanup-needed direct captures go to `00-inbox/review/`
- consequential canonical-type ambiguity goes to `00-inbox/unclassified/` until Mithun confirms placement
- direct text ingestion preserves raw wording and does not silently synthesize or promote meaning
- URL presence inside pasted text does not make the note a `source`; URL conversion remains a later ingestion path

### Verification Performed

- checked direct pasted text routes to `type: capture`
- checked the default destination is `01-captures/`
- checked the metadata shape includes the Phase 2 required fields
- checked the body template preserves original wording
- checked promotion requires downstream links back to the capture

### Blockers Or Open Questions

- none blocking
- markdown-file ingestion remains open for `P3-T2`

### Recommended Next Action

- run `P3-T2` to define markdown-file ingestion

### Handoff Notes

- resume from `HANDOFF.md`, `STATE.md`, `phases/phase-3-ingestion/CONTEXT.md`, `phases/phase-3-ingestion/PLAN.md`, and `phases/phase-3-ingestion/RESEARCH.md`
- preserve the `P3-T1` boundary: direct text is capture-first evidence, not automatic synthesis

---

## Session: 2026-04-13 project-init-phase-context-clear-rule

- Active Phase: `Phase 3 - Ingestion And Normalization`
- Active Task: `P3-T1 - Define direct text-to-note ingestion`
- Session Status: completed

### Goals For This Session

- make clearing context at the end of each phase part of the `/project-init` framework
- update the framework source of truth in `C:\Codex Documentation Home`
- preserve Codex Brain continuity for `P3-T1`

### Work Completed

- updated the `/project-init` roadmap rules to require phase-end preparation for a deliberate context clear
- updated the framework session continuity protocol so phase-boundary handoffs must be complete before context is cleared
- updated the framework task lifecycle with a phase-boundary context-clear rule
- updated the framework handoff template with a context-clear note
- updated Codex Brain's local framework reference, state, session log, and handoff

### Artifacts Created Or Updated

- `C:\Codex Documentation Home\intent-2-project-init.md`
- `C:\Codex Documentation Home\task-lifecycle.md`
- `C:\Codex Documentation Home\templates\roadmap-artifacts\HANDOFF.template.md`
- `docs/foundation/framework-reference.md`
- `STATE.md`
- `SESSION-LOG.md`
- `HANDOFF.md`

### Decisions Made

- every `/project-init` phase boundary should end with a durable handoff packet before active chat context is cleared
- the next phase should start from artifacts, not remembered conversation state
- Codex Brain remains on `P3-T1`; this was a framework/process update, not a phase-task advancement

### Verification Performed

- read back the updated framework `/project-init` rules
- read back the updated task lifecycle phase-boundary rule
- read back the updated handoff template
- checked Codex Brain still points to `P3-T1`

### Blockers Or Open Questions

- none

### Recommended Next Action

- clear active context before starting Phase 3 work, then run `P3-T1`

### Handoff Notes

- resume from `HANDOFF.md`, `STATE.md`, `phases/phase-2-knowledge-model/SUMMARY.md`, `phases/phase-3-ingestion/CONTEXT.md`, and `phases/phase-3-ingestion/PLAN.md`
- the detailed framework rule lives in `C:\Codex Documentation Home\intent-2-project-init.md` and `C:\Codex Documentation Home\task-lifecycle.md`

---

## Session: 2026-04-13 p2-t5-update-invariants

- Active Phase: `Phase 2 - Requirements And Knowledge Model`
- Active Task: `P2-T5 - Define update invariants for long-lived memory`
- Session Status: completed

### Goals For This Session

- define update invariants for provenance, recency, safe edits, merges, correction, conflict handling, normalization, and archival
- close Phase 2 after the knowledge contract is specific enough to support ingestion work
- create Phase 3 artifact stubs
- advance the active phase to `Phase 3 - Ingestion And Normalization`

### Work Completed

- defined core long-lived memory update invariants
- defined safe edit classes and when Mithun confirmation is required
- defined provenance, recency, merge, correction, conflict, normalization, and archival rules
- defined an update workflow and examples for synthesis updates, merges, corrections, and conflicts requiring Mithun
- marked `P2-T5` complete and Phase 2 complete
- created Phase 3 artifact stubs
- advanced the active task to `P3-T1`

### Artifacts Created Or Updated

- `phases/phase-2-knowledge-model/RESEARCH.md`
- `phases/phase-2-knowledge-model/PLAN.md`
- `phases/phase-2-knowledge-model/CONTEXT.md`
- `phases/phase-2-knowledge-model/VERIFICATION.md`
- `phases/phase-2-knowledge-model/SUMMARY.md`
- `phases/phase-3-ingestion/CONTEXT.md`
- `phases/phase-3-ingestion/RESEARCH.md`
- `phases/phase-3-ingestion/PLAN.md`
- `phases/phase-3-ingestion/UPGRADES.md`
- `phases/phase-3-ingestion/VERIFICATION.md`
- `phases/phase-3-ingestion/SUMMARY.md`
- `PROJECT.md`
- `STATE.md`
- `SESSION-LOG.md`
- `HANDOFF.md`

### Decisions Made

- raw evidence should be preserved and not replaced by synthesis
- provenance is required for durable claims that depend on evidence
- recency must be explicit before time-sensitive notes are reused
- conflicts should be represented before resolution
- corrections should preserve audit trail when history matters
- merges must preserve source paths and supersession links
- normalization must not silently change meaning
- archive is preferred over deletion for durable context
- consequential ambiguous classification, merge, correction, archive, or deletion choices should be confirmed with Mithun

### Verification Performed

- checked update invariants cover provenance, recency, safe edits, merges, correction, conflict handling, normalization, and archival
- checked Phase 2 verification now passes all listed checks
- checked Phase 2 summary and plan are marked complete
- checked Phase 3 artifact stubs exist
- checked `STATE.md` and `HANDOFF.md` now point to `P3-T1`

### Blockers Or Open Questions

- none blocking
- Phase 3 must now define ingestion flows without violating the Phase 2 memory contract

### Recommended Next Action

- run `P3-T1` to define direct text-to-note ingestion

### Handoff Notes

- start from `HANDOFF.md`, `STATE.md`, `phases/phase-2-knowledge-model/SUMMARY.md`, `phases/phase-3-ingestion/CONTEXT.md`, and `phases/phase-3-ingestion/PLAN.md`
- use `phases/phase-2-knowledge-model/RESEARCH.md` as the detailed memory-contract reference

---

## Session: 2026-04-13 p2-t4-note-relationship-rules

- Active Phase: `Phase 2 - Requirements And Knowledge Model`
- Active Task: `P2-T4 - Define task, plan, daily-note, and research-note relationships`
- Session Status: completed

### Goals For This Session

- define relationship rules between tasks, plans, daily notes, research notes, and durable knowledge notes
- keep relationship rules separate from metadata and long-lived memory update invariants
- make planning and knowledge artifacts coexist without schema collisions
- advance Phase 2 to `P2-T5`

### Work Completed

- defined relationship principles using ordinary Obsidian body links
- defined standard relationship sections such as `Related`, `Inputs`, `Outputs`, `Open Loops`, `Promoted To`, `Supports`, `Evidence`, `Decisions`, and `Tasks`
- defined relationship direction rules between daily notes, tasks, plans, projects, captures, sources, research notes, decisions, and knowledge notes
- defined note-specific rules for tasks, plans, daily notes, research notes, and durable knowledge notes
- recorded example flows for daily-to-task-to-plan, research-to-synthesis, capture-to-profile, and source-to-concept-to-decision
- marked `P2-T4` complete and advanced the active task to `P2-T5`

### Artifacts Created Or Updated

- `phases/phase-2-knowledge-model/RESEARCH.md`
- `phases/phase-2-knowledge-model/PLAN.md`
- `phases/phase-2-knowledge-model/CONTEXT.md`
- `phases/phase-2-knowledge-model/VERIFICATION.md`
- `phases/phase-2-knowledge-model/SUMMARY.md`
- `STATE.md`
- `SESSION-LOG.md`
- `HANDOFF.md`

### Decisions Made

- relationships should use body links rather than complex graph metadata
- daily notes surface the day but do not own durable tasks, decisions, or knowledge
- plans own execution structure but do not become task databases, research notes, or project truth
- tasks own action state and link back to their origin and context
- research notes own investigations and promote stable outputs to durable knowledge, decision, plan, or task notes
- indexes remain navigation surfaces, not source-of-truth notes

### Verification Performed

- checked relationship rules preserve single ownership for each note type
- checked examples demonstrate planning and knowledge artifacts coexisting cleanly
- checked relationship rules do not duplicate metadata or update-invariant work
- checked `STATE.md` and `HANDOFF.md` now point to `P2-T5`

### Blockers Or Open Questions

- none blocking
- `P2-T5` must define update invariants for long-lived memory

### Recommended Next Action

- run `P2-T5` to define rules for provenance, recency, safe edits, merges, correction, conflict handling, normalization, and archival

### Handoff Notes

- start from the `P2-T4 Task, Plan, Daily-Note, And Research-Note Relationships` section in `phases/phase-2-knowledge-model/RESEARCH.md`
- keep `P2-T5` focused on safe update behavior for long-lived memory

---

## Session: 2026-04-13 p2-t3-metadata-conventions

- Active Phase: `Phase 2 - Requirements And Knowledge Model`
- Active Task: `P2-T3 - Define metadata conventions`
- Session Status: completed

### Goals For This Session

- define required metadata fields for status, source, recency, and priority
- keep metadata conventions flat and Obsidian-compatible
- preserve ambiguity handling for inbox notes without creating a new canonical note type
- advance Phase 2 to `P2-T4`

### Work Completed

- defined flat YAML frontmatter conventions for promoted durable notes
- defined required fields for canonical type, lifecycle status, created date, updated date, source/provenance, recency, priority, and confidence
- defined optional common fields for aliases, tags, owner, review reason, supersession, archive reason, and classification uncertainty
- defined inbox triage metadata for `00-inbox/unclassified/` and `00-inbox/review/`
- recorded status, source, recency, and priority rules
- added examples for capture, source, synthesis, and decision notes
- marked `P2-T3` complete and advanced the active task to `P2-T4`

### Artifacts Created Or Updated

- `phases/phase-2-knowledge-model/RESEARCH.md`
- `phases/phase-2-knowledge-model/PLAN.md`
- `phases/phase-2-knowledge-model/CONTEXT.md`
- `phases/phase-2-knowledge-model/VERIFICATION.md`
- `phases/phase-2-knowledge-model/SUMMARY.md`
- `STATE.md`
- `SESSION-LOG.md`
- `HANDOFF.md`

### Decisions Made

- promoted durable notes use flat YAML frontmatter
- required promoted-note fields are `type`, `status`, `created`, `updated`, `source_kind`, `recency`, `priority`, and `confidence`
- `source_ref`, `captured`, `source_date`, and `review_after` are conditional or optional based on note provenance and recency
- `needs-classification` is an inbox-only status, not a canonical type
- source media belongs in `source_kind`, not in folder or type names
- priority is an attention signal, not a truth signal

### Verification Performed

- checked metadata supports filtering by status, source/provenance, recency, and priority
- checked inbox metadata can represent ambiguous classification while waiting for Mithun confirmation
- checked metadata does not duplicate folder placement or relationship rules
- checked `STATE.md` and `HANDOFF.md` now point to `P2-T4`

### Blockers Or Open Questions

- none blocking
- `P2-T4` must define relationship rules between tasks, plans, daily notes, and research notes

### Recommended Next Action

- run `P2-T4` to define task, plan, daily-note, and research-note relationships

### Handoff Notes

- start from the `P2-T3 Metadata Conventions` section in `phases/phase-2-knowledge-model/RESEARCH.md`
- keep `P2-T4` focused on relationship rules and examples, not edit/merge/update invariants

---

## Session: 2026-04-13 p2-t2-folder-namespace-conventions

- Active Phase: `Phase 2 - Requirements And Knowledge Model`
- Active Task: `P2-T2 - Define folder or namespace conventions`
- Session Status: completed

### Goals For This Session

- incorporate the user clarification that ambiguous note classification can be confirmed with Mithun
- define the v1 vault folder and namespace conventions for the canonical note types
- make note placement predictable without moving metadata, relationships, or update invariants into this task
- advance Phase 2 to `P2-T3`

### Work Completed

- added an ambiguity rule to the canonical note type principles
- defined a shallow numbered vault layout with inbox, captures, sources, knowledge, operating, system, and archive namespaces
- mapped every canonical note type to exactly one active folder
- defined placement rules for clear notes, ambiguous notes, cleanup-needed notes, and archived notes
- recorded light naming conventions and placement examples
- marked `P2-T2` complete and advanced the active task to `P2-T3`

### Artifacts Created Or Updated

- `phases/phase-2-knowledge-model/RESEARCH.md`
- `phases/phase-2-knowledge-model/PLAN.md`
- `phases/phase-2-knowledge-model/CONTEXT.md`
- `phases/phase-2-knowledge-model/VERIFICATION.md`
- `phases/phase-2-knowledge-model/SUMMARY.md`
- `STATE.md`
- `SESSION-LOG.md`
- `HANDOFF.md`

### Decisions Made

- v1 vault root namespaces are `00-inbox/`, `01-captures/`, `02-sources/`, `03-knowledge/`, `04-operating/`, `05-system/`, and `99-archive/`
- ambiguous or conflicting note classifications go to `00-inbox/unclassified/` until Mithun categorizes or confirms them
- notes that need cleanup before promotion go to `00-inbox/review/`
- new source formats do not create new durable folders
- companion role modes do not create new durable folders
- metadata, relationship rules, and update invariants remain owned by later Phase 2 tasks

### Verification Performed

- checked every canonical note type maps to one active folder
- checked the layout covers raw capture, external sources, synthesis, entities, projects, logs, and planning
- checked ambiguous classification has a user-confirmation path
- checked `STATE.md` and `HANDOFF.md` now point to `P2-T3`

### Blockers Or Open Questions

- none blocking
- `P2-T3` must define metadata conventions for status, source, recency, and priority

### Recommended Next Action

- run `P2-T3` to define metadata conventions

### Handoff Notes

- start from the `P2-T1 Canonical Note Types` and `P2-T2 Folder And Namespace Conventions` sections in `phases/phase-2-knowledge-model/RESEARCH.md`
- keep `P2-T3` focused on metadata fields rather than relationship rules or long-lived memory update behavior

---

## Session: 2026-04-13 p2-t1-canonical-note-types

- Active Phase: `Phase 2 - Requirements And Knowledge Model`
- Active Task: `P2-T1 - Define canonical note types`
- Session Status: completed

### Goals For This Session

- define the canonical v1 note types for the Obsidian-backed knowledge model
- give every core knowledge artifact one canonical home
- avoid overfitting the taxonomy before folder, metadata, relationship, and ingestion rules exist
- advance Phase 2 to `P2-T2`

### Work Completed

- reviewed the Phase 2 handoff, state, roadmap, requirements, context, plan, and Phase 1 findings
- defined canonical note types for raw capture, sources, durable knowledge, personal operating context, planning, control records, logs, and indexes
- recorded type purposes, rules, a canonical home map, and explicit non-types
- marked `P2-T1` complete and advanced the active task to `P2-T2`

### Artifacts Created Or Updated

- `phases/phase-2-knowledge-model/RESEARCH.md`
- `phases/phase-2-knowledge-model/PLAN.md`
- `phases/phase-2-knowledge-model/CONTEXT.md`
- `phases/phase-2-knowledge-model/VERIFICATION.md`
- `phases/phase-2-knowledge-model/SUMMARY.md`
- `PROJECT.md`
- `STATE.md`
- `SESSION-LOG.md`
- `HANDOFF.md`

### Decisions Made

- v1 canonical note types are `capture`, `source`, `entity`, `concept`, `synthesis`, `research`, `project`, `plan`, `task`, `daily`, `profile`, `decision`, `capability`, `log`, and `index`
- role modes do not get separate durable note types
- media formats do not get separate durable note types after markdown conversion
- external calendar concepts do not get a standalone v1 note type
- folder placement, metadata, relationships, and update invariants remain owned by later Phase 2 tasks

### Verification Performed

- checked the canonical home map covers every core artifact named by the roadmap and requirements
- checked explicit non-types protect against early taxonomy drift
- checked `STATE.md` and `HANDOFF.md` now point to `P2-T2`

### Blockers Or Open Questions

- none blocking
- `P2-T2` must decide the vault layout or namespace conventions that make these types easy to place

### Recommended Next Action

- run `P2-T2` to define folder or namespace conventions

### Handoff Notes

- start from the `P2-T1 Canonical Note Types` section in `phases/phase-2-knowledge-model/RESEARCH.md`
- keep `P2-T2` focused on placement, not metadata or relationship rules

---

## Session: 2026-04-13 p1-t6-handoff-validation

- Active Phase: `Phase 1 - Intent Revalidation And Assumption Audit`
- Active Task: `P1-T6 - Validate the handoff reading order`
- Session Status: completed

### Goals For This Session

- confirm `P1-T6` is the final Phase 1 task
- validate the reading order for a fresh-context resume
- close Phase 1
- prepare Phase 2 artifact stubs so `P2-T1` can start cleanly

### Work Completed

- validated that Phase 1 artifacts can be understood without chat history
- recorded a fresh-context Phase 2 reading order
- marked Phase 1 plan and summary complete
- created Phase 2 artifact stubs
- advanced the active phase to Phase 2 and active task to `P2-T1`

### Artifacts Created Or Updated

- `phases/phase-1-intent-revalidation/RESEARCH.md`
- `phases/phase-1-intent-revalidation/SUMMARY.md`
- `phases/phase-1-intent-revalidation/VERIFICATION.md`
- `phases/phase-1-intent-revalidation/PLAN.md`
- `phases/phase-2-knowledge-model/CONTEXT.md`
- `phases/phase-2-knowledge-model/RESEARCH.md`
- `phases/phase-2-knowledge-model/PLAN.md`
- `phases/phase-2-knowledge-model/UPGRADES.md`
- `phases/phase-2-knowledge-model/VERIFICATION.md`
- `phases/phase-2-knowledge-model/SUMMARY.md`
- `STATE.md`
- `SESSION-LOG.md`
- `HANDOFF.md`

### Decisions Made

- Phase 1 is complete
- next active phase is `Phase 2 - Requirements And Knowledge Model`
- next active task is `P2-T1 - Define canonical note types`
- a fresh context should start from `HANDOFF.md`, `STATE.md`, `ROADMAP.md`, `REQUIREMENTS.md`, and the Phase 2 context/plan

### Verification Performed

- checked Phase 1 plan lists `P1-T6` as the last task
- checked Phase 2 roadmap starts with `P2-T1`
- checked Phase 2 artifact stubs exist
- confirmed `STATE.md` and `HANDOFF.md` now point to Phase 2 / `P2-T1`

### Blockers Or Open Questions

- none

### Recommended Next Action

- start a fresh context for Phase 2 and run `P2-T1`

### Handoff Notes

- Phase 1 details are summarized in `phases/phase-1-intent-revalidation/SUMMARY.md`
- detailed Phase 1 rationale remains in `phases/phase-1-intent-revalidation/RESEARCH.md`
- do not reopen Phase 1 unless Phase 2 exposes a direct contradiction

---

## Session: 2026-04-13 p1-t5-thread-backlog-placement

- Active Phase: `Phase 1 - Intent Revalidation And Assumption Audit`
- Active Task: `P1-T5 - Move unresolved cross-phase questions into threads or backlog`
- Session Status: completed

### Goals For This Session

- decide which remaining unresolved questions need durable `threads/` entries
- decide which deferred ideas need durable `backlog/` entries
- avoid duplicating questions already owned by downstream phase tasks

### Work Completed

- created two cross-phase thread entries
- created two deferred backlog entries
- recorded which items did not need separate thread or backlog files because they are already owned by roadmap phases
- advanced the active task to `P1-T6`

### Artifacts Created Or Updated

- `threads/runtime-reasoning-and-capability-risk-routing.md`
- `threads/personal-operating-value-pilot.md`
- `backlog/later-ingestion-modalities.md`
- `backlog/external-calendar-integration.md`
- `phases/phase-1-intent-revalidation/RESEARCH.md`
- `phases/phase-1-intent-revalidation/SUMMARY.md`
- `phases/phase-1-intent-revalidation/VERIFICATION.md`
- `phases/phase-1-intent-revalidation/UPGRADES.md`
- `STATE.md`
- `SESSION-LOG.md`
- `HANDOFF.md`

### Decisions Made

- create a thread for runtime reasoning and capability risk routing because it spans Phases 5, 6, and 7
- create a thread for personal operating value because it spans Phase 4 daily sync and Phase 7 pilot selection
- create a backlog entry for later ingestion modalities beyond the first text/markdown/URL flows
- create a backlog entry for external calendar integration
- do not create duplicate threads for memory invariants, role coherence, primary channel, or capability records because the roadmap now owns those directly

### Verification Performed

- checked `threads/` and `backlog/` contain the new entries
- checked each entry links back to requirements and explains why it matters
- confirmed no additional requirement or roadmap edits were made during `P1-T5`
- confirmed `STATE.md` and `HANDOFF.md` now point to `P1-T6`

### Blockers Or Open Questions

- none blocking
- `P1-T6` should validate reading order and prepare Phase 1 closeout

### Recommended Next Action

- run `P1-T6` to validate the handoff reading order and confirm Phase 1 can be resumed or closed cleanly

### Handoff Notes

- start from `HANDOFF.md`, `STATE.md`, and `phases/phase-1-intent-revalidation/SUMMARY.md`
- include the new `threads/` and `backlog/` entries in the Phase 1 closeout context

---

## Session: 2026-04-13 p1-t4-requirement-roadmap-tightening

- Active Phase: `Phase 1 - Intent Revalidation And Assumption Audit`
- Active Task: `P1-T4 - Tighten the requirement set and roadmap implications`
- Session Status: completed

### Goals For This Session

- decide which second-pass findings require requirement edits, roadmap edits, or no edits
- update `REQUIREMENTS.md` and `ROADMAP.md` only where the current wording was insufficient
- preserve the core product direction and phase sequence unless a real contradiction appeared

### Work Completed

- added explicit requirements for memory update invariants, side-effectful capability readiness, one-companion role coherence, and runtime reasoning-effort routing
- updated roadmap traceability for Phases 2, 5, 6, and 7
- tightened Phase 2 memory invariant task language
- expanded Phase 5 to include primary communication channel, companion behavior contract, and reasoning-effort routing
- tightened Phase 6 capability-record and audit expectations
- required Phase 7 pilot capabilities to have operational capability records
- advanced the active task to `P1-T5`

### Artifacts Created Or Updated

- `REQUIREMENTS.md`
- `ROADMAP.md`
- `phases/phase-1-intent-revalidation/RESEARCH.md`
- `phases/phase-1-intent-revalidation/SUMMARY.md`
- `phases/phase-1-intent-revalidation/VERIFICATION.md`
- `STATE.md`
- `SESSION-LOG.md`
- `HANDOFF.md`

### Decisions Made

- add `R16` for long-lived memory update invariants
- add `R17` for operational capability records before side-effectful execution
- add `R18` for one-companion role coherence
- add `R19` for runtime model and reasoning-effort routing
- do not change `R5` for daily sync because existing Phase 4 tasks already decompose cadence, priorities, planning, and reminders
- treat the primary communication channel as Phase 5 runtime work rather than reopening Phase 0

### Verification Performed

- checked the new requirements exist in both `REQUIREMENTS.md` and the roadmap requirement set
- checked new requirements are traced into the relevant downstream phases
- confirmed no core product direction or phase sequence changed
- confirmed `STATE.md` and `HANDOFF.md` now point to `P1-T5`

### Blockers Or Open Questions

- none blocking
- `P1-T5` must decide whether any remaining cross-phase questions need `threads/` or `backlog/` entries

### Recommended Next Action

- run `P1-T5` to move unresolved cross-phase questions into durable `threads/` or `backlog/` entries where needed

### Handoff Notes

- start from the `P1-T4 Requirement And Roadmap Tightening Decisions` section in `RESEARCH.md`
- do not add more requirements in `P1-T5`; it is for durable homes for unresolved questions or deferred ideas

---

## Session: 2026-04-13 p1-t3-intent-delta-summary

- Active Phase: `Phase 1 - Intent Revalidation And Assumption Audit`
- Active Task: `P1-T3 - Compare first-pass and second-pass conclusions`
- Session Status: completed

### Goals For This Session

- compare the first-pass intent conclusions against the `P1-T1` and `P1-T2` findings
- record what changed, what held, and what should be considered for requirement or roadmap tightening
- preserve actual requirement and roadmap edits for `P1-T4`

### Work Completed

- wrote the first-pass / second-pass delta summary in `RESEARCH.md`
- confirmed the first-pass project direction held
- identified that the second pass mainly sharpened operational and phase-design obligations
- listed candidate tightening areas for `P1-T4`
- advanced the active task to `P1-T4`

### Artifacts Created Or Updated

- `phases/phase-1-intent-revalidation/RESEARCH.md`
- `phases/phase-1-intent-revalidation/SUMMARY.md`
- `phases/phase-1-intent-revalidation/VERIFICATION.md`
- `STATE.md`
- `SESSION-LOG.md`
- `HANDOFF.md`

### Decisions Made

- no project-direction change is needed from the delta review
- no requirement or roadmap edits were made during `P1-T3`
- `P1-T4` should decide whether to tighten requirements or roadmap language around memory update invariants, autonomy operational readiness, role coherence, daily sync boundaries, primary communication channel, and runtime reasoning-effort routing

### Verification Performed

- checked first-pass conclusions against `docs/foundation/intent.md`
- checked second-pass conclusions against `RESEARCH.md`
- confirmed `STATE.md` and `HANDOFF.md` now point to `P1-T4`

### Blockers Or Open Questions

- none blocking
- open decisions are now explicitly queued in `STATE.md` for `P1-T4`

### Recommended Next Action

- run `P1-T4` to decide and apply any needed requirement or roadmap tightening

### Handoff Notes

- start from the `P1-T3 First-Pass / Second-Pass Delta Summary` section in `RESEARCH.md`
- `P1-T4` is the first Phase 1 task where actual requirement or roadmap edits are in scope

---

## Session: 2026-04-13 p1-t2-assumption-gap-audit

- Active Phase: `Phase 1 - Intent Revalidation And Assumption Audit`
- Active Task: `P1-T2 - Identify assumptions, gaps, and ambiguous phrases`
- Session Status: completed

### Goals For This Session

- turn the P1-T1 second-pass review into an explicit assumption-and-gap list
- identify unclear or risky phrases before requirement and roadmap tightening
- preserve Codex Brain runtime design questions for the appropriate later phases

### Work Completed

- reviewed the source intent, requirements, roadmap, and P1-T1 notes
- recorded confirmed assumptions that are safe to carry forward
- recorded high-value gaps and risky assumptions
- listed ambiguous phrases with suggested downstream handling
- captured runtime reasoning-effort routing as a Codex Brain product/runtime ambiguity for Phase 5 and Phase 6
- advanced the active task to `P1-T3`

### Artifacts Created Or Updated

- `phases/phase-1-intent-revalidation/RESEARCH.md`
- `phases/phase-1-intent-revalidation/SUMMARY.md`
- `phases/phase-1-intent-revalidation/VERIFICATION.md`
- `STATE.md`
- `SESSION-LOG.md`
- `HANDOFF.md`

### Decisions Made

- no direct contradiction was found between the intent, requirements, and roadmap
- no requirement or roadmap edits were made during `P1-T2`
- requirement and roadmap tightening remains reserved for `P1-T4`
- thread or backlog creation remains reserved for `P1-T5`

### Verification Performed

- checked the assumption-and-gap list against `docs/foundation/intent.md`, `REQUIREMENTS.md`, and `ROADMAP.md`
- confirmed that every major gap has a likely downstream phase home
- confirmed `STATE.md` and `HANDOFF.md` now point to `P1-T3`

### Blockers Or Open Questions

- none blocking
- open question: whether the undefined primary communication channel should be treated as a Phase 0 artifact gap or left to Phase 5 runtime design

### Recommended Next Action

- run `P1-T3` by comparing first-pass and second-pass conclusions and writing a delta summary

### Handoff Notes

- start from the `P1-T2 Assumptions, Gaps, And Ambiguous Phrases` section in `RESEARCH.md`
- preserve requirement and roadmap edits for `P1-T4`

---

## Session: 2026-04-13 p1-t1-second-pass-intent-review

- Active Phase: `Phase 1 - Intent Revalidation And Assumption Audit`
- Active Task: `P1-T1 - Rerun the intent interview from the top`
- Session Status: completed

### Goals For This Session

- complete the first Phase 1 task
- reread and challenge the approved Codex Brain intent before deeper roadmap work
- record second-pass review notes in the active phase artifacts

### Work Completed

- reviewed the intent against major goals, constraints, success criteria, requirements, and roadmap
- confirmed the core product direction still holds
- identified areas that need sharper assumption and gap tracking in `P1-T2`
- advanced the active task to `P1-T2`

### Artifacts Created Or Updated

- `phases/phase-1-intent-revalidation/RESEARCH.md`
- `phases/phase-1-intent-revalidation/SUMMARY.md`
- `phases/phase-1-intent-revalidation/VERIFICATION.md`
- `STATE.md`
- `SESSION-LOG.md`
- `HANDOFF.md`

### Decisions Made

- no immediate requirement or roadmap rewrite is needed from `P1-T1` alone
- requirement and roadmap edits should wait for `P1-T4` unless `P1-T2` exposes a direct contradiction

### Verification Performed

- checked the second-pass findings against `docs/foundation/intent.md`, `REQUIREMENTS.md`, and `ROADMAP.md`
- confirmed the roadmap still has a coherent next step: `P1-T2`

### Blockers Or Open Questions

- none blocking
- open questions now move into the assumption-and-gap pass

### Recommended Next Action

- run `P1-T2` by extracting assumptions, gaps, and ambiguous phrases from the second-pass review notes

### Handoff Notes

- start from `phases/phase-1-intent-revalidation/RESEARCH.md`
- focus on daily sync, one-companion behavior, practical availability, memory update invariants, and broad autonomy defaults

---

## Session: 2026-04-11 separation-of-concerns

- Active Phase: `Phase 1 - Intent Revalidation And Assumption Audit`
- Active Task: `P1-T1 - Rerun the intent interview from the top`
- Session Status: completed

### Goals For This Session

- separate Codex Brain product work from operating-model evaluation work
- ensure Codex Brain can reference the `/intent` and `/project-init` framework across sessions

### Work Completed

- clarified that framework evaluation happens in `C:\Codex Documentation Home`
- clarified that Codex Brain product work happens in `C:\CODEX BRAIN`
- added a local framework reference document for Codex Brain

### Artifacts Created Or Updated

- `docs/foundation/framework-reference.md`
- `PROJECT.md`
- `REQUIREMENTS.md`
- `ROADMAP.md`
- `STATE.md`
- `HANDOFF.md`

### Decisions Made

- Codex Brain does not own the `/intent` and `/project-init` framework
- Codex Brain references the framework source in `C:\Codex Documentation Home`

### Verification Performed

- checked the framework and product folders have distinct responsibilities

### Blockers Or Open Questions

- none

### Recommended Next Action

- continue Phase 1 intent revalidation in Codex Brain

### Handoff Notes

- open `docs/foundation/framework-reference.md` when process context is needed

---

## Session: 2026-04-11 bootstrap

- Active Phase: `Phase 0 - Foundation And Artifact Spine`
- Active Task: `P0-T2 - Scaffold the top-level artifact model`
- Session Status: completed

### Goals For This Session

- establish the Codex Brain project folder and control artifacts
- carry the validated roadmap and continuity model into the real project location

### Work Completed

- prepared the top-level project scaffold
- created project-specific control files
- created Phase 1 artifact stubs for intent revalidation

### Artifacts Created Or Updated

- `PROJECT.md`
- `REQUIREMENTS.md`
- `ROADMAP.md`
- `STATE.md`
- `SESSION-LOG.md`
- `HANDOFF.md`
- `AGENTS.md`
- `task-lifecycle.md`

### Decisions Made

- project name: Codex Brain
- next active phase: Phase 1 intent revalidation

### Verification Performed

- structural readback of scaffold files
- continuity model checked against roadmap expectations

### Blockers Or Open Questions

- none

### Recommended Next Action

- start Phase 1 and rerun the full intent from the top inside the project folder

### Handoff Notes

- open `HANDOFF.md` first in the next session
