# Phase 14 Upgrades

Status: completed
Phase: `Phase 14 - External Capability Pilot And Deployment Hardening`

## Upgrade Candidates

### P14-UPG-001 - Stronger Private Access

- Source: deployment readiness blocks the local development token but Phase 10 still uses a static token model.
- Candidate: add stronger auth before broad VPS exposure.
- Status: deferred

### P14-UPG-002 - Deployment Smoke Command

- Source: deployment templates document smoke checks but the runtime does not yet run remote deployment checks.
- Candidate: add a command that checks a configured deployment URL and verifies log persistence.
- Status: deferred

### P14-UPG-003 - GitHub Connector Runtime Adapter

- Source: Phase 14 captures connector-provided GitHub evidence locally.
- Candidate: add a formal adapter boundary for connector payloads and result schemas.
- Status: deferred

### P14-UPG-004 - Draft PR Publish Guard

- Source: optional draft PR publish was correctly not run.
- Candidate: add a command that refuses to publish unless target, branch, scope, verification, and rollback fields are all present.
- Status: deferred
