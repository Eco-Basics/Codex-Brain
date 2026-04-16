# Phase 13 Context

Status: active
Phase: `Phase 13 - Ingestion V0`
Started: 2026-04-15
Linked Requirements: `R1`, `R2`, `R3`, `R4`, `R11`, `R13`, `R16`

## Purpose

Implement the first ingestion workflows for direct text and markdown files, with URL and web clipper handling kept bounded.

## Starting Point

Phase 12 completed the local operating workflow loop. Phase 13 starts from a runtime that can classify requests, build context packets, serve a private chat, perform governed writeback, create proposals, and run daily operating workflows over markdown artifacts.

## Scope

Phase 13 should implement:

- direct text capture;
- markdown file ingestion;
- inbox review routing;
- supported URL source intake stub;
- post-ingestion normalization proposals.

## Boundaries

- Raw input must be preserved.
- Classification ambiguity must be explicit.
- Upstream markdown frontmatter may be preserved but not blindly trusted.
- URL sources must preserve source references and scope.
- Normalization should create proposals rather than promote every interesting sentence into durable truth.
