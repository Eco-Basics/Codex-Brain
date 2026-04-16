# Phase 3 Research

## Sources To Review

- `docs/foundation/intent.md`
- `REQUIREMENTS.md`
- `ROADMAP.md`
- `phases/phase-2-knowledge-model/RESEARCH.md`
- `phases/phase-2-knowledge-model/SUMMARY.md`

## Research Focus

- direct text-to-note ingestion
- markdown-file ingestion
- URL-to-markdown ingestion for supported web URLs
- YouTube and X link handling
- naming and source-link conventions
- post-ingestion normalization into the Phase 2 knowledge model

## P3-T1 Direct Text-To-Note Ingestion

Date: 2026-04-13

### Decision

Direct text ingestion should create a `capture` note by default. The purpose of this path is to preserve Mithun's raw or lightly cleaned input as recoverable evidence, not to silently turn the input into synthesized truth, a profile fact, a task, or a project update.

The default durable destination is `01-captures/`. Use inbox only when the note is not ready to be treated as correctly classified durable memory:

- use `00-inbox/review/` when the input is clearly a capture but needs cleanup, splitting, deduplication, transcription repair, or provenance repair before promotion
- use `00-inbox/unclassified/` when the input could reasonably be more than one canonical type and the placement affects durable truth
- ask Mithun to categorize or confirm the proposed classification before promoting consequential ambiguous input

### Input Scope

This ingestion path covers:

- pasted thoughts, typed notes, and plain text snippets from Mithun
- speech-to-text output that has already become text
- manually authored markdown pasted directly into the system
- conversation excerpts that Mithun asks to preserve as a note

This ingestion path does not cover:

- markdown files imported from disk; that belongs to `P3-T2`
- URL clipping or source conversion; that belongs to `P3-T3` and `P3-T4`
- automatic promotion into concepts, profile notes, tasks, decisions, or synthesis; that belongs to post-ingestion normalization
- non-text source conversion such as images, documents, screenshots, or audio files

Inline links inside pasted text may remain in the capture body, but their presence does not make the note a `source`. URL-to-markdown conversion is a separate source-ingestion path.

### Routing Rules

1. Receive direct text plus any optional title, context, priority, recency, or requested destination.
2. Reject empty or whitespace-only input without creating a note.
3. Classify the intake minimally:
   - if it is direct raw or lightly cleaned text, route to `capture`
   - if it is clearly a capture but needs cleanup before durable use, route to inbox review
   - if canonical type is genuinely ambiguous and consequential, route to unclassified inbox
4. Preserve the original wording. Formatting cleanup may remove accidental wrapping or surrounding chat noise, but meaning must not change.
5. Create the note using the metadata shape below.
6. Add body links only when upstream or downstream context is already known.
7. Do not overwrite an existing note. If a filename collision occurs, add a short uniqueness suffix until `P3-T5` defines the broader naming convention.
8. Return or record the final path so the capture can be reviewed, promoted, or linked later.

### Storage Convention

Default folder:

```text
01-captures/
```

Default filename shape:

```text
YYYY-MM-DD short-capture-title.md
```

The short title should come from an explicit user title when available. Otherwise, derive it from the first meaningful line using a concise natural-language phrase. Keep this convention light until `P3-T5` defines project-wide naming and source-link rules.

### Default Capture Frontmatter

Use this shape for a direct text capture that is ready to land in `01-captures/`:

```yaml
type: capture
status: raw
created: 2026-04-13
updated: 2026-04-13
source_kind: self
captured: 2026-04-13
recency: current
review_after: 2026-04-20
priority: normal
confidence: high
```

Field defaults:

- `source_kind: self` for direct text from Mithun
- `source_kind: conversation` when preserving an excerpt from an interaction, with `source_ref` describing the conversation or upstream artifact
- `status: raw` for durable captures that preserve the input without implying synthesis
- `recency: current` when the note concerns active projects, priorities, preferences, or operating context
- `recency: evergreen` when the text is clearly timeless reference material
- `recency: unknown` and `confidence: medium` when the system cannot infer recency safely
- `priority: normal` unless Mithun or the surrounding context makes attention level clear
- `confidence: high` for capture fidelity, not truth of claims inside the capture
- `confidence: medium` when speech-to-text, excerpt boundaries, or cleanup uncertainty may affect fidelity

Use `review_after` for `current` and `time-bound` captures unless there is a clear reason that review would not be useful.

### Inbox Review Frontmatter

Use this shape when the note is a capture but should not be promoted directly because cleanup is still needed:

```yaml
type: capture
status: needs-review
created: 2026-04-13
updated: 2026-04-13
source_kind: self
captured: 2026-04-13
recency: current
review_after: 2026-04-20
priority: normal
confidence: medium
review_reason: "Needs splitting before promotion."
```

Common review reasons:

- pasted text combines multiple unrelated notes
- speech-to-text confidence is uncertain
- title or boundaries are unclear
- the capture appears to duplicate an existing note but the merge target is not obvious
- provenance is missing for a conversation excerpt

### Unclassified Inbox Frontmatter

Use this shape only when the canonical type is ambiguous, not merely because the content later might produce several outputs:

```yaml
status: needs-classification
created: 2026-04-13
updated: 2026-04-13
source_kind: self
captured: 2026-04-13
priority: normal
confidence: low
classification_candidates:
  - capture
  - decision
classification_question: "Should this be preserved as a raw capture or recorded as a decision?"
```

### Body Template

Default capture body:

```markdown
# Short Capture Title

## Capture

<pasted text>

## Context

- Intake path: direct text

## Outputs

- None yet.
```

If cleanup changes anything beyond whitespace, preserve the original input separately:

```markdown
## Raw Input

<original pasted text>

## Cleaned Capture

<lightly cleaned text>
```

Use `## Outputs`, `## Promoted To`, or `## Open Loops` only when downstream notes or tasks already exist. Do not invent downstream links during initial capture just because the text seems actionable.

### Promotion Boundary

Initial direct text ingestion stops at capture unless Mithun explicitly requested another operation and the destination is unambiguous. A capture may later support:

- a `task` when it contains a concrete follow-up
- a `profile` update when it confirms stable personal operating context
- a `concept`, `entity`, `synthesis`, or `research` note when it contains reusable knowledge
- a `decision` when it records a durable choice with rationale

Those promotions must preserve a link back to the capture. The capture should not be destructively rewritten into the downstream note.

### Example

Input:

```text
Codex Brain should not bury follow-up actions inside research notes. Research can generate tasks, but tasks need their own action state.
```

Result:

```text
01-captures/2026-04-13 follow-up actions in research notes.md
```

```markdown
---
type: capture
status: raw
created: 2026-04-13
updated: 2026-04-13
source_kind: self
captured: 2026-04-13
recency: current
review_after: 2026-04-20
priority: normal
confidence: high
---

# Follow-Up Actions In Research Notes

## Capture

Codex Brain should not bury follow-up actions inside research notes. Research can generate tasks, but tasks need their own action state.

## Context

- Intake path: direct text

## Outputs

- None yet.
```

Later normalization could create or link a task or synthesis note, but the original capture remains recoverable.

### Anti-Patterns

- storing pasted text directly as `concept`, `profile`, `task`, or `synthesis` without preserving the capture
- treating a capture as verified truth because it came from a trusted person
- using URL presence inside pasted text as a reason to create a `source` note
- removing raw phrasing during cleanup without keeping the original recoverable
- forcing ambiguous classification instead of using `00-inbox/unclassified/`
- leaving cleanup-needed text in `01-captures/` without `needs-review` metadata
- creating a new folder or note type for speech-to-text, chat snippets, or pasted markdown

