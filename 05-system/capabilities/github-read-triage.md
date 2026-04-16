---
type: capability
status: active
capability_id: github-read-triage
created: 2026-04-15
---
# GitHub Read And Triage

## Purpose

Allow Codex Brain to inspect GitHub repositories, issues, pull requests, patches, comments, checks metadata, and related read-only context.

## Allowed Scope

- repository metadata reads;
- issue and pull request reads;
- PR patch and changed-file inspection;
- comment and review-thread inspection;
- local summaries and draft plans.

## Disallowed Scope

- posting comments;
- pushing commits;
- opening or updating PRs;
- changing labels, reactions, settings, secrets, webhooks, releases, deployments, or CI state;
- treating GitHub state as durable Codex Brain truth without markdown writeback.

## Approval Mode

`implicit-read`: allowed when the user supplies or local context identifies the target repository, PR, or issue.

## Required Context

- target repository;
- target issue/PR/branch when relevant;
- reason for read;
- artifacts read.

## Evidence

- target identity;
- source links or connector result;
- local summary or proposed next action;
- no external mutation confirmation.

## Rollback Or Correction

Read-only action has no external rollback. Correct local summaries through markdown correction or follow-up notes.

## Routing

`standard` for routine triage; `strong` for ambiguous review, CI, or project-impacting interpretation.

## Review Conditions

Review if read context drives project/capability/runtime truth changes.
