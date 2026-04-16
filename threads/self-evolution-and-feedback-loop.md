# Self-Evolution And Feedback Loop

Status: open
Created: 2026-04-13
Linked Requirements: `R12`, `R14`, `R16`, `R17`
Related Phases: Phase 4, Phase 6, Phase 7

## Why This Matters

Codex Brain should be able to improve based on Mithun's feedback about the project and the companion experience. That feedback should be captured from within the project context, evaluated, and turned into visible proposed changes.

The goal is self-evolution through explicit approval, not hidden self-modification.

## Current Position

The project already has durable memory, ingestion, and normalization rules. Feedback about Codex Brain itself can now use those rules:

1. capture feedback as raw evidence
2. normalize it into project feedback, evaluator notes, decisions, tasks, upgrades, or backlog items
3. preserve links back to the original feedback
4. require approval before consequential roadmap, memory-contract, capability, or behavior changes

## Proposed Loop

```text
feedback from Mithun
-> capture or daily note signal
-> evaluator review
-> proposed upgrade, backlog item, decision, task, or research note
-> Mithun approval when consequential
-> project artifact update
-> session log and handoff update
```

## Boundaries

- Codex Brain may critique its own workflows and project artifacts.
- Codex Brain may propose changes to roadmap, phase scope, memory contracts, runtime behavior, and capability boundaries.
- Codex Brain should not silently change its own durable operating rules.
- Feedback should not bypass the Phase 2 update invariants or Phase 3 normalization workflow.
- Consequential changes require a visible decision, accepted proposal, or explicit Mithun instruction.

## Candidate Evaluator Outputs

- `decision` note when a durable choice is made
- `task` note when work is executable
- `research` note when the improvement needs investigation
- `project` or `plan` update when scope or sequence changes
- `backlog` item when valuable but deferred
- `UPGRADES.md` entry when a phase-specific improvement is low-effort and high-value
- `SESSION-LOG.md` and `HANDOFF.md` updates when state changes

## Phase 4 Relevance

Daily notes should be able to capture:

- project friction
- repeated workflow pain
- feedback from Mithun about Codex Brain behavior
- places where the companion failed to stay useful
- ideas for improving the current phase

Those signals should remain candidates until normalized. They should not silently rewrite project truth or profile truth.

## Questions To Resolve Later

- What should the evaluator note template look like?
- Should evaluator reviews happen daily, weekly, or only on request?
- What changes are low-risk enough for direct application?
- What changes require a decision note?
- How should evaluator recommendations be scored or prioritized?
- Should evaluator runs use a stronger model by default?

## Not Blocking

This does not block `P4-T1`, but `P4-T1` should leave room for daily feedback and friction capture.
