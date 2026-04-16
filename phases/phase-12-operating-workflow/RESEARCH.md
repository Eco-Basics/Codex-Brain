# Phase 12 Research

Status: completed
Phase: `Phase 12 - Operating Workflow V0`

## P12-T1 Start-Of-Day Sync

Start-of-day sync lives in `runtime/codex_brain_runtime/operating.py`.

The workflow prepares:

- `04-operating/daily/YYYY-MM-DD.md`;
- `05-system/indexes/Active Priorities.md`;
- `05-system/indexes/Schedule Outlook.md`;
- one-to-three reminder candidates from local markdown.

Missing safe operating surfaces are created through Phase 11 governed writeback, so action-audit evidence is left for local mutations.

## P12-T2 Priority Review

Priority review loads `05-system/indexes/Active Priorities.md`.

The workflow treats Active Priorities as a visibility index. Proposed priority refreshes are captured as proposal notes under `05-system/proposals/` instead of silently promoting visibility changes into durable owner truth.

## P12-T3 Reminder Review

Reminder review scans local operating markdown for simple reminder markers such as:

- `Reminder:`
- `Review after:`
- `Due:`
- `Follow up`
- `Waiting on`

The workflow returns at most three candidates in the primary response path and does not send external notifications.

## P12-T4 Task And Plan Update Proposals

Task and plan update requests are routed to proposal creation by default.

The proposal includes:

- target path;
- reason;
- proposed update;
- owner confirmation reminder.

This preserves Phase 5 and Phase 11 owner-truth boundaries.

## P12-T5 End-Of-Day Review

End-of-day review loads the daily note and writes a carry-forward proposal for review. It captures open-loop context without mutating task, plan, or project owner files silently.

## Runtime And Chat Integration

CLI addition:

- `operating start-day`
- `operating priority-review`
- `operating reminder-review`
- `operating task-plan-proposal`
- `operating end-day`

Chat API addition:

- `POST /api/operating`

The chat endpoint is token-gated and uses the same workflow functions as the CLI.

## P12 Finding

Codex Brain now has a local operating loop. The runtime can prepare a daily prompt, load priority and schedule context, surface bounded reminders, and route task or plan changes through proposals without adding external side effects.
