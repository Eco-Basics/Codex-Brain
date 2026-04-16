# Phase 7 Pilot Friction Log - 2026-04-14

Status: completed
Task: `P7-T3 - Document friction and rescue points`
Friction log ID: `friction-20260414-p7-pilot`
Pilot run: `pilot-20260414-handoff-model-routing-writeback`
Evidence package: `evidence-20260414-p7-pilot`

## Purpose

Document the weak spots and rescue points observed during the P7-T1/P7-T2 pilot.

This log is diagnostic. It does not approve changes. P7-T4 owns converting recurring friction into backlog items, thread entries, or rule proposals.

## Friction Summary

The pilot worked end to end. The friction was not about whether Codex Brain could complete the workflow; it was about how much artifact discipline was needed to make the workflow auditable.

Primary friction categories:

- pilot-run artifact convention was undefined
- evidence package convention was undefined
- project-control logs and canonical runtime logs overlap in user-visible ways
- approved Phase 6 workflows are defined in research, not standalone capability notes
- rollback/correction path is manual because the workspace is not a git repository
- the pilot tested internal local writeback, not external side-effect capabilities
- updating many continuity artifacts creates stale-reference risk
- context loading is reliable but grows quickly as phases accumulate

## Friction Items

### FRICTION-P7-001 - Pilot-Run Artifact Convention Was Undefined

- Severity: medium
- Observed in: `PILOT-RUN-2026-04-14.md`
- What happened: P7-T1 needed a durable run record, but Phase 7 did not already define a naming or section convention for pilot-run artifacts.
- Why it matters: without a convention, future pilots may scatter run evidence across research, logs, summaries, and chat responses.
- Rescue used: created `phases/phase-7-pilot/PILOT-RUN-2026-04-14.md` with workflow, success criteria, context, model route, capability boundary, outputs, result, friction, and rescue points.
- Residual risk: future pilots may use a different shape unless P7-T4 turns this into a reusable template or rule.
- Candidate for P7-T4: yes.

### FRICTION-P7-002 - Evidence Package Convention Was Undefined

- Severity: medium
- Observed in: `EVIDENCE-PACKAGE-2026-04-14.md`
- What happened: P7-T2 required a package that was broader than the run record and more synthetic than the runtime log, but no prior artifact convention existed.
- Why it matters: auditability depends on quickly seeing evidence inventory, owner map, knowledge changes, plan changes, and gaps.
- Rescue used: created `phases/phase-7-pilot/EVIDENCE-PACKAGE-2026-04-14.md`.
- Residual risk: evidence packages could become duplicate summaries unless their ownership stays narrow.
- Candidate for P7-T4: yes.

### FRICTION-P7-003 - Project-Control Logs And Runtime Logs Overlap

- Severity: high
- Observed in: `SESSION-LOG.md` and `05-system/logs/2026-04-14 Runtime Session - phase-7-pilot.md`
- What happened: both logs record session activity, artifacts touched, verification, and next action, but they serve different owners.
- Why it matters: duplicate logging can drift. If one log says P7-T3 and another says P7-T2, resume confidence drops.
- Rescue used: kept both logs, but separated ownership:
  - `SESSION-LOG.md` owns chronological project-control continuity.
  - canonical runtime log owns trace/action-audit evidence.
- Residual risk: the boundary is currently explained in the evidence package, not yet codified as a reusable rule.
- Candidate for P7-T4: yes.

### FRICTION-P7-004 - Capability Boundary Exists In Phase Research, Not A Standalone Capability Note

- Severity: high
- Observed in: use of `API-W4 - Internal Action Audit And Log Mutation`
- What happened: P7-T1/P7-T2 relied on a Phase 6 approved workflow definition, not a standalone `05-system/capabilities/` note.
- Why it matters: Phase 6 says capability records are canonical owners for permission boundaries. During design-stage phases this is acceptable, but implementation will need durable capability records that are easier to inspect and pause.
- Rescue used: cited the Phase 6 workflow definition and kept the pilot local, explicit, and low side-effect.
- Residual risk: future pilots with external side effects should not rely only on phase research text.
- Candidate for P7-T4: yes.

### FRICTION-P7-005 - Rollback Is Manual Without Git Metadata

- Severity: medium
- Observed in: runtime action-audit rollback fields
- What happened: the workspace is not a git repository, so file-level rollback cannot rely on commit history.
- Why it matters: action-audit rollback/correction language must be realistic. "Restore previous state" is weaker without a concrete diff or versioned baseline.
- Rescue used: specified append-correction and manual restore as the rollback/correction path.
- Residual risk: manual correction is adequate for this design pilot but weaker for implementation or external side effects.
- Candidate for P7-T4: yes.

### FRICTION-P7-006 - Pilot Coverage Was Narrow

- Severity: medium
- Observed in: P7-T1 workflow choice and P7-T2 evidence gaps
- What happened: the pilot tested handoff, model routing, local writeback, evidence, and continuity, but not GitHub publish/comment, inbound webhook capture, background jobs, reminders, or external API mutation.
- Why it matters: Phase 7 validates one useful slice, not the whole capability model.
- Rescue used: recorded the pilot limit explicitly and avoided overstating completion.
- Residual risk: later claims about Codex Brain reducing friction across all workflows would be overbroad without more pilots.
- Candidate for P7-T4: yes, likely as a later pilot/backlog item rather than a rule change.

### FRICTION-P7-007 - Continuity Updates Create Stale-Reference Risk

- Severity: high
- Observed in: repeated updates across `STATE.md`, `HANDOFF.md`, `SESSION-LOG.md`, phase plan, summary, research, verification, runtime log
- What happened: each task completion required multiple files to agree about active task, next action, read order, and latest artifacts.
- Why it matters: stale references can make the handoff misleading even when the underlying task completed correctly.
- Rescue used: ran consistency searches for stale active-task references and corrected the verification text when it became stale after advancing to P7-T3.
- Residual risk: this is a recurring operational risk whenever task state advances.
- Candidate for P7-T4: yes.

### FRICTION-P7-008 - Context Loading Is Reliable But Grows Quickly

- Severity: medium
- Observed in: P7-T1/P7-T2 context reads
- What happened: each new phase adds another layer of required context, and the read path now includes handoff, state, roadmap, requirements, phase artifacts, runtime logs, capability rules, routing rules, and prior pilot artifacts.
- Why it matters: the system can become expensive or slow if every task requires broad rereading.
- Rescue used: read the minimum required artifacts for each task and summarized the evidence into run/package/log artifacts.
- Residual risk: future implementation needs context-packet discipline so "read first" does not grow without bound.
- Candidate for P7-T4: yes.

## Rescue Pattern Summary

The pilot used these rescue patterns successfully:

- create a missing artifact convention locally when the owner is clear
- keep external side effects blocked unless capability preflight is complete
- separate project-control continuity from runtime action evidence
- record uncertainty and limits instead of upgrading them into claims
- use append-correction as the fallback when exact rollback is not available
- run stale-reference searches after state advancement
- advance the task only after the phase plan, summary, verification, state, session log, and handoff agree

## P7-T3 Result

P7-T3 is complete. The weak spots are explicit enough for P7-T4 to convert recurring friction into candidate improvements.

Next task: `P7-T4 - Convert recurring friction into candidate improvements`.
