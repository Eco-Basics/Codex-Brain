# Phase 6 Summary

Status: completed

## Completed

- Phase 6 artifact stubs created on 2026-04-14
- `P6-T1 - Define the first GitHub workflows` completed on 2026-04-14
- first GitHub capability classes defined: `github-read`, `github-draft`, `github-workspace-change`, `github-publish`, `github-comment`, `github-status-action`, and `github-admin`
- approved v1 GitHub workflows defined for read/triage, drafting without posting, local PR/CI feedback handling, explicit branch/draft-PR publishing, and approved comments/reviews
- GitHub evidence requirements now cover target identity, approval basis, artifacts read, local changes, verification, external result, and rollback/correction path
- high-risk GitHub actions remain out of scope, including merge, admin/settings/secrets/webhooks, releases/deployments/packages, CI dispatch/rerun/cancel, and autonomous monitoring
- `P6-T2 - Define the first automation and webhook workflows` completed on 2026-04-14
- first automation capability classes defined for local scheduled preparation, primary-channel surfacing, inbound webhook capture, inbound webhook signals, local automation writes, outbound notifications, external mutations, and autonomous research
- approved v1 automation workflows defined for runtime readiness checks, daily/weekly local preparation, primary-channel review packet surfacing, inbound webhook capture to review queue, inbound GitHub event signals, and local/manual webhook tests
- automation evidence requirements now cover automation ID, capability class, trigger, trigger source, approval basis, payload/artifacts read, verification, dedupe key, local writes, external side effect, prepared outputs, suppressed outputs, failure state, retry policy, and next review surface
- outbound notifications, outgoing webhooks, external workflow dispatch, calendar mutation, autonomous research, deployment/release automation, and automatic replies remain out of scope
- `P6-T3 - Define the first explicitly-defined mutating API workflows` completed on 2026-04-14
- first API mutation capability classes defined for internal runtime state, internal config, local log state, GitHub mutation, external service mutation, and admin/security mutation
- approved v1 API mutation records defined for internal review queue mutation, internal webhook source registry mutation, internal provider registry metadata mutation, internal action-audit/log mutation, and the P6-T1 GitHub API mutation bridge
- API mutation evidence requirements now cover workflow ID, capability class, target system/object, mutation type, trigger, approval basis, pre-state, requested change, guard checks, API result, post-state, idempotency key, side effect, owner links, rollback/correction, and failure state
- non-GitHub external API mutations remain blocked, including notifications, calendar, outgoing webhooks, deployment/infrastructure, provider-account/security, payment, automatic replies, autonomous research, and destructive external operations
- `P6-T4 - Define the structure for approving a new capability` completed on 2026-04-14
- reusable capability approval structure defined with canonical `capability` note ownership, lifecycle states, required record template, required fields, approval modes, execution gate, scope rules, trigger rules, evidence/logging rules, failure/rollback rules, review/pause/revocation rules, and capability-change rules
- new side-effectful actions now require an explicit durable capability record before execution
- tools, tokens, installed connectors, automation events, role modes, and model confidence do not grant permission by themselves
- `P6-T5 - Define initial rules for interacting with other agents` completed on 2026-04-14
- agent interaction classes defined for internal helpers, internal reviewers, user-mediated external input, prompt drafting, external communication, external delegation, and autonomous agent loops
- approved v1 agent workflows defined for internal helper analysis/drafting, internal second-pass review, user-mediated external agent output intake, draft external-agent prompts without sending, and agent result normalization
- external agent communication, delegation, monitoring, autonomous loops, direct context sharing, external-agent tool use, and external-agent memory mutation remain blocked without P6-T4 capability records
- agent output trust, context sharing, logging, role-mode, and P6-T4 relationship rules are now defined
- `P6-T6 - Define logs and evidence for side-effectful actions` completed on 2026-04-14
- action-audit owners, entry template, stable IDs, preflight evidence, approval evidence, execution evidence, post-state verification, rollback/correction evidence, failure evidence, blocked-action evidence, dry-run evidence, privacy/redaction rules, optional action audit index, and walkthrough checks are now defined
- workflow-family evidence rules now cover GitHub, automation/webhooks, API mutation, capability changes, and agent interactions
- Phase 6 exit gate passed for design purposes: the autonomy model is operational enough for a real pilot

## Current Objective

- Phase 6 complete; continue to `Phase 7 - Integrated Pilot And Retrospective`

## Remaining Open

- none for Phase 6

## Current Finding

Phase 6 starts from the completed Phase 5 runtime contract. The next design step is to turn directionally useful actions into explicit capability records so Codex Brain can act without vague autonomy.

`P6-T1` defines the first GitHub workflows as useful but narrow. Codex Brain may read GitHub context, draft GitHub-facing text, use PR review and CI evidence for local edits, publish scoped branches and draft PRs when Mithun explicitly asks, and post comments or reviews only when the final target and body are approved.

GitHub state does not become durable Codex Brain truth by itself. If GitHub evidence affects project, task, decision, runtime, or capability truth, the result still writes to the correct markdown owner with evidence links under the Phase 5 writeback rules.