### Outcome

`P3-T1` is complete. Pasted direct text has a defined intake path, default folder, metadata shape, body template, inbox fallback, and promotion boundary that preserve the Phase 2 memory contract.

### Intent Summary

Direct text ingestion exists to preserve Mithun's own words as raw evidence before the system interprets them. The intent is to keep the original signal recoverable, so later tasks, profile updates, decisions, concepts, or synthesis can compound from evidence instead of replacing it.

## P3-T2 Markdown-File Ingestion

Date: 2026-04-13

### Decision

Markdown-file ingestion should import an existing `.md` or `.markdown` file into the vault without treating the upstream file's structure as automatically trusted Codex Brain schema.

The imported file already satisfies the durable memory boundary because it is markdown/text. The ingestion job is therefore not source conversion; it is classification, provenance capture, metadata normalization, and safe placement.

There are two default durable routes:

- Mithun-authored markdown, raw notes, exported personal notes, and markdown drops route to `capture` in `01-captures/`
- external markdown documents, converted articles, transcripts, clipped pages, book excerpts, and other imported source material route to `source` in `02-sources/`

Use inbox only when safe durable placement is not yet possible:

- use `00-inbox/review/` when the file type is probably known but needs cleanup, frontmatter repair, splitting, deduplication, encoding repair, or provenance repair
- use `00-inbox/unclassified/` when the file could reasonably be a `capture` or `source`, or another canonical type, and the distinction affects durable truth
- ask Mithun to categorize or confirm the proposed classification before promoting consequential ambiguous imports

### Input Scope

This ingestion path covers:

- local `.md` and `.markdown` files
- exported markdown notes from another tool
- manually authored markdown files from Mithun
- markdown files produced by an upstream converter outside the immediate URL clipper flow
- markdown documents whose source path, title, or surrounding context is available

This ingestion path does not cover:

- pasted markdown text; that belongs to the direct text path from `P3-T1`
- URL-to-markdown clipping initiated from a URL; that belongs to `P3-T3` and `P3-T4`
- non-markdown documents such as PDF, DOCX, HTML, images, audio, or video
- automatic promotion into project, task, decision, concept, entity, profile, research, or synthesis notes
- trusting arbitrary upstream YAML frontmatter as already compliant with Codex Brain metadata

### Validation Rules

1. Accept only readable text files with `.md` or `.markdown` extensions.
2. Reject empty or whitespace-only files without creating a note.
3. Detect binary or unreadable encoding failures and route the failed import to an ingestion log or later failure handling; do not create a misleading durable note.
4. Preserve the imported markdown body. Normalization may add Codex Brain metadata and wrapper headings, but it must not silently change meaning.
5. Preserve the original path or source description in `source_ref`.
6. Preserve upstream frontmatter when present, but do not leave it as the active top-level frontmatter unless it already matches the Codex Brain metadata contract.

### Routing Rules

1. Receive the file plus optional title, source description, source kind, priority, recency, and desired classification.
2. Parse enough structure to identify:
   - filename and extension
   - first heading or title
   - whether upstream YAML frontmatter exists
   - whether the file appears self-authored or externally sourced
3. Classify the import:
   - `capture` when it is Mithun-authored, a raw markdown drop, a personal note export, or direct markdown intended as raw evidence
   - `source` when it represents external material or a converted document whose upstream identity matters
   - inbox review when classification is likely but cleanup or provenance is incomplete
   - unclassified inbox when the canonical type is ambiguous and consequential
4. Create Codex Brain frontmatter at the top of the imported note.
5. Preserve original frontmatter under `## Imported Frontmatter` when present and not directly adopted.
6. Preserve the original markdown content under `## Imported Markdown` unless the file already has a clean single-heading body that can be left in place without confusing provenance.
7. Add `## Context` with the intake path and source file reference.
8. Add `## Outputs` with `None yet.` unless downstream notes are created during a separate normalization step.
9. Do not overwrite an existing note. If a filename collision occurs, add a short uniqueness suffix until `P3-T5` defines the broader naming convention.
10. Return or record the final path so the import can be reviewed, promoted, or linked later.

### Storage Convention

Default capture import folder:

```text
01-captures/
```

Default source import folder:

```text
02-sources/
```

Inbox fallback folders:

```text
00-inbox/review/
00-inbox/unclassified/
```

Default filename shapes:

```text
YYYY-MM-DD short-import-title.md
Source Title.md
```

Use the date-prefixed capture shape for self-authored or raw imported notes when no stable title exists. Use a human-readable source title for imported source material when available. Keep collision handling light until `P3-T5` defines the full naming and source-link convention.

### Capture Import Frontmatter

Use this shape when the imported markdown is self-authored or a raw markdown drop:

```yaml
type: capture
status: raw
created: 2026-04-13
updated: 2026-04-13
source_kind: imported-markdown
source_ref: "C:/path/to/original-note.md"
captured: 2026-04-13
recency: current
review_after: 2026-04-20
priority: normal
confidence: medium
```

Use `confidence: high` only when the source, title, and classification are clear. Use `confidence: medium` by default because imported files often carry unknown context, partial exports, or tool-specific formatting.

### Source Import Frontmatter

Use this shape when the imported markdown represents external source material:

```yaml
type: source
status: raw
created: 2026-04-13
updated: 2026-04-13
source_kind: imported-markdown
source_ref: "C:/path/to/imported-source.md"
captured: 2026-04-13
source_date: 2026-04-10
recency: time-bound
review_after: 2026-05-13
priority: normal
confidence: medium
```

Use `source_date` only when the file or import context provides a credible original publication, event, or creation date. If source provenance is weak, use `source_kind: unknown`, `confidence: low`, and inbox review rather than inventing a source.

### Inbox Review Frontmatter

Use this shape when the import is probably a capture or source but needs cleanup before durable use:

```yaml
type: source
status: needs-review
created: 2026-04-13
updated: 2026-04-13
source_kind: imported-markdown
source_ref: "C:/path/to/imported-source.md"
captured: 2026-04-13
recency: unknown
priority: normal
confidence: low
review_reason: "Imported frontmatter is incompatible with the Codex Brain metadata contract."
```

Common review reasons:

- upstream frontmatter conflicts with Codex Brain fields
- source path or source identity is missing
- file contains multiple unrelated notes and needs splitting
- file appears partially exported or truncated
- duplicate or merge target is likely but not obvious
- encoding or formatting cleanup may affect meaning

### Unclassified Inbox Frontmatter

Use this shape when durable type cannot be chosen safely:

```yaml
status: needs-classification
created: 2026-04-13
updated: 2026-04-13
source_kind: imported-markdown
source_ref: "C:/path/to/import.md"
captured: 2026-04-13
priority: normal
confidence: low
classification_candidates:
  - capture
  - source
classification_question: "Is this Mithun-authored raw material or an imported external source?"
```

### Body Template

Default imported markdown body:

````markdown
# Imported Markdown Title

## Context

- Intake path: markdown file
- Original file: C:/path/to/import.md

## Imported Frontmatter

```yaml
<original frontmatter, if present>
```

## Imported Markdown

<original markdown body>

## Outputs

- None yet.
````

If the imported file has no upstream frontmatter, omit `## Imported Frontmatter`.

### Normalization Rule

Markdown-file ingestion performs only minimum structural normalization:

