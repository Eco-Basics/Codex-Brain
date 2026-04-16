---
type: capability
status: active
capability_id: github-draft-pr-publish
created: 2026-04-15
---
# GitHub Draft PR Publish

## Purpose

Allow Codex Brain to publish a scoped branch and open a draft pull request only when explicitly requested.

## Allowed Scope

- create commits from scoped local changes;
- push a non-default branch;
- open a draft PR;
- update draft PR metadata when explicitly requested.

## Disallowed Scope

- merge PRs;
- push directly to protected, production, release, or default branches;
- repository administration;
- secrets, settings, webhooks, releases, deployments, packages, or CI mutation;
- publishing unrelated local changes.

## Approval Mode

`confirmed-action`: requires explicit confirmation for target repo, branch, commit scope, base branch, and draft PR intent.

## Required Context

- target repository;
- branch name;
- changed-file scope;
- base branch;
- verification result;
- rollback/correction path.

## Evidence

- approval evidence;
- local diff summary;
- commit SHA if created;
- pushed branch;
- draft PR URL or failure state;
- follow-up correction path.

## Rollback Or Correction

Closing an unwanted draft PR or deleting an unwanted branch requires explicit confirmation. Local corrections happen through follow-up commits or local file edits.

## Routing

`strong`/`high` by default because this creates external state.

## Review Conditions

Review on failed publish, unrelated local changes, ambiguous target, or any request to widen scope.
