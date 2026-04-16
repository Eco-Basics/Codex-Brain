# Phase 11 Research

Status: completed
Phase: `Phase 11 - Durable Writeback, Logs, And Capability Records`

## P11-T1 Standalone Capability Notes

Phase 11 created standalone capability notes under `05-system/capabilities/`.

Implemented records:

- `internal-action-audit-log-mutation`
- `local-markdown-writeback`
- `github-read-triage`
- `github-draft-output`
- `github-draft-pr-publish`
- `github-approved-comments-reviews`

The GitHub records make approved boundaries inspectable but do not execute external actions in Phase 11.

## P11-T2 Action-Audit Entry Generation

Action-audit generation lives in `runtime/codex_brain_runtime/action_audit.py`.

Action entries record:

- action ID;
- trigger;
- capability ID;
- approval basis;
- target path;
- guard checks;
- intended mutation;
- execution result;
- verification;
- rollback or correction path;
- proposal path;
- snapshot path;
- external side-effect status.

Action audit logs are local markdown files under `05-system/logs/`.

## P11-T3 Confirmation And Proposal Flow

Governed local writeback lives in `runtime/codex_brain_runtime/governed_writeback.py`.

The runtime creates a proposal instead of mutating the target when:

- risk is high or critical;
- the owner is unclear;
- a policy/control path is being changed at non-low risk;
- a capability record would be changed.

Proposals are written under `05-system/proposals/`.

## P11-T4 Rollback And Correction Baselines

Applied local writes create a pre-write snapshot when the target file exists.

Snapshots are written under `05-system/snapshots/`.

Dry-runs need no rollback. Proposal-created results leave the target unmodified.

Append-only corrections remain available through the existing writeback primitive.

## P11-T5 Continuity Checks

Continuity checks live in `runtime/codex_brain_runtime/continuity.py`.

The checker verifies:

- `STATE.md` contains the expected phase;
- `STATE.md` contains the expected task;
- `HANDOFF.md` contains the expected phase;
- `HANDOFF.md` contains the expected task;
- phase artifact files exist;
- runtime logs exist.

This gives closeout a scripted stale-reference detector.

## Runtime And Chat Integration

CLI additions:

- `capabilities`
- `governed-write`
- `continuity-check`

Chat API addition:

- `POST /api/writeback`

The chat writeback endpoint is token-gated and uses the same governed writeback function as the CLI.

## P11 Finding

Codex Brain now has the first implemented governance layer for local writes. A write request no longer jumps straight from response to filesystem mutation: it checks capability records, risk, ownership, confirmation, audit evidence, proposal requirements, and rollback baselines first.
