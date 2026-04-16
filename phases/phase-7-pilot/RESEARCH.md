# Phase 7 Research

## Sources To Review

- `REQUIREMENTS.md`
- `ROADMAP.md`
- `phases/phase-4-daily-sync/RESEARCH.md`
- `phases/phase-5-runtime/RESEARCH.md`
- `phases/phase-6-capabilities/RESEARCH.md`
- `phases/phase-6-capabilities/SUMMARY.md`

## Research Focus

- choose the real workflow that best exercises memory, interaction, planning, and one approved capability
- define pilot success criteria before running it
- identify likely manual-rescue points in advance
- confirm the approved capability has an operational capability record before running the pilot

## Starting Questions

- Which real workflow is useful enough to test now?
- Which approved capability should the pilot exercise?
- What durable artifacts should exist after the pilot?
- What evidence will prove the workflow completed?
- What friction or rescue points should be watched deliberately?

## P7-T1 - Real Workflow Pilot

Status: completed on 2026-04-14

### Workflow Chosen

The pilot used the active runtime/admin session itself as the real workflow:

```text
User request -> handoff/context loading -> Phase 7 model-routing recommendation -> explicit P7-T1 execution -> governed local writeback -> state/handoff continuity
```

This was useful enough to test because it is exactly the kind of cross-session continuity loop Codex Brain must perform reliably. It touched handoff reading, active-state recovery, model routing, phase planning, operational logging, durable writeback, and next-action movement.

### Approved Capability Used

The pilot exercised `API-W4 - Internal Action Audit And Log Mutation` from Phase 6.

Approval basis:

- user explicitly requested `run P7-T1`
- mutation scope was local markdown logs and project artifacts
- no external side effect was needed
- the selected workflow preserved the Phase 7 starting boundary

External actions intentionally not used:

- GitHub publish/comment actions
- external notifications
- calendar mutation
- deployment automation
- autonomous research
- external agent communication
- non-GitHub external API mutation

### Success Criteria

The pilot was considered complete when:

- one real user request moved from input to durable outcome
- the runtime loaded the handoff and relevant phase/governance context
- the model route was justified from P5-T7 rather than guessed
- a governed internal writeback produced durable artifacts
- operational evidence identified what was read, written, verified, and not attempted
- the next task could be recovered from project artifacts alone

### Durable Artifacts Created Or Updated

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

### Evidence That The Workflow Completed

- `PILOT-RUN-2026-04-14.md` records input, route, capability boundary, outputs, result, friction, and rescue points.
- `05-system/logs/2026-04-14 Runtime Session - phase-7-pilot.md` records traces and an action-audit entry for the local writeback.
- `PLAN.md` marks `P7-T1` complete and moves `P7-T2` into active position.
- `STATE.md` advances the active task to `P7-T2`.
- `SESSION-LOG.md` records the session outcome.
- `HANDOFF.md` updates the resume packet for continuing Phase 7.

### Friction And Rescue Points Noted During P7-T1

- Phase 7 had no dedicated pilot-run artifact convention before this run.
- The current project uses both top-level project-control logs and canonical runtime logs; both were useful, but their relationship should be clarified during `P7-T2`.
- The governing capability exists as a Phase 6 workflow definition rather than a standalone capability note under `05-system/capabilities/`; this is acceptable for the current design-stage pilot but should become a candidate implementation improvement if recurring.
- The workflow avoided external side effects; if a later pilot needs GitHub publish/comment actions or other external mutations, capability preflight must be stricter.

### P7-T1 Finding

The first integrated pilot completed successfully. Codex Brain can recover from handoff, route model effort by consequence, run a bounded internal writeback, leave operational evidence, and advance the project state without broadening autonomy. The main friction is not core logic failure; it is artifact-shape ambiguity around pilot-run records, log surfaces, and whether approved Phase 6 workflows should now be promoted into standalone capability notes.

## P7-T2 - Pilot Evidence Package

Status: completed on 2026-04-14

### Purpose

P7-T2 packages the P7-T1 pilot evidence so the run can be audited after the fact without relying on chat transcript memory.

### Evidence Package Created

Created:

- `phases/phase-7-pilot/EVIDENCE-PACKAGE-2026-04-14.md`

The package records:

- audit path
- evidence inventory
- artifact ownership map
- resulting knowledge changes
- resulting plan changes
- evidence gaps and limits
- next task

### Notes, Plans, Logs, And Knowledge Changes Captured

