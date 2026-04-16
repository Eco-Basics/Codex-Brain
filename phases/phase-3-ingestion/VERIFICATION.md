# Phase 3 Verification

## Checks

- ingest one direct text note - passed for `P3-T1` on 2026-04-13
- ingest one markdown file - passed for `P3-T2` on 2026-04-13
- ingest one supported web URL - passed for `P3-T3` on 2026-04-13
- ingest one YouTube or X URL - passed for `P3-T4` on 2026-04-13 by defined YouTube and X artifact examples
- verify naming and source-link conventions - passed for `P3-T5` on 2026-04-13 by checking path examples, collision handling, and evidence-link rules
- verify post-ingestion normalization - passed for `P3-T6` on 2026-04-13 by checking cleanup, promotion, split, merge, correction, conflict, and archive rules
- test unsupported or malformed URL handling - passed for `P3-T3` on 2026-04-13 for generic web URLs
- confirm ingestion preserves the Phase 2 memory contract - passed for Phase 3 on 2026-04-13

## P3-T1 Verification

- checked direct pasted text routes to `type: capture`
- checked the default durable destination is `01-captures/`
- checked cleanup-needed captures route to `00-inbox/review/`
- checked consequential classification ambiguity routes to `00-inbox/unclassified/`
- checked frontmatter includes Phase 2 required fields for type, status, created, updated, source kind, captured date, recency, priority, and confidence
- checked the body template preserves original wording under `## Capture`
- checked the promotion boundary prevents silent conversion into tasks, profile facts, decisions, concepts, or synthesis
- checked the example direct text note lands at `01-captures/2026-04-13 follow-up actions in research notes.md`
- complete

## P3-T2 Verification

- checked markdown-file ingestion accepts `.md` and `.markdown` text files only
- checked self-authored or raw markdown drops route to `type: capture` in `01-captures/`
- checked external markdown documents route to `type: source` in `02-sources/`
- checked `source_kind: imported-markdown` and `source_ref` preserve the original file reference
- checked incompatible upstream frontmatter is preserved under `## Imported Frontmatter` instead of being trusted as active schema
- checked cleanup-needed imports route to `00-inbox/review/`
- checked consequential capture/source ambiguity routes to `00-inbox/unclassified/`
- checked minimum normalization preserves original markdown body and does not summarize, split, merge, or promote during initial ingestion
- checked the example imported markdown note lands at `02-sources/Article Notes.md`
- complete

## P3-T3 Verification

- checked supported web URLs route through Obsidian Web Clipper into `type: source`
- checked successful supported web clips land in `02-sources/`
- checked `source_kind: web` and `source_ref` preserve original URL provenance
- checked the template uses active Codex Brain frontmatter rather than arbitrary page metadata
- checked the body template preserves source context, description, clipped markdown content, and captured scope
- checked selection/highlight clips are marked as partial scope rather than full-source evidence
- checked review cases route to `00-inbox/review/`
- checked malformed, unreachable, unsupported, or empty-output URLs do not create misleading durable source notes
- checked YouTube and X links are deferred to `P3-T4`
- checked initial URL ingestion does not summarize, synthesize, split, merge, or promote the source
- complete

## P3-T4 Verification

- checked YouTube links route to `type: source` with `source_kind: youtube`
- checked X/Twitter status links route to `type: source` with `source_kind: x`
- checked both source-specific routes land in `02-sources/`
- checked Obsidian Web Clipper 1.4.0 includes a YouTube transcript UI in Reader
- checked YouTube source notes preserve URL, channel, published date, duration, description, transcript status, and transcript text when Web Clipper exposes it
- checked YouTube transcript absence, partial transcript, inaccessible transcript, or unreliable transcript routes to review or lowers confidence
- checked X source notes preserve URL, author, handle, post date, captured scope, post text, and quote/thread context when explicitly captured
- checked X thread, quote, reply, media, login, rate-limit, and dynamic rendering ambiguity routes to review or failure handling
- checked source-specific media handling does not create durable media-specific note types
- checked initial YouTube/X ingestion does not summarize, synthesize, split, merge, or promote the source
- complete

## P3-T5 Verification

- checked direct text captures keep the `01-captures/YYYY-MM-DD short-capture-title.md` shape
- checked markdown-file imports can route to capture or source names without trusting upstream frontmatter
- checked supported web URL sources use readable source titles while preserving original URLs in `source_ref`
- checked YouTube source names can use video title or channel disambiguation without treating video IDs as filename schema
- checked X source names use post/thread, handle, and date because X titles are absent or unstable
- checked filename normalization removes path-unsafe characters without changing source meaning
- checked collisions do not overwrite existing notes and route duplicate or ambiguous cases to review
- checked downstream notes link to internal capture or source notes as evidence rather than relying only on external URLs
- checked no source-specific folders, durable media-specific note types, or relationship metadata layers were introduced
- complete

## P3-T6 Verification

- checked normalization is defined as a second step after ingestion, not part of initial raw capture
- checked raw `capture` and `source` notes remain recoverable after cleanup, split, promotion, merge, correction, or archive work
- checked normalization triggers include explicit requests, review queues, classification queues, review dates, active work needs, high priority, duplicates, conflicts, stale claims, and broken provenance
- checked readiness rules require provenance, captured scope, recency, confidence, and output ownership before downstream promotion
- checked promotion rules map downstream outputs to Phase 2 canonical note types
- checked downstream notes link back to supporting captures, sources, research, decisions, daily notes, or prior synthesis
- checked origin notes add `## Outputs` only after downstream notes exist
- checked the workflow uses existing Phase 2 statuses and does not introduce a new `normalized` status
- checked inbox review and unclassified inbox processing preserve user-confirmation boundaries
- checked split, merge, dedupe, correction, conflict, review cadence, and archive rules preserve provenance
- checked consequential ambiguous classification, merge, correction, archive, or deletion choices still require Mithun confirmation
- complete

## Demo Or Walkthrough

- demo text capture - specified for `P3-T1` in `RESEARCH.md`
- demo markdown-file import - specified for `P3-T2` in `RESEARCH.md`
- demo URL capture - specified for `P3-T3` in `RESEARCH.md`
- demo YouTube/X capture - specified for `P3-T4` in `RESEARCH.md`
- demo naming and source-link examples - specified for `P3-T5` in `RESEARCH.md`
- demo post-ingestion normalization examples - specified for `P3-T6` in `RESEARCH.md`
- explain where successful and failed ingestion results appear
- handhold guide: how to capture an idea, article, or link

## Phase 3 Exit Gate

- first ingestion flows work without violating the memory contract - passed on 2026-04-13
- direct text, markdown-file, supported web URL, YouTube, and X ingestion boundaries are defined
- naming and source-link conventions preserve provenance consistently
- post-ingestion normalization prevents raw artifacts from staying raw forever by accident
- Phase 3 is ready to hand off to Phase 4
