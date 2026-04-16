# Phase 7 Context

Phase: `Phase 7 - Integrated Pilot And Retrospective`

## Purpose

Run one real end-to-end workflow and judge whether Codex Brain reduces friction in practice.

## Inputs

- `docs/foundation/intent.md`
- `REQUIREMENTS.md`
- `ROADMAP.md`
- `phases/phase-4-daily-sync/SUMMARY.md`
- `phases/phase-5-runtime/SUMMARY.md`
- `phases/phase-6-capabilities/SUMMARY.md`
- `phases/phase-6-capabilities/RESEARCH.md`

## Current Assumption

Phase 6 completed the capability governance layer. Phase 7 should choose one real workflow that exercises memory, interaction, planning, and one approved capability without broadening the autonomy boundary.

## Starting Boundary

The pilot should use an approved capability with a clear operational record.

Do not run a pilot that requires undefined external notifications, calendar mutation, deployment automation, autonomous research, external agent communication, or non-GitHub external API mutation unless a new capability record is approved first.

## Selected P7-T1 Pilot

Selected on 2026-04-14.

The first integrated pilot is the handoff-driven runtime/admin workflow that happened in the active session:

```text
read handoff -> recommend Phase 7 model route -> run P7-T1 -> write durable pilot evidence -> advance state
```

This pilot uses the approved internal action-audit/log mutation path from `API-W4` and produces only local markdown writes. It does not require external notifications, calendar mutation, deployment automation, autonomous research, external agent communication, GitHub publish/comment actions, or non-GitHub external API mutation.