- replace or add top-level Codex Brain frontmatter
- preserve original upstream frontmatter in the body when it cannot be safely adopted
- preserve original markdown content and heading text
- add context and output sections for reviewability
- repair only obvious formatting damage that does not change meaning
- do not split, summarize, merge, promote, or rewrite the imported file during initial ingestion unless Mithun explicitly requested that operation and the target is unambiguous

Post-ingestion normalization may later split a broad import, promote conclusions, create tasks, or update synthesis, but those downstream artifacts must link back to the imported `capture` or `source`.

### Example

Input file:

```text
C:/imports/article-notes.md
```

Imported content:

```markdown
---
title: Article Notes
url: https://example.com/article
---

# Article Notes

This article argues that markdown memory works best when source evidence is preserved separately from synthesis.
```

Result:

```text
02-sources/Article Notes.md
```

````markdown
---
type: source
status: raw
created: 2026-04-13
updated: 2026-04-13
source_kind: imported-markdown
source_ref: "C:/imports/article-notes.md"
captured: 2026-04-13
recency: current
review_after: 2026-04-20
priority: normal
confidence: medium
---

# Article Notes

## Context

- Intake path: markdown file
- Original file: C:/imports/article-notes.md

## Imported Frontmatter

```yaml
title: Article Notes
url: https://example.com/article
```

## Imported Markdown

# Article Notes

This article argues that markdown memory works best when source evidence is preserved separately from synthesis.

## Outputs

- None yet.
````

The imported source can later support a concept, research note, decision, or synthesis, but the imported source note remains recoverable.

### Anti-Patterns

- treating any markdown file as clean Codex Brain durable schema because it has YAML frontmatter
- stripping upstream frontmatter without preserving it
- importing an external article as `capture` when it should be source-backed material
- importing a Mithun-authored raw markdown drop as `source` just because it came from disk
- splitting or summarizing an imported file during initial ingestion without preserving the original import
- inventing source-specific folders for markdown exports from particular tools
- using filename alone as proof of source identity when provenance is weak

### Outcome

`P3-T2` is complete. Markdown-file ingestion now has a defined import path, validation rules, capture/source routing, frontmatter normalization, inbox fallback, body template, and minimum normalization rule that preserve the Phase 2 memory contract.

### Intent Summary

Markdown-file ingestion exists to make existing markdown usable without making the vault messy. The intent is not to trust every imported file as already clean memory, but to preserve its content, capture provenance, classify it as capture or source, and keep later synthesis accountable to the imported artifact.

## P3-T3 URL-To-Markdown Ingestion For Supported Web URLs

Date: 2026-04-13

### Decision

Supported web URL ingestion should use Obsidian Web Clipper as the default URL-to-markdown conversion path. The durable note created by this path is a `source` note in `02-sources/` because it represents external web material converted into markdown before entering long-lived memory.

This path should run without per-item confirmation for supported web URLs, but it should not pretend every URL is supported. A URL is supported only when the clipper can produce usable markdown content with enough source identity to preserve provenance.

The initial clipped note is preserved evidence. It may later support concepts, entities, research, decisions, tasks, or synthesis, but those downstream notes must link back to the clipped source. The clipped source should not be replaced by a summary.

### Current Obsidian Web Clipper Facts

The official Obsidian Web Clipper documentation currently matters for this contract:

- Web Clipper saves web content to an Obsidian vault through browser extension flows.
- The clipper extracts page data according to a template.
- By default, it attempts to extract the main article content and exclude unrelated page elements.
- Selection or highlights can override the default captured content.
- Templates can define behavior, folder, properties, note content, variables, and automatic triggers.
- `{{content}}` returns article content, highlights, or selection in Markdown format.
- `{{title}}`, `{{url}}`, `{{author}}`, `{{published}}`, `{{site}}`, `{{domain}}`, `{{description}}`, and related variables can populate source metadata and note body.
- Images are linked to their web URLs by default rather than downloaded automatically.

Official references checked:

- `https://obsidian.md/clipper`
- `https://obsidian.md/help/web-clipper/templates`
- `https://obsidian.md/help/web-clipper/variables`
- `https://obsidian.md/help/web-clipper/filters`

### Supported URL Boundary

Supported for `P3-T3`:

- ordinary web articles, blog posts, documentation pages, reference pages, and readable HTML pages
- pages where Web Clipper can extract non-empty markdown content using `{{content}}`
- pages where the source URL and title are available
- pages where selection or highlights intentionally define the captured scope
- pages where a custom template or URL-triggered template can reliably capture the main content

Not supported for `P3-T3`:

- YouTube and X links; those belong to `P3-T4`
- pages that require login, account state, or paywall access when the clipper output cannot preserve usable content
- pages whose extracted markdown is empty, mostly navigation, mostly comments, or visibly garbled
- dynamic app screens where the URL is not a durable source reference
- direct file downloads such as PDFs, DOCX files, images, audio, video, or archives
- malformed URLs or unreachable pages
- pages where source identity, title, or URL cannot be preserved

Unsupported or failed URLs should not create a misleading durable `source` note. They should route to `00-inbox/review/` or a later ingestion log with the failure reason and original URL.

### Required Web Clipper Template

Codex Brain should use a dedicated Web Clipper template for supported web URLs. The template should create a new note in:

```text
02-sources/
```

The template should produce active Codex Brain frontmatter, not arbitrary upstream metadata:

```yaml
type: source
status: raw
created: {{date|date:"YYYY-MM-DD"}}
updated: {{date|date:"YYYY-MM-DD"}}
source_kind: web
source_ref: "{{url}}"
captured: {{time|date:"YYYY-MM-DDTHH:mm:ss[Z]"}}
source_date: {{published|date:"YYYY-MM-DD"}}
recency: current
review_after: {{date|date_modify:"+14 days"|date:"YYYY-MM-DD"}}
priority: normal
confidence: medium
```

Implementation notes for the eventual template:

- `source_date` should be omitted when `{{published}}` is unavailable or unreliable.
- `review_after` uses a two-week default for current web clips until `P3-T5` or `P3-T6` defines a broader review policy.
- `confidence: medium` is the default because clipper extraction can miss content, overcapture page chrome, or lose context.
- `confidence: high` is allowed only after the note content is visibly complete enough for reuse.
- If the clipper cannot reliably set a field, route the note to inbox review rather than inventing metadata.

### Body Template

Default supported web URL source body:

````markdown
# {{title}}

## Context

- Intake path: supported web URL
- Source URL: {{url}}
- Site: {{site}}
- Domain: {{domain}}
- Author: {{author}}
- Published: {{published}}
- Captured scope: full page

## Description

{{description}}

## Clipped Content

{{content}}

## Outputs

- None yet.
````

When the clip is based on selection or highlights rather than the full page, `Captured scope` must say `selection` or `highlights`. A partial capture is still useful, but downstream notes must not treat it as if it represents the full source.

### Routing Rules

1. Receive a web URL.
2. Validate that the URL is parseable and uses `http` or `https`.
3. Exclude YouTube and X links from this path and defer them to `P3-T4`.
4. Open the page with the approved Web Clipper flow.
5. Apply the Codex Brain supported-web-source template.
6. Confirm the clipper preview has:
   - non-empty title
   - preserved URL
   - non-empty markdown content
   - no obvious extraction failure such as nav-only output
7. Save the clipped markdown to `02-sources/` when the output is usable.
8. Route to `00-inbox/review/` when the output exists but needs cleanup, provenance repair, extraction repair, or scope clarification.
9. Record a failed ingest when no usable markdown can be produced.
10. Do not summarize, synthesize, split, or promote during initial URL ingestion.

