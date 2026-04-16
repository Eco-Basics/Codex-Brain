---
type: capability
status: active
capability_id: local-markdown-writeback
created: 2026-04-15
---
# Local Markdown Writeback

## Purpose

Allow Codex Brain to safely preview, propose, or perform governed local markdown writes.

## Allowed Scope

- dry-run diff previews;
- direct low-risk local markdown writes when ownership and approval are clear;
- append-only corrections;
- pre-write snapshots for applied writes;
- local proposal notes for ambiguous or consequential writes.

## Disallowed Scope

- durable deletion;
- unconfirmed profile, project, roadmap, runtime, model-routing, or capability policy changes;
- external service mutation;
- writes outside the configured vault root;
- silent overwrite of user changes.

## Approval Mode

`explicit-or-low-risk-local`: direct write is allowed only when the request is explicit or low-risk, ownership is clear, context is loaded, verification gates pass, and the write is additive or routine.

## Confirmation Required

- high-risk or consequential write;
- ambiguous owner;
- project/roadmap/runtime/capability/model-routing truth change;
- profile truth change;
- archive, deletion, merge, or correction with material meaning change.

## Required Context

- target path;
- trigger;
- owner rationale;
- risk level;
- confirmation state;
- before/after or diff preview.

## Guard Checks

- path traversal rejected;
- target remains inside vault root;
- capability record active;
- confirmation requirements checked;
- rollback or correction path available.

## Evidence

- action audit entry;
- write result record;
- diff preview;
- snapshot path for applied writes when target existed;
- proposal path when write is blocked for confirmation.

## Rollback Or Correction

Applied writes create a pre-write snapshot when the file exists. Low-risk mistakes may be corrected with append-only correction entries. High-risk corrections require confirmation.

## Routing

`standard`/`medium` for routine local writeback. Escalate to `strong`/`high` for consequential or ambiguous writes.

## Review Conditions

Review after failed writes, missing snapshots, proposal accumulation, or any writeback that approaches capability or runtime policy.
