---
type: capability
status: active
capability_id: github-draft-output
created: 2026-04-15
---
# GitHub Draft Output

## Purpose

Allow Codex Brain to draft GitHub-facing text without posting it.

## Allowed Scope

- draft issue comments;
- draft PR descriptions;
- draft review comments;
- draft commit messages;
- draft branch names;
- draft local patch plans.

## Disallowed Scope

- posting or submitting drafted text;
- committing, pushing, opening PRs, approving, requesting changes, or labeling;
- implying user approval from draft creation.

## Approval Mode

`draft-only`: no external side effect is allowed.

## Required Context

- target repository or PR when known;
- intended audience;
- source evidence for claims;
- explicit marker that output is a draft.

## Evidence

- draft body;
- source artifacts read;
- unresolved assumptions;
- confirmation needed before posting.

## Rollback Or Correction

No external rollback because no external write occurs. Correct drafts locally.

## Routing

`standard` for routine drafts; `strong` for sensitive, contentious, or high-impact GitHub communication.

## Review Conditions

Review if draft text would make commitments, accept blame, approve changes, or alter project direction.