### Success Result

A successful supported web URL ingest creates:

- a `source` note in `02-sources/`
- `source_kind: web`
- `source_ref` containing the original URL
- clipped markdown content under `## Clipped Content`
- context fields that expose site, domain, author, published date when available, and captured scope
- `status: raw` unless review is needed

### Review Result

Use `00-inbox/review/` when the clip produced markdown but should not be trusted as clean durable source material yet:

```yaml
type: source
status: needs-review
created: 2026-04-13
updated: 2026-04-13
source_kind: web
source_ref: "https://example.com/article"
captured: 2026-04-13
recency: unknown
priority: normal
confidence: low
review_reason: "Clipper output appears incomplete or contains mostly page navigation."
```

Common review reasons:

- extracted content is incomplete or mostly page chrome
- source title, author, publication date, or URL metadata is missing or contradictory
- captured scope is selection/highlights but not clearly marked
- content is behind a login or paywall and only partial text was captured
- page content is volatile enough that recency and review timing matter
- duplicate or prior clipped source likely exists but the merge target is not obvious

### Failure Result

Do not create a durable source note when no usable markdown exists. Preserve the failed attempt in `00-inbox/review/` or a later `05-system/logs/` ingestion log with:

- original URL
- attempted date
- failure reason
- whether the URL should be retried, handled manually, or treated as unsupported

Failure reasons:

- malformed URL
- unreachable page
- unsupported source type
- YouTube or X link deferred to `P3-T4`
- clipper produced empty content
- clipper produced content that is clearly not the source material
- source requires login or access state not available to the ingestion path

### Example

Input URL:

```text
https://example.com/markdown-memory
```

Result:

```text
02-sources/Markdown Memory Pattern.md
```

````markdown
---
type: source
status: raw
created: 2026-04-13
updated: 2026-04-13
source_kind: web
source_ref: "https://example.com/markdown-memory"
captured: 2026-04-13T16:00:00Z
source_date: 2026-04-10
recency: current
review_after: 2026-04-27
priority: normal
confidence: medium
---

# Markdown Memory Pattern

## Context

- Intake path: supported web URL
- Source URL: https://example.com/markdown-memory
- Site: Example
- Domain: example.com
- Author: A. Writer
- Published: 2026-04-10
- Captured scope: full page

## Description

An article about preserving source evidence separately from synthesis in markdown-first knowledge systems.

## Clipped Content

The article content converted to markdown by Obsidian Web Clipper.

## Outputs

- None yet.
````

### Anti-Patterns

- clipping a URL directly into a concept, synthesis, profile, decision, or task note
- summarizing the page during initial ingestion and discarding the clipped source
- treating selection-only captures as full-page evidence
- accepting nav-only or empty clipper output as a durable source
- using prompt variables or Interpreter output as the default source content when ordinary content extraction is enough
- creating source-specific durable note types such as `article`, `blog`, or `docs`
- downloading or relying on web-linked images as if they are preserved offline
- forcing YouTube or X links through the generic web URL path

### Outcome

`P3-T3` is complete. Supported web URLs now have a clipper-based source ingestion contract with a support boundary, Web Clipper template shape, source-note body template, success/review/failure handling, and promotion boundary that preserve the Phase 2 memory contract.

### Intent Summary

Supported web URL ingestion exists to turn useful web pages into durable, provenance-rich markdown evidence without expanding the memory system into a web archive free-for-all. The intent is to capture sources cleanly enough that later thinking can cite them, while refusing bad clips instead of letting low-quality web extraction pollute long-lived memory.

## P3-T4 URL-To-Markdown Ingestion For YouTube And X Links

Date: 2026-04-13

### Decision

YouTube and X links need source-specific handling because they are not ordinary readable web articles. They still must cross the same durable boundary: the final artifact is markdown/text, stored as a `source` note in `02-sources/`, with source-specific provenance carried through metadata.

Use `source_kind: youtube` for YouTube video links and `source_kind: x` for X/Twitter status links. Do not create durable `youtube`, `video`, `tweet`, `thread`, or `x` note types. Source-specific behavior belongs to ingestion rules and body structure, not the canonical note taxonomy.

Initial ingestion preserves source evidence. It does not summarize the video, infer claims from a title, turn a post into a decision, or promote thread content into synthesis. Later normalization may create tasks, decisions, concepts, research notes, or synthesis, but those outputs must link back to the source note.

### Source Facts Checked

Official Obsidian Web Clipper docs and template examples matter for this contract:

- Web Clipper templates can trigger from URL patterns, schema.org data, and template order.
- Template variables can use preset variables, meta variables, selector variables, schema.org variables, filters, and prompt variables.
- Prompt variables require Interpreter and carry additional cost, speed, and privacy tradeoffs; they should not be the default when structured variables or selectors are enough.
- The official variables docs include a prompt example for extracting tweet-like JSON, which shows X-style content may need special extraction rather than generic `{{content}}`.
- Existing YouTube Web Clipper templates use schema.org `VideoObject` variables for video title, author/channel, upload date, thumbnail, embed/watch URL, duration, and description.
- Obsidian Web Clipper 1.4.0 added a YouTube transcript UI with interactive transcript controls in Reader.
- The official repo includes dedicated YouTube transcript wiring in `src/utils/reader-transcript.ts`.
- The Reader flow includes copy/save markdown actions, so YouTube Reader transcript content can be captured into markdown when the transcript is available.
- Transcript capture is now a first-class Web Clipper capability for YouTube, but not proof that every video has an available complete transcript.

References checked:

- `https://obsidian.md/help/web-clipper/templates`
- `https://obsidian.md/help/web-clipper/variables`
- `https://obsidian.md/help/web-clipper/filters`
- `https://github.com/obsidianmd/obsidian-clipper`
- `https://github.com/obsidianmd/obsidian-clipper/releases/tag/1.4.0`
- `https://github.com/obsidianmd/obsidian-clipper/blob/main/src/utils/reader-transcript.ts`
- `https://raw.githubusercontent.com/kepano/clipper-templates/main/templates/youtube-clipper.json`
- `https://raw.githubusercontent.com/obsidian-community/web-clipper-templates/main/templates/youtube-clipper.json`
- `https://raw.githubusercontent.com/obsidian-community/web-clipper-templates/main/templates/youtube-with-transcript-clipper.json`

### Supported YouTube Boundary

Supported YouTube inputs:

- `https://www.youtube.com/watch?v=...`
- `https://youtube.com/watch?v=...`
- `https://youtu.be/...`
- optional timestamp parameters such as `t=` or `start=`
- video pages where title, channel/author, canonical watch URL, and usable transcript, description, or transcript-status metadata can be captured

YouTube output is successful when it produces at minimum:

- title
- original URL or canonical watch URL
- channel or author when available
- upload date when available
- transcript text when the Web Clipper Reader transcript UI can expose it
- transcript status when no transcript is available or the transcript is incomplete
- description as supporting context, not transcript evidence

YouTube output should go to review when:

- the clip captures only title/thumbnail with no transcript, description, or useful context
- transcript was expected but unavailable
- transcript appears partial, language-mismatched, auto-generated and unreliable, or timestamp formatting is broken
- video metadata is missing or contradictory
- the video is private, deleted, region-blocked, age-restricted, members-only, or otherwise inaccessible
- the URL points to a playlist, channel, short, live stream, or community post and the template does not explicitly support that shape

### YouTube Source Template

YouTube source notes land in:

```text
02-sources/
```

Use this active Codex Brain frontmatter shape:

