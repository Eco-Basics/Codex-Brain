# Phase 10 Upgrades

Status: completed
Phase: `Phase 10 - Private Chat Surface V0`

## Upgrade Candidates

### P10-UPG-001 - Stronger Authentication

- Source: Phase 10 uses a static token guard.
- Candidate: replace with stronger private access protection before public VPS exposure.
- Status: deferred

### P10-UPG-002 - Chat Session Index

- Source: session logs are written by date.
- Candidate: add an index of chat sessions, trace IDs, request classes, and routing logs.
- Status: deferred

### P10-UPG-003 - Better Message Rendering

- Source: response shell details are summarized in plain text.
- Candidate: add structured sections for route, artifacts, confirmations, and assumptions.
- Status: deferred

### P10-UPG-004 - Browser Smoke Test Automation

- Source: Phase 10 verifies HTTP behavior through unit tests and smoke commands.
- Candidate: add Playwright or equivalent browser-level tests when dependencies are allowed.
- Status: deferred
