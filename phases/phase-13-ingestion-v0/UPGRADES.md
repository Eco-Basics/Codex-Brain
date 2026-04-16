# Phase 13 Upgrades

Status: completed
Phase: `Phase 13 - Ingestion V0`

## Upgrade Candidates

### P13-UPG-001 - Richer Classification Heuristics

- Source: markdown classification currently uses conservative route options and light source hints.
- Candidate: add better local classification without promoting ambiguous material automatically.
- Status: deferred

### P13-UPG-002 - Ingestion Failure Log

- Source: unreadable or unsupported files currently fail fast.
- Candidate: record failed ingestion attempts as local operational evidence.
- Status: deferred

### P13-UPG-003 - Batch Import

- Source: Phase 13 imports one file at a time.
- Candidate: add a governed batch import command with per-file results and failure isolation.
- Status: deferred

### P13-UPG-004 - Proposal Acceptance Integration

- Source: normalization proposals are created but not accepted or rejected by command.
- Candidate: connect proposal acceptance to Phase 11 governed writeback and snapshots.
- Status: deferred