```yaml
type: source
status: raw
created: {{date|date:"YYYY-MM-DD"}}
updated: {{date|date:"YYYY-MM-DD"}}
source_kind: youtube
source_ref: "{{url}}"
captured: {{time|date:"YYYY-MM-DDTHH:mm:ss[Z]"}}
source_date: {{schema:@VideoObject:uploadDate|date:"YYYY-MM-DD"}}
recency: current
review_after: {{date|date_modify:"+30 days"|date:"YYYY-MM-DD"}}
priority: normal
confidence: medium
```

Default body:

````markdown
# {{schema:@VideoObject:name}}

## Context

- Intake path: YouTube URL
- Source URL: {{url}}
- Channel: {{schema:@VideoObject:author}}
- Published: {{schema:@VideoObject:uploadDate|date:"YYYY-MM-DD"}}
- Duration: {{schema:@VideoObject:duration|duration}}
- Captured scope: metadata and available text
- Transcript status: captured | unavailable | partial | needs-review

## Description

{{schema:@VideoObject:description}}

## Transcript

<captured transcript if available; otherwise "Not captured.">

## Media References

- Thumbnail: {{schema:@VideoObject:thumbnailUrl|first}}
- Embed URL: {{schema:@VideoObject:embedUrl}}

## Outputs

- None yet.
````

Transcript rules:

- For YouTube, use Web Clipper Reader's transcript UI when available and save/copy the resulting markdown into the source note.
- A transcript is the default evidence target when the video is being used for spoken claims.
- A YouTube source without transcript can still be useful as a video reference, but downstream synthesis must not cite untranscribed spoken claims as if they were captured.
- If the transcript is captured from Reader, preserve timestamps when available.
- If the transcript is auto-generated, partial, translated, or language-mismatched, set `confidence: low` or route to inbox review.
- Do not use a model-generated summary as a substitute for transcript evidence during initial ingestion.
- Do not claim "any video" support beyond what the extension can actually expose. Treat non-YouTube videos and YouTube videos without accessible transcripts as review/failure cases.

### Supported X Boundary

Supported X inputs:

- `https://x.com/{handle}/status/{id}`
- `https://twitter.com/{handle}/status/{id}`
- direct status links where the visible post text, author/handle, timestamp or post date, and URL can be captured

Supported X output is scoped to the specific linked post by default. Threads, quote posts, replies, images, GIFs, and videos are included only when the capture explicitly extracts them as text or durable links and labels their scope.

X output is successful when it produces at minimum:

- post URL
- author display name or handle
- post text
- post date or captured date
- captured scope: single post, selected thread, quote context, or visible replies

X output should go to review when:

- login state, rate limits, or dynamic rendering hide the post
- the clip contains only page chrome or engagement UI
- the post text is missing, truncated, translated without original text, or otherwise incomplete
- the capture includes a thread, quote post, reply chain, or media without clearly labeling what was captured
- author, handle, timestamp, or URL metadata is missing
- media is important but not durably represented in markdown/text

### X Source Template

X source notes land in:

```text
02-sources/
```

Use this active Codex Brain frontmatter shape:

```yaml
type: source
status: raw
created: {{date|date:"YYYY-MM-DD"}}
updated: {{date|date:"YYYY-MM-DD"}}
source_kind: x
source_ref: "{{url}}"
captured: {{time|date:"YYYY-MM-DDTHH:mm:ss[Z]"}}
source_date:
recency: current
review_after: {{date|date_modify:"+14 days"|date:"YYYY-MM-DD"}}
priority: normal
confidence: low
```

Default body:

````markdown
# X Post - <author or handle>

## Context

- Intake path: X URL
- Source URL: {{url}}
- Author: <display name>
- Handle: <handle>
- Posted: <post date if captured>
- Captured scope: single post | selected thread | quote context | visible replies

## Post Text

<captured post text>

## Quoted Or Thread Context

<captured quote/thread/reply text, if explicitly captured; otherwise "None captured.">

## Media References

- <durable text descriptions or source URLs only when captured>

## Outputs

- None yet.
````

X extraction rules:

- Prefer deterministic page variables, meta/schema data, selectors, selection, or visible copied text over prompt variables.
- Prompt variables may be used only as an explicit fallback because Interpreter has cost, speed, and privacy tradeoffs.
- If prompt extraction is used, preserve the extracted raw post text and mark `confidence: low` until reviewed.
- Video media is not considered durably ingested unless a text transcript or description is captured.
- Images, GIFs, and previews are not durable evidence unless their text or URLs are represented and the limitation is explicit.
- A thread capture must label whether it is complete or selected. If completeness is unknown, route to inbox review.

### Routing Rules

1. Receive a URL.
2. Normalize the host and identify source kind:
   - YouTube: `youtube.com`, `www.youtube.com`, `m.youtube.com`, `youtu.be`
   - X/Twitter: `x.com`, `www.x.com`, `twitter.com`, `www.twitter.com`
3. Reject malformed URLs without durable source creation.
4. Exclude generic web handling from `P3-T3`; use the source-specific template here.
5. Apply the YouTube or X template.
6. Validate the captured note has source URL, title or author, source kind, and non-empty evidence text or explicit evidence-status field.
7. Save usable output to `02-sources/`.
8. Route questionable output to `00-inbox/review/`.
9. Record failed output with original URL and failure reason instead of creating a misleading durable source note.
10. Do not summarize, synthesize, split, merge, or promote during initial source-specific ingestion.

### Failure Handling

Failure records should preserve:

- original URL
- normalized source kind
- attempted date
- failure reason
- retry recommendation
- whether manual capture is needed

Failure reasons:

- malformed URL
- unsupported URL shape
- no visible post or video metadata
- access blocked by login, deletion, privacy, age restriction, region restriction, or rate limit
- YouTube Reader transcript unavailable, incomplete, or inaccessible
- clipper output empty or mostly page chrome
- dynamic page structure changed and template selectors no longer work
- source is media-only with no durable text representation

### Examples

YouTube result:

```text
02-sources/Example Channel - Markdown Memory Talk.md
```

````markdown
---
type: source
status: raw
created: 2026-04-13
updated: 2026-04-13
source_kind: youtube
source_ref: "https://www.youtube.com/watch?v=abc123"
captured: 2026-04-13T16:30:00Z
source_date: 2026-04-10
recency: current
review_after: 2026-05-13
priority: normal
confidence: medium
---

# Markdown Memory Talk

## Context

- Intake path: YouTube URL
- Source URL: https://www.youtube.com/watch?v=abc123
- Channel: Example Channel
- Published: 2026-04-10
- Duration: 18:24
- Captured scope: metadata and transcript
- Transcript status: captured

## Description

A talk about preserving source evidence separately from synthesis.

## Transcript

00:00 Introduction...

## Outputs

- None yet.
````

X result:

```text
02-sources/X Post - example.md
```

````markdown
---
type: source
status: raw
created: 2026-04-13
updated: 2026-04-13
source_kind: x
source_ref: "https://x.com/example/status/1234567890"
captured: 2026-04-13T16:35:00Z
recency: current
review_after: 2026-04-27
priority: normal
confidence: low
---

# X Post - example

## Context

- Intake path: X URL
- Source URL: https://x.com/example/status/1234567890
- Author: Example
- Handle: @example
- Posted: 2026-04-10
- Captured scope: single post

## Post Text

Markdown-first memory systems should preserve source evidence before synthesis.

## Quoted Or Thread Context

None captured.

## Media References

- None captured.

## Outputs