The first GitHub action evidence model requires target identity, approval mode, approval evidence, artifacts read, local changes, external side effect, external result, verification status, and rollback or correction path. This gives P6-T6 a concrete side-effect family to generalize from.

P6-T1 intentionally blocks higher-risk GitHub actions: merging, repository administration, secrets and permission changes, webhooks, releases, deployments, packages, CI dispatch/rerun/cancel, and autonomous GitHub monitoring. Those actions need later capability records before execution.

`P6-T2` defines automation as governed preparation plus bounded intake. Approved v1 automation may run local readiness checks, prepare daily and weekly context, surface review packets inside the private browser chat, receive pre-registered inbound webhooks as evidence, turn GitHub webhook deliveries into local review signals, and run manual/local webhook tests.

Automation does not become hidden autonomy. P6-T2 keeps outbound notifications, outgoing webhooks, external workflow dispatch, external service mutation, calendar mutation, autonomous research, deployment/release automation, and automatic replies blocked until later capability records exist.

The first automation evidence model requires trigger identity, trigger authorization, artifacts or payloads read, verification result, dedupe key, local writes, prepared outputs, suppressed outputs, failure state, retry behavior, next review surface, and explicit confirmation that no external side effect occurred unless a later capability authorizes one.

P6-T2 gives P6-T3 a clean boundary: mutating external API calls are still not approved merely because an automation or webhook exists. API mutation needs its own records.

`P6-T3` defines the first mutating API records. The approved v1 API mutation path is narrow: internal review queue state, internal webhook source registry records, internal provider registry metadata, internal action-audit/log entries, and GitHub mutations already governed by P6-T1.

An API token, SDK, connector, webhook handler, or endpoint does not create permission. Each mutating API call needs a target system, target object, mutation type, approval basis, pre-state or guard check, result, post-state when available, idempotency key, owner links, and rollback or correction path.

P6-T3 blocks all non-GitHub external API mutation until later records exist: notifications, calendar, outgoing webhooks, deployment and infrastructure, provider accounts, secrets and security settings, payments, automatic replies, autonomous research, and destructive external operations.

P6-T3 sets up P6-T4: the next step is a reusable capability approval structure so new side-effectful workflows cannot be added ad hoc.

`P6-T4` defines the reusable capability approval structure. Capability records use the canonical `capability` note type and own operational permission boundaries, while decisions own approval rationale when needed, logs own execution evidence, tasks/plans own implementation work, and project/roadmap artifacts own direction.

A capability record must define lifecycle state, owner, source, purpose, allowed/disallowed scope, target systems and objects, data boundaries, allowed and blocked triggers, approval mode, required context, evidence before/during/after execution, guard checks, failure behavior, rollback or correction, logging, routing, dry-run path, examples, open questions, and review conditions.

P6-T4 establishes the execution gate: no side-effectful action executes unless an active capability record covers the action, target, trigger, approval, context, evidence, guard checks, logging, rollback/correction, and routing requirements. Otherwise the action is blocked or becomes a proposal.

P6-T4 also defines pause, revocation, and change rules. Widening scope, adding targets/triggers, lowering approval requirements, increasing autonomy, broadening data intake, weakening routing, or enabling external side effects requires confirmation.

`P6-T5` defines initial agent interaction rules. Codex Brain may use internal helpers for bounded analysis, drafting, exploration, verification, and second-pass critique when they stay inside the same runtime/trust boundary and cannot communicate externally or mutate durable/external state directly.

External agent interaction remains user-mediated or draft-only in v1. Codex Brain may ingest output Mithun provides from another agent as capture/source evidence, draft prompts or task briefs for Mithun to send manually, and normalize agent results under existing writeback rules.

P6-T5 blocks direct external agent communication, delegation, monitoring, autonomous agent chains, giving agents credentials or account access, letting agents mutate services, accepting agent "done" claims as verification, and letting agents update Codex Brain memory directly.

Agent output is not truth by itself. Claims about external state need evidence or direct verification, claims about completed actions need action evidence, recommendations remain proposals, profile inferences remain candidates, and capability/runtime changes must go through P6-T4.

`P6-T6` defines the action-audit and rollback-evidence model. Side-effectful actions now need durable log evidence that captures request/trigger, capability ID, lifecycle state, workflow ID, target system/object, approval evidence, required context, artifacts read, pre-state, guard checks, routing, intended mutation, execution result, external IDs, post-state, verification, durable writeback, rollback/correction, failure state, follow-up, and owner links.

Rollback evidence must state whether rollback completed, rollback is available but not run, correction completed, correction is proposed, rollback is impossible but a compensating action exists, or rollback/correction is unknown and the capability is paused or blocked.

P6-T6 also defines blocked-action evidence, dry-run evidence, privacy/redaction rules, optional `Capability Action Audit` index behavior, and walkthrough checks for allowed and blocked capabilities.

Phase 6 is complete for design purposes. Codex Brain now has explicit boundaries for GitHub work, automation and webhook intake, mutating API calls, capability approval, agent interaction, and action audit evidence. Anything outside the defined records is blocked or becomes a proposal.
