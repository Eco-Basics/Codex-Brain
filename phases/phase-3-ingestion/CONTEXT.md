# Phase 3 Context

Phase: `Phase 3 - Ingestion And Normalization`

## Purpose

Make the first ingestion flows operational while preserving the markdown/text durable memory boundary and the Phase 2 knowledge contract.

## Inputs

- `docs/foundation/intent.md`
- `REQUIREMENTS.md`
- `ROADMAP.md`
- `phases/phase-2-knowledge-model/SUMMARY.md`
- `phases/phase-2-knowledge-model/RESEARCH.md`
- `backlog/later-ingestion-modalities.md`

## Current Assumption

Phase 2 defined the v1 knowledge contract. Phase 3 should now define how direct text, markdown files, supported web URLs, YouTube/X links, naming, source links, and post-ingestion normalization enter that contract without violating provenance or durable-memory update invariants.

## P3-T1 Context Update

Direct text-to-note ingestion is now defined in `RESEARCH.md`. Pasted or typed text lands as a `capture` in `01-captures/` by default, with inbox review and unclassified inbox paths reserved for cleanup needs or consequential classification ambiguity.

The important boundary is that initial ingestion preserves raw input; it does not silently promote text into tasks, profile facts, decisions, concepts, or synthesis. Later normalization may create those downstream notes, but they must link back to the capture.

## P3-T2 Context Update

Markdown-file ingestion is now defined in `RESEARCH.md`. Imported markdown is classified before placement: Mithun-authored or raw markdown drops land as `capture` in `01-captures/`, while external markdown documents and converted source material land as `source` in `02-sources/`.

The important boundary is that imported markdown files are already inside the markdown/text durable boundary, but their upstream structure is not automatically trusted. Codex Brain frontmatter becomes the active metadata, original upstream frontmatter is preserved in the body when present, and cleanup or classification uncertainty routes through inbox review or unclassified inbox.

## P3-T3 Context Update

Supported web URL ingestion is now defined in `RESEARCH.md`. Ordinary extractable web pages route through Obsidian Web Clipper into `source` notes in `02-sources/`, using `source_kind: web` and `source_ref` for the original URL.

The important boundary is that supported URL ingestion is source preservation, not automatic synthesis. Good clips become raw source notes, questionable clips go to inbox review, and failed or unsupported URLs should preserve the attempted URL and failure reason without creating misleading durable source notes.

## P3-T4 Context Update

YouTube and X link ingestion is now defined in `RESEARCH.md`. Both routes produce `source` notes in `02-sources/` with source-specific `source_kind` values: `youtube` for YouTube videos and `x` for X/Twitter status links.

The important boundary is that source-specific media platforms do not create source-specific durable note types. YouTube transcripts, descriptions, X post text, thread scope, quote context, and media limitations are captured inside source notes. Partial or fragile captures go to inbox review rather than being treated as clean evidence.

## P3-T5 Context Update

Naming and source-link conventions are now defined in `RESEARCH.md`. Ingested note filenames should stay human-readable and stable as Obsidian link targets, while provenance is carried through frontmatter, body context, and ordinary evidence links.

The important boundary is that filenames are not hidden schema. `source_kind`, `source_ref`, captured scope, and downstream evidence links preserve source identity; collisions route through deterministic disambiguation or inbox review without inventing source-specific folders or note types.

## P3-T6 Context Update

Post-ingestion normalization is now defined in `RESEARCH.md`. Normalization is the second step after ingestion: it cleans, reviews, splits, promotes, merges, corrects, or archives notes only while preserving raw capture/source evidence and downstream provenance links.

The important boundary is that normalization does not rewrite evidence into synthesis. It creates or updates the canonical note that owns each downstream job, links outputs back to the origin note, updates origin `## Outputs` only after outputs exist, and asks Mithun before consequential ambiguous classification, merge, correction, archive, or deletion choices.
