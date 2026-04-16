# Pilot Friction Hardening

Status: deferred
Created: 2026-04-14
Linked Requirements: `R11`, `R14`, `R16`, `R17`, `R19`
Source: `phases/phase-7-pilot/FRICTION-LOG-2026-04-14.md`

## Why It Matters

The Phase 7 pilot proved Codex Brain can complete a bounded handoff-to-writeback workflow, but it also exposed recurring operational friction:

- pilot and evidence artifact conventions were invented during the run
- project-control logs and runtime logs can drift
- approved Phase 6 workflows are not yet standalone capability notes
- rollback is weak without git metadata or snapshots
- only local markdown writeback was piloted
- continuity updates can leave stale references
- context loading can grow too broad

These are not blockers for the design-stage pilot, but they should be hardened before implementation or external side-effect pilots.

## Deferred Improvements

### Standalone Capability Notes

Create `05-system/capabilities/` notes for approved Phase 6 workflows before any external side-effect pilot.

Initial candidates:

- internal action-audit/log mutation
- GitHub read/triage
- GitHub draft outputs
- GitHub draft PR publish
- GitHub approved comments/reviews
- inbound webhook capture

### Local Writeback Rollback Baselines

Define how local markdown writeback can be corrected when the workspace is not a git repository.

Candidate approaches:

- append-only correction for low-risk changes
- pre-write snapshots for high-risk local writes
- optional git initialization or file snapshotting before implementation

### External-Capability Follow-Up Pilot

After standalone capability notes exist, run one low-risk external side-effect pilot.

Candidate pilot:

- GitHub read/triage plus draft-only output first
- draft PR publish only after explicit target, branch, verification, and rollback path are confirmed

## Why Deferred

P7-T4 should capture candidate improvements, not silently implement new runtime or capability policy.

These items affect runtime structure, capability governance, rollback behavior, or external side-effect coverage. They should be handled as follow-up implementation or decision work after Phase 7 closes.
