# Phase 13 Plan

Status: completed
Phase: `Phase 13 - Ingestion V0`

## Tasks

- `P13-T1` implement direct text capture - completed 2026-04-15
  - output: `capture` note creation path under `01-captures/`
- `P13-T2` implement markdown file ingestion - completed 2026-04-15
  - output: imported markdown capture/source path with upstream frontmatter preserved but not trusted
- `P13-T3` implement inbox review routing - completed 2026-04-15
  - output: `00-inbox/review/` and `00-inbox/unclassified/` paths
- `P13-T4` implement supported URL source intake stub - completed 2026-04-15
  - output: source note creation from caller-supplied converted markdown with `source_ref`
- `P13-T5` implement post-ingestion normalization proposals - completed 2026-04-15
  - output: proposal path from captures/sources to downstream owner types

## Verification Plan

- run the full test suite;
- ingest direct text and verify raw input preservation;
- ingest markdown and verify source frontmatter is preserved but separated from trusted runtime metadata;
- route ambiguous captures to review/unclassified inbox paths;
- create a URL-source intake note from already-converted markdown;
- create normalization proposals without mutating owner truth.

## Exit Gate

Passed on 2026-04-15: Codex Brain can ingest direct text and markdown safely into the durable markdown boundary.
