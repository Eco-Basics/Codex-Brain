# Phase 2 Summary

Status: completed

## Completed

- `P2-T1 - Define canonical note types` completed on 2026-04-13
- canonical v1 note types recorded in `RESEARCH.md`
- explicit non-types recorded to avoid role-specific, media-specific, and calendar-specific durable note families too early
- `P2-T2 - Define folder or namespace conventions` completed on 2026-04-13
- shallow numbered vault layout recorded in `RESEARCH.md`
- ambiguity handling added: classification conflicts go to `00-inbox/unclassified/` until Mithun categorizes or confirms them
- `P2-T3 - Define metadata conventions` completed on 2026-04-13
- flat YAML frontmatter conventions recorded in `RESEARCH.md`
- promoted durable notes now have required fields for type, status, source/provenance, recency, priority, and confidence
- `P2-T4 - Define task, plan, daily-note, and research-note relationships` completed on 2026-04-13
- relationship rules and examples recorded in `RESEARCH.md`
- planning and knowledge artifacts now have clear ownership boundaries
- `P2-T5 - Define update invariants for long-lived memory` completed on 2026-04-13
- update invariants recorded in `RESEARCH.md`
- Phase 2 exit gate passed: the knowledge contract is specific enough to support ingestion work

## Current Objective

- continue to `Phase 3 - Ingestion And Normalization`

## Remaining Open

- none for Phase 2
- next open work starts with `P3-T1 - Define direct text-to-note ingestion`

## Current Finding

The v1 knowledge model should use shared note types across all companion modes. Raw text lands as `capture`; converted external material lands as `source`; durable knowledge compounds through `entity`, `concept`, `synthesis`, and `research`; personal operating context uses `daily`, `profile`, `project`, `plan`, and `task`; operational control uses `decision`, `capability`, `log`, and `index`.

The v1 vault layout should be shallow and predictable: `00-inbox/`, `01-captures/`, `02-sources/`, `03-knowledge/`, `04-operating/`, `05-system/`, and `99-archive/`. Ambiguous notes should not be forced into a durable home; they should wait for Mithun confirmation.

The v1 metadata contract should be flat YAML frontmatter. Promoted durable notes should be filterable by canonical type, lifecycle status, source/provenance, recency, and priority. Inbox notes can remain incomplete, but classification uncertainty must be explicit.

The v1 relationship contract should use ordinary Obsidian links in note bodies. Daily notes surface the day, plans organize execution, tasks own actions, research notes own investigations, and durable knowledge notes own reusable understanding.

The v1 update contract protects long-lived memory from drift: raw evidence is preserved, provenance is required, recency is explicit, conflicts are represented before resolution, corrections preserve audit trail, merges preserve source paths, normalization cannot change meaning silently, and archival is preferred over deletion for durable context.
