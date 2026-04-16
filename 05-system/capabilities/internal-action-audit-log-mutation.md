---
type: capability
status: active
capability_id: internal-action-audit-log-mutation
created: 2026-04-15
---
# Internal Action Audit And Log Mutation

## Purpose

Allow Codex Brain to append local operational evidence to canonical markdown logs.

## Allowed Scope

- append routing log entries;
- append chat session log entries;
- append action-audit entries;
- append runtime session evidence;
- write local logs under `05-system/logs/`.

## Disallowed Scope

- external notifications;
- external API mutation;
- rewriting canonical truth owners;
- deleting or truncating logs;
- hiding failed or blocked actions.

## Approval Mode

`implicit-local`: allowed when the action is local, append-only, and part of a user-requested runtime workflow.

## Required Context

- triggering request or runtime event;
- target log path;
- action or trace ID;
- selected route when routing materially affected behavior.

## Guard Checks

- target path must stay inside the vault root;
- log write must be append-only unless explicitly correcting a malformed local entry;
- external side effect must be `none`.

## Evidence

- trace ID or action ID;
- artifacts read;
- local write path;
- verification result;
- rollback or correction path.

## Rollback Or Correction

Use append-only correction entries for ordinary log mistakes. If a sensitive or malformed entry is written, create a correction entry and mark the related workflow for review.

## Routing

`local-rules` or `standard` is enough for routine log mutation. Escalate for runtime/capability policy changes or sensitive context.

## Review Conditions

Review if log entries expose sensitive content, if log paths drift, or if logs start acting as durable truth owners.