- None yet.
````

### Anti-Patterns

- creating durable media-specific note types for YouTube videos or X posts
- using generic web clipping when the source needs YouTube or X-specific handling
- treating a YouTube title, thumbnail, or description as transcript evidence
- treating an X preview, quote card, engagement UI, or image as captured post text
- summarizing a video or thread during initial ingestion and discarding raw captured text
- treating model-extracted tweet or transcript data as high-confidence evidence without review
- silently dropping transcript, quote, thread, reply, or media limitations
- using inaccessible, private, deleted, or login-blocked source pages as durable evidence

### Outcome

`P3-T4` is complete. YouTube and X links now have source-specific ingestion rules that produce normalized markdown `source` artifacts, preserve source-specific provenance, route partial or fragile captures to review, and keep media-specific complexity out of the durable note taxonomy. YouTube transcript capture is treated as a first-class Web Clipper Reader capability when transcripts are available, not as an external later converter.

### Intent Summary

YouTube and X ingestion exists to capture volatile, platform-shaped source material without letting platform quirks dictate the memory model. The intent is to preserve usable text evidence and provenance from videos and posts, using Web Clipper's YouTube transcript capability when available, while making missing transcripts, partial threads, dynamic rendering, and media-only gaps explicit before downstream synthesis relies on them.

## P3-T5 Naming And Source-Link Conventions

Date: 2026-04-13

### Decision

Ingested note names should be stable, human-readable Obsidian link targets. Filenames are for browsing and linking; they should not carry hidden schema that belongs in frontmatter or body context.

Source provenance is preserved through three layers:

- frontmatter `source_kind` and `source_ref` for filtering and machine-readable routing
- body context fields for source identity, captured scope, and review-relevant limitations
- ordinary Obsidian links from downstream notes back to the capture or source note that preserved the evidence

This convention applies to direct text, markdown-file imports, supported web URLs, YouTube links, and X links. It does not change the Phase 2 canonical type map or create source-specific folders.

### Naming Principles

- Use names that make sense as `[[Obsidian links]]`.
- Prefer the title Mithun supplied or the source supplied when it is stable and readable.
- Keep names concise enough to scan, but not cryptic.
- Do not encode canonical type, source kind, status, priority, confidence, review state, or URL host into the filename unless it is needed to disambiguate the human title.
- Preserve provenance in metadata and body context, not by stuffing URLs or IDs into filenames.
- Use the note body for aliases, original titles, redirects, and explanation when a filename must be shortened or clarified.
- Do not overwrite an existing note. Resolve collisions deterministically.

### Filename Normalization

When generating a filename:

1. Start from the explicit user title, source title, first heading, page title, video title, post author, or first meaningful line, in that order of preference for the active ingestion path.
2. Strip leading and trailing whitespace.
3. Collapse repeated internal whitespace to a single space.
4. Remove or replace characters that are invalid or awkward in cross-platform paths: `/`, `\`, `:`, `*`, `?`, `"`, `<`, `>`, `|`, control characters, and trailing periods.
5. Avoid leading dot names.
6. Avoid URL query strings, tracking parameters, hashes, and raw IDs unless the ID is the only stable disambiguator.
7. Preserve ordinary capitalization for durable knowledge and operating notes. Date-prefixed capture and log filenames may use natural lower case when that reads better.
8. Keep the visible title in the first `#` heading aligned with the filename unless the note body explicitly records a longer original title.

Filename normalization may clean punctuation and spacing, but it must not change source meaning. If cleanup would create ambiguity, keep the stronger title in the body under `## Context` or `## Source Identity`.

### Filename Shapes By Ingestion Path

Direct text captures:

```text
01-captures/YYYY-MM-DD short-capture-title.md
```

Use the explicit user title when provided. Otherwise derive a concise title from the first meaningful line. Direct text remains `type: capture` unless later normalization promotes downstream artifacts.

Markdown-file imports:

```text
01-captures/YYYY-MM-DD short-import-title.md
02-sources/Imported Source Title.md
```

Use the original file title or first heading when stable. Use a date prefix for self-authored or raw markdown drops that do not have a durable title. Preserve the original path or source description in `source_ref`.

Supported web URL sources:

```text
02-sources/Page Or Article Title.md
```

Use the page or article title when available. Add the site name only when the title is generic or likely to collide.

YouTube sources:

```text
02-sources/Video Title.md
02-sources/Channel - Video Title.md
```

Use the video title by default. Prefix the channel only when it disambiguates a generic title or collision. Preserve the canonical video URL in `source_ref`; do not add the video ID to the filename unless needed after title and channel are still insufficient.

X sources:

```text
02-sources/X Post - handle - YYYY-MM-DD.md
02-sources/X Thread - handle - YYYY-MM-DD.md
```

Use `X Post` or `X Thread` because X titles are usually absent or unstable. Include the handle and date when available. Preserve the status URL in `source_ref`; do not rely on the filename as the post identity.

Inbox review items:

```text
00-inbox/review/YYYY-MM-DD review-short-title.md
00-inbox/unclassified/YYYY-MM-DD unclassified-short-title.md
```

Inbox filenames should make triage easy but should not pretend the final durable name is known. On promotion, rename into the destination convention and keep provenance links intact.

### Collision Handling

If the target filename already exists:

1. Do not overwrite the existing note.
2. Check whether the existing note has the same `source_ref` or clearly preserves the same capture.
3. If it is the same source or capture, route to review for merge or deduplication instead of creating a near-duplicate.
4. If it is a different source with the same title, add the smallest useful disambiguator:
   - site, publication, author, channel, handle, or source date
   - then a short stable source ID only if human disambiguators are insufficient
5. If a unique name still cannot be chosen safely, create the note in `00-inbox/review/` with `review_reason` explaining the collision.

Examples:

```text
02-sources/Markdown Memory Pattern.md
02-sources/Example - Markdown Memory Pattern.md
02-sources/Example Channel - Markdown Memory Pattern.md
02-sources/X Post - example - 2026-04-10.md
```

### Source-Link Conventions

`source_ref` is the canonical provenance pointer for the ingested artifact:

- direct text from Mithun: omit `source_ref` unless preserving conversation or upstream context matters
- conversation excerpts: use `source_kind: conversation` and a concise `source_ref` describing the conversation, date, or upstream artifact
- markdown-file imports: use the original file path, source description, or upstream note link
- supported web URLs: use the original URL captured by Web Clipper
- YouTube: use the original or canonical watch URL
- X/Twitter: use the direct status URL
- downstream mixed notes: use `source_kind: mixed` and put supporting note links in the body instead of overloading `source_ref`

The source note body should repeat the key provenance in a readable context section because body text survives export, review, and manual inspection better than metadata alone:

```markdown
## Context

- Intake path: supported web URL
- Source URL: https://example.com/article
- Captured scope: full page
```

Downstream notes should link to the ingested note, not only to the external URL:

```markdown
## Evidence

- [[Markdown Memory Pattern]]
```

External URLs may also appear in downstream notes when useful, but the internal capture or source link is the durable evidence link because it points to the preserved markdown/text artifact.

### Link Direction Rules

- Capture and source notes may list downstream outputs under `## Outputs`, `## Promoted To`, or `## Related` after those outputs exist.
- Research notes link to source and capture notes under `## Sources` or `## Evidence`.
- Concepts, entities, synthesis, profile notes, decisions, projects, plans, and tasks link to their supporting capture, source, research, decision, or daily notes in the body.
- Tasks created from sources or captures link back to the originating note, but they should not copy the full evidence.
- If an ingested note is renamed, update known body links when practical and preserve enough title or alias context for Obsidian link repair.