Notes captured:

- `PILOT-RUN-2026-04-14.md` owns the concrete run record.
- `EVIDENCE-PACKAGE-2026-04-14.md` owns the audit map for P7-T2.

Plans captured:

- `PLAN.md` marks P7-T1 and P7-T2 complete.
- `STATE.md` advances active work to P7-T3.
- `HANDOFF.md` resumes from P7-T3.

Logs captured:

- `05-system/logs/2026-04-14 Runtime Session - phase-7-pilot.md` owns runtime traces and action-audit entries for P7-T1 and P7-T2.
- `SESSION-LOG.md` owns project-control session chronology.

Resulting knowledge changes:

- Codex Brain can complete a bounded cross-session workflow from handoff to durable writeback without relying on chat memory.
- Phase 7 pilot work should use `gpt-5.4` with `high` reasoning by default.
- `extra-high` reasoning should be reserved for retrospective outputs that would change runtime, capability, model-routing, or self-evolution policy.
- P7 evidence needs both a run record and an evidence package.
- The relationship between project-control logs and canonical runtime logs needs explicit friction review in P7-T3.

### P7-T2 Finding

The P7-T1 pilot is now auditable from project artifacts alone. P7-T2 did not resolve every friction point; it deliberately preserved them for P7-T3, especially the artifact convention question, the dual-log-surface question, and whether approved Phase 6 workflows should become standalone capability notes.

## P7-T3 - Friction And Rescue Points

Status: completed on 2026-04-14

### Purpose

P7-T3 turns the observed weak spots from P7-T1 and P7-T2 into an explicit friction log before P7-T4 converts recurring friction into improvements.

### Friction Log Created

Created:

- `phases/phase-7-pilot/FRICTION-LOG-2026-04-14.md`

The log records:

- friction summary
- eight friction items
- severity
- observed artifact
- why each issue matters
- rescue used
- residual risk
- whether the item is a candidate for P7-T4

### Weak Spots Identified

- pilot-run artifact convention was undefined
- evidence package convention was undefined
- project-control logs and canonical runtime logs overlap
- approved Phase 6 workflows are defined in research rather than standalone capability notes
- rollback/correction is manual because the workspace is not a git repository
- pilot coverage was intentionally narrow
- continuity updates create stale-reference risk
- context loading grows quickly as phases accumulate

### Rescue Points Captured

- create missing artifact conventions locally when ownership is clear
- block external side effects unless capability preflight is complete
- separate project-control continuity from runtime action evidence
- record uncertainty and limits instead of upgrading them into claims
- use append-correction when exact rollback is unavailable
- run stale-reference searches after state advancement
- advance task state only after continuity files agree

### P7-T3 Finding

The pilot's weak spots are now explicit enough for improvement conversion. The highest-risk recurring friction is stale-reference risk across continuity files and overlap between project-control logs and runtime logs. The most implementation-relevant friction is that Phase 6 approved workflows should likely become standalone capability notes before external side-effect pilots.

## P7-T4 - Candidate Improvements

Status: completed on 2026-04-14

### Purpose

P7-T4 converts recurring friction from the integrated pilot into candidate improvements without silently changing durable runtime or capability policy.

### Improvement Package Created

Created:

- `phases/phase-7-pilot/IMPROVEMENTS-2026-04-14.md`

The package records:

- source friction IDs
- six candidate improvements
- linked requirements
- proposed owner/disposition
- expected value and effort
- whether the output is a phase upgrade candidate, backlog item, thread update, or rule proposal

### Structural Outputs

P7-T4 created or updated:

- `phases/phase-7-pilot/IMPROVEMENTS-2026-04-14.md`
- `backlog/pilot-friction-hardening.md`
- `phases/phase-7-pilot/UPGRADES.md`
- `threads/runtime-reasoning-and-capability-risk-routing.md`

### Candidate Improvements Captured

- standardize pilot-run and evidence-package templates
- codify project-control log versus runtime log ownership
- promote approved Phase 6 workflows into standalone capability notes before external side-effect pilots
- define concrete rollback baselines for local markdown writeback
- run a later external-capability pilot
- add an end-of-task continuity consistency checklist

### P7-T4 Finding

The integrated pilot produced actionable learning. The top candidates are reusable pilot/evidence templates, a log ownership boundary rule, standalone capability notes, and an end-of-task consistency checklist. None of these are approved durable behavior changes yet; they remain candidates, backlog items, thread notes, or upgrade proposals.
