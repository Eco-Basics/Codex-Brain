# Phase 8 Upgrades

Status: completed
Phase: `Phase 8 - V0 Runtime Foundation`

## Upgrade Candidates

### P8-UPG-001 - Structured Frontmatter Editing

- Source: Phase 8 markdown adapter deliberately preserves raw frontmatter without parsing YAML.
- Candidate: add structured frontmatter read/update support later if the runtime needs metadata edits.
- Boundary: do not add ad hoc YAML manipulation without tests that preserve comments, ordering, and unknown fields.
- Status: deferred

### P8-UPG-002 - Snapshot-Based Rollback

- Source: Phase 7 friction and Phase 8 writeback safety.
- Candidate: add pre-write snapshots for high-risk local markdown writes.
- Boundary: dry-run diff and append-correction are sufficient for Phase 8, but later consequential writes need stronger rollback evidence.
- Status: deferred

### P8-UPG-003 - Provider Registry File

- Source: `R19` and P5-T7 provider registry guidance.
- Candidate: add a runtime provider registry in Phase 9.
- Boundary: Phase 8 records the model route used for implementation but does not hardcode durable provider policy.
- Status: deferred to Phase 9

### P8-UPG-004 - CLI Output Schemas

- Source: Phase 8 JSON outputs are simple dictionaries.
- Candidate: formalize response schemas for health, manifest, and write results before the private chat surface consumes them.
- Status: deferred
