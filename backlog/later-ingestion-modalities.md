# Later Ingestion Modalities

Status: deferred
Created: 2026-04-13
Linked Requirements: `R1`, `R3`, `R4`, `R13`

## Why It Matters

The intent names source types beyond direct text, markdown files, and URL-to-markdown capture, including documents, images, screenshots, books, and voice-derived input.

The durable memory boundary remains markdown/text-only, but later source converters may become valuable once the first ingestion paths are reliable.

## Deferred Idea

Explore additional upstream converters after the initial ingestion system works:

- document-to-text or document-to-markdown
- image or screenshot-to-text/markdown
- richer book or long-form reading extraction
- voice workflows beyond basic speech-to-text output

## Why Deferred

Phase 3 should first make direct text, markdown-file, and URL-to-markdown ingestion predictable.

Adding more source types before the memory model and first ingestion contracts are stable would increase surface area without proving value.