Initial ingestion should not invent downstream links. Links to outputs are added only when those outputs exist.

### Body Sections For Provenance

Use the existing path-specific body templates from `P3-T1` through `P3-T4`, but keep these section names consistent:

- `## Context` for intake path, source identity, source URL or file path, captured scope, and review-relevant limitations
- `## Capture`, `## Imported Markdown`, `## Clipped Content`, `## Transcript`, or `## Post Text` for preserved evidence
- `## Outputs` for downstream notes that have actually been created
- `## Raw Input` or `## Imported Frontmatter` when original structure or wording must remain recoverable after cleanup

Do not create a separate source-link database or relationship metadata layer in v1. Ordinary Obsidian links are the relationship system.

### Review And Rename Rules

Renaming is a safe edit when it improves readability, removes path-unsafe characters, or resolves collisions without changing meaning. It needs review when:

- the title change alters interpretation of the source or capture
- two notes may represent the same source
- a source has no stable title and multiple naming options would affect later linking
- a renamed note already has many downstream links that may break
- a collision suggests a merge rather than a new file

Archive or supersede old duplicates only after the target note preserves source paths, aliases, and important context.

### Examples

Direct text:

```text
01-captures/2026-04-13 follow-up actions in research notes.md
```

Imported markdown source:

```text
02-sources/Article Notes.md
```

Supported web URL:

```text
02-sources/Markdown Memory Pattern.md
```

YouTube:

```text
02-sources/Example Channel - Markdown Memory Talk.md
```

X:

```text
02-sources/X Post - example - 2026-04-10.md
```

Downstream synthesis evidence:

```markdown
## Evidence

- [[Markdown Memory Pattern]]
- [[Example Channel - Markdown Memory Talk]]
- [[X Post - example - 2026-04-10]]
```

### Anti-Patterns

- using filenames as hidden metadata stores
- putting raw URLs, long query strings, or tracking parameters in filenames
- relying on the filename instead of `source_ref` for source identity
- silently overwriting an existing note with the same generated name
- creating near-duplicate notes when `source_ref` shows the source was already captured
- linking downstream synthesis only to an external URL while ignoring the preserved source note
- adding output links during initial ingestion before outputs exist
- creating source-specific folders or note types to solve naming collisions

### Outcome

`P3-T5` is complete. Ingested notes now have a shared naming and source-link convention that keeps filenames readable, preserves provenance through `source_kind`, `source_ref`, body context, and evidence links, and defines collision handling without changing the ingestion boundaries from `P3-T1` through `P3-T4`.

### Intent Summary

Naming and source-link conventions exist to keep the vault easy to navigate without hiding truth in filenames. The intent is that every downstream thought can point back to preserved evidence, while names remain stable human link targets instead of brittle metadata containers.

## P3-T6 Post-Ingestion Normalization

Date: 2026-04-13

### Decision

Post-ingestion normalization should turn preserved raw intake into useful durable memory without destroying the intake artifact. The raw `capture` or `source` note remains recoverable. Normalization may clean it, review it, split it, link it, promote downstream notes, merge duplicates, correct stale claims, or archive superseded artifacts, but every meaningful output must preserve provenance.

Normalization is a second step after ingestion, not part of initial capture. `P3-T1` through `P3-T5` define how evidence enters the vault; `P3-T6` defines how that evidence becomes operationally useful.

### Normalization Goals

- keep raw captures and sources recoverable
- make cleanup-needed notes safe to use
- create or update the canonical note type that should own each durable output
- link downstream notes back to supporting evidence
- surface tasks, decisions, profile updates, concepts, entities, research questions, and synthesis updates without burying them in raw notes
- keep review queues from becoming permanent storage by accident
- ask Mithun before consequential ambiguous classification, merge, correction, archive, or deletion choices

### Normalization Triggers

Run normalization when any of these are true:

- Mithun explicitly asks to clean up, process, summarize, promote, extract tasks, or integrate an ingested note
- a note has `status: needs-review`
- a note has `status: needs-classification`
- `review_after` has arrived for a current or time-bound note
- an active project, plan, task, decision, or research note needs evidence from the intake
- an ingested note is high or critical priority
- a duplicate, conflict, stale claim, or broken provenance link is discovered

Do not normalize every raw note immediately. Some captures and sources are valuable as preserved evidence only.

### Normalization Readiness Check

Before creating or updating downstream memory, check:

1. The note has a clear canonical type or is intentionally in unclassified inbox.
2. The raw evidence is recoverable in the body or linked source.
3. `source_kind` and `source_ref` are present when provenance requires them.
4. Captured scope is clear for partial clips, highlights, YouTube transcripts, X threads, quote context, replies, and media limitations.
5. The filename is readable and collision-safe under `P3-T5`.
6. The note's `recency`, `priority`, and `confidence` are reasonable enough for the intended downstream use.
7. The intended output owner is clear: task, decision, profile, project, plan, concept, entity, synthesis, research, daily, capability, log, or index.
8. Any ambiguity that affects durable truth is represented before promotion.

If readiness fails, keep or move the note to `00-inbox/review/` or `00-inbox/unclassified/` with a specific reason.

### Edit Classes

Post-ingestion normalization uses these edit classes:

| Edit Class | Purpose | Default Action |
| --- | --- | --- |
| Cleanup | Repair headings, whitespace, obvious metadata gaps, path-safe names, and body structure without changing meaning. | Update the same note. |
| Scope clarification | Mark full page, selection, highlights, transcript status, thread completeness, or media limitations. | Update the same note and lower confidence when needed. |
| Classification | Decide the canonical type and destination for ambiguous inbox notes. | Ask Mithun when consequential. |
| Split | Separate one broad intake into multiple notes with different canonical jobs. | Preserve original note and link split outputs. |
| Promotion | Create a downstream durable note from captured evidence. | Create or update the owning note type and link evidence. |
| Task extraction | Turn concrete actions into `task` notes. | Create tasks that link back to origin. |
| Decision recording | Turn a durable choice into a `decision` note. | Create or update decision with context and evidence. |
| Profile update | Turn stable personal operating context into `profile`. | Update profile only with clear evidence or Mithun confirmation. |
| Research routing | Turn an open investigation into `research`. | Create research note with sources and question. |
| Synthesis update | Integrate evidence into current understanding. | Update synthesis/concept/entity/project with evidence links. |
| Merge or dedupe | Combine duplicate or overlapping notes. | Preserve provenance, aliases, and supersession links. |
| Correction | Fix a claim using newer or stronger evidence. | Preserve audit trail when history matters. |
| Archive | Remove stale or superseded notes from active use. | Move under `99-archive/` with reason and replacement links. |

### Promotion Rules By Output Type

Use the canonical note type that owns the downstream job:

- create `task` notes for actions, commitments, follow-ups, reminders, and executable open loops
- create `decision` notes for durable choices with rationale, alternatives, affected artifacts, or revisit conditions
- update `profile` notes only for stable personal preferences, patterns, constraints, or operating agreements
- create or update `concept` notes for reusable ideas, frameworks, patterns, principles, or mental models
- create or update `entity` notes for people, organizations, tools, products, places, systems, or named artifacts
- create or update `synthesis` notes for integrated current understanding across multiple inputs
- create `research` notes for investigations that need sources, method, findings, options, outputs, and open questions
- update `project` notes for durable project truth, goals, status, constraints, and links
- create or update `plan` notes for execution structure, sequence, priorities, and schedule-like planning
- update `daily` notes only for day-level context; promote durable facts out of daily notes before relying on them long term
- create `capability` notes only when later autonomy work needs an operational capability record
- create `log` notes for event records or system activity that should be kept as operational history
- create `index` notes for navigation only, not as the owner of truth

