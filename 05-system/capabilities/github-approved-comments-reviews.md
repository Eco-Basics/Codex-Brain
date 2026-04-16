---
type: capability
status: active
capability_id: github-approved-comments-reviews
created: 2026-04-15
---
# GitHub Approved Comments And Reviews

## Purpose

Allow Codex Brain to post GitHub comments or reviews only when the target and final body are approved.

## Allowed Scope

- post an approved issue/PR comment;
- reply to an approved review thread;
- submit an approved PR review body and action.

## Disallowed Scope

- unapproved comments;
- implied approval from draft text;
- broad PR approval/request-changes without explicit review action confirmation;
- merge, CI mutation, labels, settings, releases, deployments, or admin actions.

## Approval Mode

`per-run-approval`: every post requires explicit final target and final body approval.

## Required Context

- target repository;
- PR/issue/comment ID;
- final body;
- approval evidence;
- source evidence for factual claims.

## Evidence

- target identity;
- approved body;
- external result ID or URL;
- verification result;
- correction path.

## Rollback Or Correction

Correction usually means a follow-up comment or edited comment when available. Deleting comments or changing review state requires explicit confirmation and may be blocked by platform limits.

## Routing

`strong`/`high` for reviews or sensitive comments; `standard`/`medium` may be enough for low-risk approved comments with exact supplied text.

## Review Conditions

Review if the comment changes project direction, commits to external action, or includes sensitive context.
