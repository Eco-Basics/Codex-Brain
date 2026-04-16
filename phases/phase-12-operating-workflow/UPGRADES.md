# Phase 12 Upgrades

Status: completed
Phase: `Phase 12 - Operating Workflow V0`

## Upgrade Candidates

### P12-UPG-001 - Structured Reminder Metadata

- Source: reminder review currently detects simple markdown markers.
- Candidate: add structured reminder fields with `Last surfaced`, cadence, and owner links.
- Status: deferred

### P12-UPG-002 - Proposal Acceptance Flow Integration

- Source: priority, task/plan, and end-of-day workflows create proposals but do not accept them.
- Candidate: connect proposals to a guarded accept/reject command with audit links.
- Status: deferred

### P12-UPG-003 - Schedule Source Integration

- Source: schedule outlook is local markdown only.
- Candidate: ingest already-approved schedule summaries without mutating external calendars.
- Status: deferred

### P12-UPG-004 - Operating UI Controls

- Source: `/api/operating` exists, but the browser UI does not yet expose dedicated buttons for each workflow.
- Candidate: add explicit private chat controls for start day, review reminders, and end day.
- Status: deferred
