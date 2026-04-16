# Phase 7 Upgrades

Use this file for low-effort, high-value improvements discovered during the integrated pilot.

## Upgrade Ideas

### Standard Pilot And Evidence Templates

- Intent or requirement strengthened: `R11`, `R14`, `R16`
- Scenario improved: future pilots need to show what ran, what evidence exists, what changed, and how to audit it without inventing a new file shape each time.
- Proposed improvement: define reusable templates for pilot-run records, evidence packages, and verification walkthroughs.
- Expected value: high
- Expected effort: low
- Pull into current phase or defer: current phase candidate; convert into durable templates only with confirmation.

### Log Ownership Boundary Rule

- Intent or requirement strengthened: `R11`, `R14`, `R17`
- Scenario improved: project-control logs and runtime logs both mention session activity, but they should not drift or duplicate ownership.
- Proposed improvement: codify that `SESSION-LOG.md` owns project-control chronology while `05-system/logs/` owns runtime trace/action-audit evidence.
- Expected value: high
- Expected effort: low
- Pull into current phase or defer: current phase candidate; durable runtime rule should be confirmed later.

### End-Of-Task Continuity Checklist

- Intent or requirement strengthened: `R11`, `R14`, `R19`
- Scenario improved: task completion updates many files and can leave stale active-task references.
- Proposed improvement: add a compact checklist for state/handoff/plan/summary alignment, new artifact read-path inclusion, runtime-log presence, stale-reference search, and context-load pruning.
- Expected value: high
- Expected effort: low
- Pull into current phase or defer: current phase candidate; durable checklist should be confirmed later.

### Standalone Capability Notes Before External Pilots

- Intent or requirement strengthened: `R8`, `R17`
- Scenario improved: future external side-effect pilots need inspectable capability records rather than relying on long phase research sections.
- Proposed improvement: promote approved Phase 6 workflows into standalone `05-system/capabilities/` notes before running external side-effect pilots.
- Expected value: high
- Expected effort: medium
- Pull into current phase or defer: deferred; captured in `backlog/pilot-friction-hardening.md`.