Do not promote content just because it is interesting. Promote when the output has a clear owner and future use.

### Evidence Link Requirements

Every promoted or updated downstream note should link back to its supporting capture, source, research, decision, daily note, or prior synthesis.

Minimum downstream evidence section:

```markdown
## Evidence

- [[Source Or Capture Note]]
```

For multiple supports, use `source_kind: mixed` in frontmatter and list links in the body. Do not overload `source_ref` with several sources.

The origin note should record outputs only after they exist:

```markdown
## Outputs

- [[Promoted Concept]]
- [[Follow Up Task]]
```

Do not replace `## Capture`, `## Imported Markdown`, `## Clipped Content`, `## Transcript`, or `## Post Text` with a summary.

### Status And Metadata Updates

Use existing Phase 2 statuses; do not introduce a new `normalized` status.

- keep `status: raw` when the note is preserved evidence and has not been reviewed for reuse
- use `status: needs-review` when cleanup, provenance repair, dedupe, scope clarification, or validation is still required
- use `status: active` for current working notes, open tasks, active projects, active plans, live research, or current operating context
- use `status: stable` for reviewed source, capture, concept, entity, synthesis, profile, decision, or index notes that are current enough for reuse
- use `status: superseded` when a note has been replaced but remains in the vault
- use `status: archived` when a note has left active use but remains preserved

Update `updated` whenever meaning, metadata, links, status, recency, priority, confidence, or review fields change. Adjust `confidence` downward when evidence is partial, autogenerated, model-extracted, scope-uncertain, or conflict-bearing.

### Inbox Processing

For `00-inbox/review/`:

1. Read `review_reason`.
2. Repair the specific issue when it is safe.
3. Promote to the correct folder only when classification, provenance, and scope are clear.
4. If the issue is duplicate or merge-related, preserve both paths until a safe target is chosen.
5. If review exposes classification ambiguity, move to `00-inbox/unclassified/` or ask Mithun.

For `00-inbox/unclassified/`:

1. Read `classification_candidates` and `classification_question`.
2. Decide only when the answer is evident and low-risk.
3. Ask Mithun when type, destination, or interpretation changes durable truth.
4. After classification, apply the destination folder, metadata contract, naming convention, and evidence links.

Inbox notes should not stay there silently. If they cannot be normalized now, keep a specific `review_reason`, `classification_question`, or `review_after`.

### Split Rules

Split an ingested note when it combines distinct canonical jobs:

- one raw capture plus several tasks
- one source plus a concept and a decision
- one imported markdown file containing unrelated topics
- one daily note with durable profile facts and project updates
- one research dump that contains stable conclusions and follow-up actions

The original note remains as evidence. Each split output links back to it. The original note lists outputs after creation. Do not split merely because a note is long if it still has one clear job.

### Merge And Dedupe Rules

Use `source_ref`, title, body evidence, captured date, and source identity to detect duplicates.

Safe dedupe is allowed when two notes clearly represent the same source or same capture and one target can preserve all provenance. Ambiguous duplicates go to review.

When merging:

- choose the canonical target first
- preserve aliases, source links, original source paths, unique wording, and uncertainty
- add `supersedes` to the target when useful
- add `superseded_by` to old notes when they remain
- archive only after the target preserves important context

Never merge raw evidence into synthesis in a way that loses the raw evidence note.

### Conflict And Correction Handling

If normalization finds conflicting evidence:

- link both sides
- lower confidence where appropriate
- record the conflict in the affected research, synthesis, decision, profile, project, or concept note
- do not resolve by silently choosing the newest note
- ask Mithun when the conflict involves personal preference, operating agreement, project intent, or ambiguous interpretation

If normalization finds an incorrect or stale claim:

- correct precisely
- link the evidence that justifies the correction
- preserve audit trail when the old claim affected decisions, plans, tasks, or project history
- mark stale or replaced notes as `superseded` or `archived` rather than deleting them

### Review Cadence

Use `review_after` to keep current and time-bound notes from becoming accidental truth:

- direct text captures about current context: default one-week review when useful
- supported web and X sources: default two-week review when current or fragile
- YouTube sources: default one-month review when transcript or source availability may matter
- imported markdown: review when provenance, recency, or classification is uncertain
- evergreen sources and concepts: no review date required unless confidence or correction risk exists

`review_after` does not mean the note is wrong. It means reuse should check whether it is still current enough.

### Normalization Workflow

1. Select a note from explicit request, review queue, active work need, or review date.
2. Read the full note, including frontmatter, context, preserved evidence, and existing outputs.
3. Verify source identity, captured scope, confidence, and recency.
4. Choose the edit class: cleanup, scope clarification, classification, split, promotion, task extraction, decision recording, profile update, research routing, synthesis update, merge, correction, or archive.
5. Identify the canonical owner for each output.
6. Apply the smallest safe edit.
7. Create or update downstream notes with evidence links.
8. Update the origin note's `## Outputs` only after outputs exist.
9. Update metadata: `status`, `updated`, `recency`, `review_after`, `priority`, `confidence`, `review_reason`, `supersedes`, or `superseded_by` as needed.
10. Record uncertainty or conflict rather than hiding it.
11. Ask Mithun before consequential ambiguous choices.

### Examples

#### Capture Produces A Task

Origin:

```text
01-captures/2026-04-13 follow-up actions in research notes.md
```

Output:

```text
04-operating/tasks/Define Research Follow-Up Action Rule.md
```

The task links back:

```markdown
## Context

Origin: [[2026-04-13 follow-up actions in research notes]]
```

The capture adds:

```markdown
## Outputs

- [[Define Research Follow-Up Action Rule]]
```

#### Source Produces Concept And Synthesis Update

Origin:

```text
02-sources/Markdown Memory Pattern.md
```

Outputs:

```text
03-knowledge/concepts/Markdown-First Memory.md
03-knowledge/synthesis/Codex Brain Memory Model.md
```

Both downstream notes link to `[[Markdown Memory Pattern]]` under `## Evidence`.

#### Ambiguous Profile Update Requires Confirmation

A capture says Mithun prefers aggressive reminders, but an older profile note says reminders should be quiet. Normalization should link both notes, lower confidence, record the conflict in the profile note or a research note, and ask Mithun before changing the stable profile.

### Anti-Patterns

- treating normalization as permission to rewrite raw evidence into summaries
- creating downstream notes without evidence links
- leaving extracted tasks inside source or research notes without task notes
- using `status: stable` to imply external truth rather than reviewed usefulness
- inventing a new `normalized` status or new source-specific note type
- resolving conflicts silently during cleanup
- deleting stale evidence instead of superseding or archiving it
- promoting every interesting sentence into a durable note
- letting inbox notes accumulate without specific review reasons

### Outcome

`P3-T6` is complete. Post-ingestion normalization now has a defined cleanup, review, promotion, split, merge, correction, conflict, and archive workflow that keeps ingested artifacts from remaining raw forever while preserving the Phase 2 memory contract.

### Intent Summary

Post-ingestion normalization exists to turn preserved evidence into useful operating memory without erasing the evidence. The intent is that Codex Brain can compound from captures and sources into tasks, decisions, profile facts, concepts, entities, research, and synthesis while keeping every durable claim accountable to its origin.
