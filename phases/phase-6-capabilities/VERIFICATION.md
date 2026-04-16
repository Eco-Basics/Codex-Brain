# Phase 6 Verification

## Checks

- dry run at least one approved GitHub workflow
- dry run at least one automation or webhook workflow
- test that disallowed actions remain explicitly out of scope
- test that a directionally approved but undefined side-effectful action is blocked until a capability record exists

## P6-T1 Definition Checks

- approved GitHub workflows are named and bounded
- each approved GitHub workflow has an approval mode
- each approved GitHub workflow has evidence requirements
- GitHub read, draft, local-change, publish, and comment/review paths are separated
- disallowed GitHub actions are explicit
- GitHub actions preserve P5-T4 writeback rules and P5-T6 logging expectations

## P6-T2 Definition Checks

- approved automation and webhook workflows are named and bounded
- each approved automation has a trigger rule
- each approved automation has an approval mode and evidence requirements
- local preparation, primary-channel surfacing, inbound webhook capture, and external side effects are separated
- inbound webhooks require source registration, verification, payload allowlist, dedupe, and destination mapping
- outbound notifications, external mutations, autonomous research, and automatic replies remain blocked

## P6-T3 Definition Checks

- approved mutating API workflows are named and bounded
- each approved API mutation has target, trigger, approval mode, evidence requirements, idempotency, and rollback/correction rules
- internal runtime mutations are separated from external service mutations
- GitHub API mutation is constrained to P6-T1 workflows
- automation and webhook triggers do not imply API mutation permission
- non-GitHub external API mutations remain blocked until later capability records exist

## P6-T4 Definition Checks

- capability record owner and path convention are defined
- capability lifecycle states are defined
- required capability template covers scope, triggers, approval mode, evidence, failure behavior, rollback/correction, logging, routing, dry-run path, and review conditions
- execution gate blocks side-effectful action when any required capability check fails
- capability changes that widen scope or autonomy require confirmation
- tools, tokens, connectors, automation events, role modes, and model confidence do not grant permission by themselves

## P6-T5 Definition Checks

- agent interaction classes are defined
- approved v1 agent workflows are named and bounded
- internal helper/reviewer behavior is separated from external agent communication or delegation
- user-mediated external agent output is treated as evidence, not truth
- external agent communication, delegation, monitoring, autonomous loops, credentials, external mutation, and direct memory mutation remain blocked without P6-T4 capability records
- role modes do not create agent permissions

## P6-T6 Definition Checks

- action-audit owners and entry template are defined
- preflight, approval, execution, post-state, verification, rollback/correction, failure, blocked-action, and dry-run evidence rules are defined
- workflow-family evidence rules cover GitHub, automation/webhooks, API mutation, capability changes, and agent interactions
- privacy/redaction rules prevent logs from becoming sensitive data dumps
- optional audit index owns visibility only, not evidence
- allowed and blocked capability walkthrough paths are defined

## Phase 6 Exit Checks

- GitHub workflows are explicit and bounded
- automation and webhook workflows have written contracts
- mutating API calls are not vague
- new side-effectful actions require capability records
- agent communication is explicit and governed
- each allowed side-effectful action leaves inspectable evidence and has defined failure handling

## Demo Or Walkthrough

- explain an approved capability record
- walk through an allowed action from request to evidence log
- show how a disallowed or undefined action is blocked
