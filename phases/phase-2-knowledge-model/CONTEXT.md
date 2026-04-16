# Phase 2 Context

Phase: `Phase 2 - Requirements And Knowledge Model`

## Purpose

Define the Codex Brain knowledge model, note taxonomy, and durable-memory invariants so Obsidian-backed memory compounds without drifting.

## Inputs

- `docs/foundation/intent.md`
- `REQUIREMENTS.md`
- `ROADMAP.md`
- `phases/phase-1-intent-revalidation/SUMMARY.md`
- `phases/phase-1-intent-revalidation/RESEARCH.md`
- `threads/personal-operating-value-pilot.md`

## Current Assumption

Phase 1 validated the core intent and added explicit memory-invariant requirement `R16`. Phase 2 turned that requirement into a concrete vault and memory contract before ingestion work expanded.

## P2-T1 Context Update

Canonical note types are now defined in `RESEARCH.md`. The important design choice is that v1 does not create separate durable note types for role modes, media formats, or external calendar concepts. Those concerns should be handled by metadata, ingestion rules, relationships, or later runtime behavior rather than by multiplying note families.

## P2-T2 Context Update

Folder and namespace conventions are now defined in `RESEARCH.md`. The layout uses shallow numbered namespaces: inbox, captures, sources, knowledge, operating, system, and archive.

Ambiguous classification is a first-class workflow: if a note could reasonably belong to multiple canonical types and the classification matters, put it in `00-inbox/unclassified/` and ask Mithun to categorize it or confirm the proposed classification before promotion.

## P2-T3 Context Update

Metadata conventions are now defined in `RESEARCH.md`. Promoted durable notes use flat YAML frontmatter with required fields for `type`, `status`, creation/update dates, source/provenance, recency, priority, and confidence.

Inbox notes can carry incomplete metadata, but uncertainty must be explicit. Notes in `00-inbox/unclassified/` use `status: needs-classification` plus classification candidates and a question for Mithun before promotion.

## P2-T4 Context Update

Task, plan, daily-note, and research-note relationships are now defined in `RESEARCH.md`. The relationship model uses ordinary Obsidian links in note bodies rather than complex graph metadata.

The key boundary is ownership: daily notes surface the day, plans organize execution, tasks own actions, research notes own investigations, and durable knowledge notes own reusable understanding. Links connect these artifacts without collapsing their responsibilities.

## P2-T5 Context Update

Update invariants are now defined in `RESEARCH.md`. Long-lived memory updates must preserve provenance, make recency explicit, represent conflicts before resolving them, correct without deleting useful history, merge only with source paths preserved, normalize without changing meaning, and archive instead of deleting durable context by default.

Phase 2 is complete. The knowledge contract is specific enough to support Phase 3 ingestion and normalization work.
