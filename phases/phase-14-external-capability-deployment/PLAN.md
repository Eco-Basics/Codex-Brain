# Phase 14 Plan

Status: completed
Phase: `Phase 14 - External Capability Pilot And Deployment Hardening`

## Tasks

- `P14-T1` deploy the private chat runtime to the VPS - completed 2026-04-16
  - output: deployment templates, service-owned `/opt/codex-brain` deployment, generated VPS-only token, and active systemd service
  - deployment decisions captured 2026-04-16: SSH tunnel, VPS `204.168.209.135`, root SSH on port `22`, existing repo path `/root/Codex-Brain`, generated production token, service/systemd permissions, durable project-local storage
  - final path decision: `/root/Codex-Brain` existed but was empty and `/root` is not readable by the service user, so the deployed app path is `/opt/codex-brain`
- `P14-T2` implement provider registry refresh - completed 2026-04-15
  - output: current runtime provider registry with `last_verified` metadata
- `P14-T3` implement GitHub read/triage integration - completed 2026-04-15
  - output: governed read-only GitHub triage evidence
- `P14-T4` run a draft-only GitHub pilot - completed 2026-04-15
  - output: local GitHub draft proposal without posting
- `P14-T5` optionally run a draft-PR publish pilot - intentionally skipped
  - reason: Mithun explicitly answered `Run draft PR publish pilot: no` on 2026-04-16

## Verification Plan

- run the full test suite;
- verify private runtime deployment readiness;
- refresh provider registry metadata without invoking provider APIs;
- run GitHub read/triage without mutation;
- create draft-only GitHub pilot output as a local proposal;
- verify systemd service state, localhost bind, auth gating, authenticated UI/API, and log persistence;
- do not run draft-PR publish pilot without explicit approval.

## Exit Gate

Passed on 2026-04-16. The runtime is privately deployed behind SSH tunnel access, provider refresh remains configuration-only, GitHub read/triage and draft-only pilot completed without mutation, and draft PR publishing remains intentionally skipped.
