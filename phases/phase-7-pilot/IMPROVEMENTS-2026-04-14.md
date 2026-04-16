# Phase 7 Candidate Improvements - 2026-04-14

Status: completed
Task: `P7-T4 - Convert recurring friction into candidate improvements`
Improvement package ID: `improvements-20260414-p7-pilot`
Source friction log: `friction-20260414-p7-pilot`

## Purpose

Convert recurring pilot friction into candidate improvements without silently changing durable runtime or capability policy.

This package records proposed improvements, where they should live next, and whether they are backlog items, thread updates, upgrade candidates, or rule proposals.

## Conversion Summary

P7-T4 converted eight friction items into six candidate improvements:

| Improvement ID | Source Friction | Type | Disposition |
| --- | --- | --- | --- |
| `P7-IMP-001` | `FRICTION-P7-001`, `FRICTION-P7-002` | rule proposal/template | phase upgrade candidate |
| `P7-IMP-002` | `FRICTION-P7-003` | rule proposal | phase upgrade candidate |
| `P7-IMP-003` | `FRICTION-P7-004` | backlog item | deferred implementation hardening |
| `P7-IMP-004` | `FRICTION-P7-005` | backlog item/rule proposal | deferred implementation hardening |
| `P7-IMP-005` | `FRICTION-P7-006` | backlog item | deferred future pilot |
| `P7-IMP-006` | `FRICTION-P7-007`, `FRICTION-P7-008` | rule proposal/checklist | phase upgrade candidate |

## Candidate Improvements

### P7-IMP-001 - Standardize Pilot Run And Evidence Package Templates

- Source friction: `FRICTION-P7-001`, `FRICTION-P7-002`
- Linked requirements: `R11`, `R14`, `R16`
- Proposed improvement: define reusable Phase 7 pilot templates for:
  - pilot run record
  - evidence package
  - verification walkthrough
- Expected value: future pilots can produce auditable evidence without inventing artifact shape each time.
- Expected effort: low
- Proposed owner: Phase 7 upgrade candidate
- Disposition: add to `phases/phase-7-pilot/UPGRADES.md`
- Status: candidate, not implemented as a durable rule yet

### P7-IMP-002 - Codify Project-Control Log Versus Runtime Log Ownership

- Source friction: `FRICTION-P7-003`
- Linked requirements: `R11`, `R14`, `R17`
- Proposed improvement: add an explicit ownership rule:
  - `SESSION-LOG.md` owns project-control chronology and session resume continuity.
  - canonical `05-system/logs/` notes own runtime traces, action-audit entries, guard checks, and rollback/correction evidence.
  - summaries may cross-link, but each log should avoid pretending to own the other's evidence.
- Expected value: reduces duplicate-log drift and makes audits easier.
- Expected effort: low
- Proposed owner: Phase 7 upgrade candidate, later runtime rule if accepted
- Disposition: add to `phases/phase-7-pilot/UPGRADES.md`
- Status: candidate, not implemented as a durable rule yet

### P7-IMP-003 - Promote Approved Phase 6 Workflows Into Standalone Capability Notes

- Source friction: `FRICTION-P7-004`
- Linked requirements: `R8`, `R17`
- Proposed improvement: create standalone `05-system/capabilities/` notes for approved Phase 6 workflows before external side-effect pilots.
- Initial candidates:
  - internal action-audit/log mutation
  - GitHub read/triage
  - GitHub publish draft PR
  - GitHub approved comments/reviews
  - inbound webhook capture
- Expected value: makes capability preflight inspectable without rereading long phase research sections.
- Expected effort: medium
- Proposed owner: backlog item
- Disposition: captured in `backlog/pilot-friction-hardening.md`
- Status: deferred candidate

### P7-IMP-004 - Define Concrete Rollback Baselines For Local Markdown Writeback

- Source friction: `FRICTION-P7-005`
- Linked requirements: `R11`, `R16`, `R17`
- Proposed improvement: define a lightweight rollback baseline for local markdown writebacks when no git repository exists.
- Candidate approaches:
  - pre-write section snapshots in runtime logs for high-risk local writes
  - append-only correction entries for low-risk writes
  - optional workspace git initialization or file snapshot mechanism before implementation
- Expected value: makes rollback/correction evidence more concrete.
- Expected effort: medium
- Proposed owner: backlog item and later runtime/capability rule proposal
- Disposition: captured in `backlog/pilot-friction-hardening.md`
- Status: deferred candidate

### P7-IMP-005 - Run A Later External-Capability Pilot

- Source friction: `FRICTION-P7-006`
- Linked requirements: `R11`, `R17`
- Proposed improvement: after standalone capability records exist, run a second pilot that exercises one approved external side-effect workflow, likely a low-risk GitHub read/draft or draft-PR publish path.
- Expected value: validates capability governance beyond local markdown writeback.
- Expected effort: medium
- Proposed owner: backlog item
- Disposition: captured in `backlog/pilot-friction-hardening.md`
- Status: deferred candidate

### P7-IMP-006 - Add End-Of-Task Continuity Consistency Checklist

- Source friction: `FRICTION-P7-007`, `FRICTION-P7-008`
- Linked requirements: `R11`, `R14`, `R19`
- Proposed improvement: define a compact end-of-task consistency checklist:
  - active task agrees across `STATE.md`, `HANDOFF.md`, `PLAN.md`, and `SUMMARY.md`
  - read path includes newly created run/evidence/friction/improvement artifacts
  - runtime log has trace/action entries when local writeback occurred
  - stale active-task references are searched before final response
  - context-loading list is pruned to required artifacts, not every historical artifact
- Expected value: reduces stale-reference drift and context bloat.
- Expected effort: low
- Proposed owner: Phase 7 upgrade candidate
- Disposition: add to `phases/phase-7-pilot/UPGRADES.md`
- Status: candidate, not implemented as durable runtime policy yet

## Structural Outputs Created

- `phases/phase-7-pilot/IMPROVEMENTS-2026-04-14.md`
- `backlog/pilot-friction-hardening.md`
- updated `phases/phase-7-pilot/UPGRADES.md`

## P7-T4 Finding

The pilot produced actionable learning. The top improvements are:

1. add reusable pilot/evidence templates
2. codify log ownership boundaries
3. create standalone capability notes before external side-effect pilots
4. add an end-of-task consistency checklist

These are candidates, not silently approved behavior changes. Implementation or durable policy changes still require the normal owner, evidence, and confirmation rules.

## P7-T4 Result

P7-T4 is complete. Phase 7 now has structural candidate improvements from the pilot.
