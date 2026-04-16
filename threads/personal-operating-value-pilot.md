# Personal Operating Value Pilot

Status: open
Created: 2026-04-13
Linked Requirements: `R5`, `R12`, `R13`
Related Phases: Phase 4, Phase 7
Updated: 2026-04-13

## Why This Matters

Codex Brain's v1 emphasis is personal companion first, research second brain second, and founder copilot third.

The roadmap has strong knowledge and runtime phases, but the project still needs to prove that the system reduces personal operating friction rather than only producing clean artifacts.

## Current Position

Phase 4 defines daily sync, planning, active priorities, internal calendar-like artifacts, and reminder boundaries.

Phase 7 runs one real end-to-end pilot.

This thread keeps the value question visible across both phases:

- does daily sync help Mithun orient and act?
- does the priority surface improve decisions?
- do reminders reduce friction without becoming noise?
- does the pilot prove one real personal operating loop?

Pre-Phase-4 alignment added preference learning as a core value signal:

- does Codex Brain learn Mithun's preferences over time without overfitting one-off comments?
- does it distinguish observed signals, inferred preferences, and confirmed preferences?
- does it surface profile candidates for review instead of silently rewriting stable profile truth?
- does it notice repeated friction and propose useful workflow improvements?

## Preference Learning Guardrail

Preference learning should move through stages:

```text
observed signal
-> inferred preference candidate
-> repeated evidence or explicit confirmation
-> stable profile update
```

Daily notes and feedback captures can hold observed signals. Profile notes should hold stable operating context. If signals conflict, Codex Brain should record the conflict and ask Mithun rather than silently choosing the newest or strongest-sounding note.

Phase 4 should make this visible in the daily operating layer, but durable profile updates remain governed by Phase 2 update invariants and Phase 3 post-ingestion normalization.

## Questions To Resolve Later

- What daily or weekly artifact would Mithun actually keep using?
- What is the smallest pilot workflow that proves personal operating value?
- Which friction signals should be tracked during the pilot?
- What would make the system feel like a companion rather than a project-management wrapper?
- Which preference signals should daily sync collect by default?
- What level of repeated evidence is enough to propose a profile update?
- What reminder or follow-up behaviors should be treated as preferences rather than task settings?

## Not Blocking

This does not block Phase 2 or Phase 3.

It should be reopened during Phase 4 daily-sync design and Phase 7 pilot selection.
