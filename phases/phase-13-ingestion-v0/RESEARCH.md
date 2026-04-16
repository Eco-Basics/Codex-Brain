# Phase 13 Research

Status: completed
Phase: `Phase 13 - Ingestion V0`

## P13-T1 Direct Text Capture

Direct text ingestion lives in `runtime/codex_brain_runtime/ingestion.py`.

The workflow preserves raw user text in a `capture` note by default:

- folder: `01-captures/`;
- type: `capture`;
- status: `raw`;
- source kind: `self`;
- body section: `## Capture`.

The workflow rejects empty input and does not promote text into tasks, decisions, profile facts, concepts, or synthesis during initial ingestion.

## P13-T2 Markdown File Ingestion

Markdown-file ingestion accepts local `.md` and `.markdown` files.

The workflow:

- reads the imported markdown as text;
- splits upstream frontmatter when present;
- writes trusted Codex Brain frontmatter at the top;
- preserves upstream frontmatter under `## Imported Frontmatter`;
- preserves imported body under `## Imported Markdown`;
- classifies into `capture`, `source`, inbox review, or unclassified inbox.

Imported upstream frontmatter is evidence, not trusted runtime schema.

## P13-T3 Inbox Review Routing

Ingestion can route uncertain material to:

- `00-inbox/review/` when the type is probably known but cleanup, splitting, dedupe, or provenance repair is needed;
- `00-inbox/unclassified/` when the canonical type is ambiguous and the distinction affects durable truth.

Unclassified notes use `status: needs-classification`, classification candidates, and a question rather than forcing durable placement.

## P13-T4 Supported URL Source Intake Stub

The URL source stub creates a `source` note from already-converted markdown or Web Clipper output.

The workflow requires:

- caller-provided markdown content;
- `source_ref`;
- a title or derivable markdown heading.

It does not fetch the URL, convert HTML, call a browser extension, or mutate any external service.

## P13-T5 Post-Ingestion Normalization Proposals

Post-ingestion normalization writes proposal notes under `05-system/proposals/`.

The workflow records:

- source capture or source path;
- intended destination type;
- reason;
- proposed markdown update.

It does not directly create tasks, concepts, decisions, research, synthesis, or profile facts from ingested material.

## Runtime And Chat Integration

CLI addition:

- `ingest text`
- `ingest markdown-file`
- `ingest url-source`
- `ingest normalize-proposal`

Chat API addition:

- `POST /api/ingest`

The chat endpoint is token-gated and uses the same ingestion functions as the CLI.

## P13 Finding

Codex Brain can now bring direct text and markdown into the vault safely. Ingestion preserves raw evidence, makes ambiguity explicit, distrusts upstream metadata by default, and routes promotion through proposals instead of hidden durable truth changes.
