# Phase 11 Upgrades

Status: completed
Phase: `Phase 11 - Durable Writeback, Logs, And Capability Records`

## Upgrade Candidates

### P11-UPG-001 - Structured Capability Schema Validation

- Source: capability notes are inspectable markdown records with frontmatter.
- Candidate: add strict schema validation for required headings and fields.
- Status: deferred

### P11-UPG-002 - Proposal Acceptance Flow

- Source: Phase 11 creates pending proposals but does not implement approval-to-write lifecycle.
- Candidate: add proposal accept/reject commands that link accepted writes back to proposal IDs.
- Status: deferred

### P11-UPG-003 - Snapshot Restore Command

- Source: applied writes create snapshots.
- Candidate: add a guarded restore command requiring confirmation.
- Status: deferred

### P11-UPG-004 - Continuity Check Expansion

- Source: continuity checker verifies state, handoff, phase files, and logs.
- Candidate: add stale task search, summary status validation, and session-log ordering checks.
- Status: deferred
