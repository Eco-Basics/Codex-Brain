# Phase 6 Research

## Sources To Review

- `docs/foundation/intent.md`
- `REQUIREMENTS.md`
- `ROADMAP.md`
- `phases/phase-5-runtime/RESEARCH.md`
- `phases/phase-5-runtime/SUMMARY.md`
- `threads/runtime-reasoning-and-capability-risk-routing.md`
- `threads/self-evolution-and-feedback-loop.md`

## Research Focus

- first GitHub workflows
- first automation and webhook workflows
- first explicitly-defined mutating API workflows
- structure for approving a new capability
- rules for interacting with other agents
- logs and evidence for side-effectful actions

## Starting Questions

- Which GitHub actions should exist first, and what evidence do they need?
- Which automations are allowed now versus only directionally approved?
- Which API calls can mutate external systems, and what approval mode is required?
- What fields must every capability record include?
- How should Codex Brain communicate with other agents without creating hidden autonomy?
- What action-audit and rollback evidence is required for side effects?

## P6-T1 - First GitHub Workflows

P6-T1 defines the first GitHub workflows Codex Brain may support once implemented. These are operational capability boundaries, not a blanket approval to do anything a GitHub token permits.

The first GitHub workflows exist to reduce friction around project work while preserving the Phase 5 runtime contract:

- external side effects require an explicit capability record
- GitHub state is not durable memory truth by itself
- durable project/task/decision truth still belongs in markdown owners
- logs record what was read, proposed, changed, approved, and how to recover
- role mode does not change permission
- model routing escalates by risk, ambiguity, sensitivity, and blast radius

### GitHub Capability Classes

| Class | Description | Default approval mode |
| --- | --- | --- |
| `github-read` | Read repository, branch, commit, issue, PR, review, file, diff, status, and check-log context. | Allowed when Mithun identifies the target or asks for GitHub context. |
| `github-draft` | Draft issue text, PR text, review text, comments, commit messages, branch names, or local patch plans without posting. | Allowed as local/proposal work. |
| `github-workspace-change` | Modify the local workspace in response to GitHub context, such as addressing PR comments or CI findings. | Allowed when Mithun requested the work and the local owner is clear. External push still needs `github-publish`. |
| `github-publish` | Create/update a branch, create commits, push a branch, or open/update a draft PR. | Requires explicit user request or confirmation for the target repo, branch, and intended publish action. |
| `github-comment` | Post an issue comment, PR conversation comment, review comment reply, or PR review. | Requires explicit approval of target and final comment/review body unless Mithun supplied exact text and target. |
| `github-status-action` | Re-run checks, dispatch workflows, cancel runs, or otherwise mutate CI state. | Not approved in P6-T1; define later under automation/webhook rules if needed. |
| `github-admin` | Merge PRs, change repository settings, manage secrets, webhooks, permissions, branch protection, releases, packages, or collaborators. | Not approved in P6-T1. |

### Approved V1 Workflows

#### GH-W1 - Read And Triage GitHub Context

Codex Brain may read GitHub context when Mithun gives a repo, issue, PR, branch, commit, or URL, or asks a question that clearly requires that context.

Allowed actions:

- fetch repository metadata needed for the requested task
- fetch issue or PR metadata, comments, review comments, changed file lists, patches, and diffs
- fetch branch, commit, and file contents needed for analysis
- fetch status checks and CI logs for triage
- summarize findings and propose next local steps

Evidence requirements:

- target repository and object identifiers such as PR number, issue number, branch, commit SHA, check run, or URL
- timestamp or session context for the read
- artifacts read, including comments, diffs, logs, files, or statuses
- summary of relevant evidence, not copied full logs or large source dumps
- any omitted context that could affect confidence

Boundaries:

- read-only access does not authorize posting, pushing, labeling, assigning, closing, rerunning jobs, or changing repo state
- GitHub data used as durable project truth must be written to the canonical markdown owner with evidence links
- sensitive/private repository context should use stronger routing when it affects durable decisions or external mutation

Failure behavior:

- if the target cannot be accessed, record the failed target and error category
- do not guess from stale local context when current GitHub state matters
- ask Mithun for a target or permission fix when access is missing

#### GH-W2 - Draft GitHub Outputs Without Posting

Codex Brain may draft GitHub-facing text or plans without creating external side effects.

Allowed actions:

- draft PR titles, PR descriptions, issue bodies, review comments, review summaries, and commit messages
- draft branch names and local change plans
- prepare a proposed response to review feedback
- prepare a proposed issue or PR checklist

Evidence requirements:

- target repo/object when applicable
- source context used for the draft
- draft body or summary
- assumptions that need Mithun review before posting

Boundaries:

- a draft is not a GitHub action until posted
- generated text must not claim tests passed, bugs are fixed, or decisions are approved unless evidence exists
- posting the draft requires `github-comment` or `github-publish`

Failure behavior:

- if evidence is incomplete, mark the draft as conditional
- if target or audience is unclear, keep the result as a proposal and ask for confirmation

#### GH-W3 - Address PR Feedback Or CI Findings Locally

Codex Brain may use GitHub PR comments, review threads, diffs, and CI logs to make local workspace changes.

Allowed actions:

- inspect unresolved or relevant PR review comments
- inspect failing CI logs and changed files
- edit local files to address the feedback
- run local verification commands when available
- prepare a response describing what changed

Evidence requirements:

- target PR, review comment IDs or check names when available
- files changed locally
- local commands run and results
- unresolved feedback or test gaps
- whether any external update is still pending

Boundaries:

- local edits do not imply permission to push
- if feedback is ambiguous, conflicting, or changes project direction, ask Mithun or create a proposal
- do not mark a review thread resolved, post replies, re-run CI, or push commits without the relevant publish/comment approval

Failure behavior:

- leave a clear failure summary with the comment/check target and attempted verification
- preserve partial local edits only when they are coherent and reported
- do not hide unverified fixes behind confident GitHub-facing language

#### GH-W4 - Publish A Branch And Open Or Update A Draft PR

Codex Brain may publish work to GitHub when Mithun explicitly asks to create/update a PR, push a branch, or otherwise publish local changes.

Allowed actions:

- create a working branch from an appropriate base
- create one or more commits from scoped local changes
- push that branch to GitHub
- open a draft PR by default
- update an existing PR branch when that PR is the clearly requested target
- update PR title/body when part of the requested publish action

Approval mode:

- explicit request is sufficient when Mithun names the publish action and the target is clear, such as "open a draft PR" or "push this fix to PR 12"
- ask for confirmation before publishing when the repo, base branch, changed-file scope, branch name, PR target, or commit scope is unclear
- ask for confirmation before publishing when local changes include unrelated files or user changes that are not part of the requested work

Evidence requirements before publish:

- target repo and base branch
- changed-file list and summary of changes
- known uncommitted or unrelated changes
- verification commands run and results, or explicit note that verification was not run
- proposed commit message and PR title/body when generated by Codex Brain

Evidence requirements after publish:

- branch name
- commit SHA or SHAs
- PR URL/number when opened or updated
- pushed files summary
- external API result or error
- rollback/correction path

Rollback or correction behavior:

- for an unwanted draft PR, close the draft PR only after explicit confirmation
- for an unwanted branch, delete the branch only after explicit confirmation
- for an unwanted commit on an open PR branch, prefer a correcting commit unless Mithun explicitly requests history rewrite
- never force-push shared/protected branches by default

Boundaries:

- no direct push to protected, production, release, or default branches unless a later capability record explicitly allows it
- no merge, release creation, deployment trigger, package publication, repository setting change, secret change, webhook change, or permission change
- no force-push unless explicitly requested, target branch is safe, and rollback risk is stated

Failure behavior:

- if commit succeeds but push fails, report local commit SHA and push failure
- if push succeeds but PR creation fails, report branch URL/name and PR failure
- if partial external state exists, log it and propose the safest correction instead of retrying blindly

#### GH-W5 - Post Approved GitHub Comments Or Reviews

Codex Brain may post GitHub comments, review replies, or reviews only when the final target and body are approved.

Allowed actions:

- post a top-level issue or PR conversation comment
- reply to a specific PR review comment thread
- submit a PR review as comment-only, approval, or request-changes when Mithun explicitly asks for that review action
- add a simple reaction only when Mithun explicitly asks for that reaction on a specific target

Approval mode:

- if Mithun supplies exact text and target, that request is approval to post that exact text
- if Codex Brain drafts or materially edits the text, Mithun must approve the final body before posting
- requesting changes or approving a PR requires explicit review action confirmation

Evidence requirements:

- repo and issue/PR/comment target
- final body posted
- approval basis, such as exact user text or confirmed draft
- response ID or URL when available
- any failure returned by GitHub

Boundaries:

- do not post speculative claims, test results, commitments, or decisions without evidence
- do not resolve review threads unless a later workflow explicitly allows it
- do not approve a PR merely because local tests pass if review authority or project context is unclear
- do not post to unrelated repositories or issues based on inference alone

Failure behavior:

- if posting fails, report the body that was not posted and the error category
- do not repeatedly retry a failed post without checking whether the first attempt actually succeeded
- if a duplicate comment may have been posted, read the target before retrying

### Explicitly Out Of Scope For P6-T1

The following GitHub actions remain blocked until a later capability record exists:

- merging PRs
- closing issues or PRs as a project decision
- deleting branches, tags, releases, packages, or repositories except through a separately approved rollback
- changing repository settings, collaborators, teams, permissions, branch protection, Actions settings, secrets, variables, deploy keys, webhooks, or integrations
- dispatching, cancelling, approving, or rerunning GitHub Actions workflows
- creating releases, tags, deployments, or package publications
- opening issues or PRs on third-party repositories without explicit target and body approval
- approving dependency updates, security fixes, or generated code changes without review evidence
- autonomous GitHub polling, monitoring, labeling, assignment, triage, or notification
- using GitHub as the durable source of truth for Codex Brain memory

### Minimum GitHub Action Log Fields

Until P6-T6 defines the complete side-effect action audit model, GitHub actions should extend the P5-T6 log baseline with:

- `capability_id`: workflow ID such as `GH-W1`, `GH-W4`, or `GH-W5`
- `capability_class`: `github-read`, `github-draft`, `github-workspace-change`, `github-publish`, or `github-comment`
- `target`: repo plus issue, PR, branch, commit, check, comment, or URL
- `approval_mode`: implicit read, explicit request, confirmed draft, or blocked
- `approval_evidence`: user request, confirmation, exact supplied text, or reason blocked
- `external_side_effect`: none, branch pushed, PR opened/updated, comment posted, review submitted, or failed
- `artifacts_read`: linked files, diffs, comments, logs, statuses, or markdown owners
- `local_changes`: files changed and verification results when applicable
- `external_result`: branch, commit SHA, PR number/URL, comment URL/ID, API error, or unknown
- `rollback_or_correction`: close PR, delete branch, correcting commit, edit/delete comment if supported, or ask Mithun
- `verification`: checks run, checks skipped, CI status observed, or manual review needed

### Routing Expectations

GitHub read-only triage can usually use `standard` routing with `medium` effort when the target is clear and the output is non-consequential.

Escalate to `strong` or `second-pass` when:

- the action will publish externally
- the change affects roadmap, requirements, runtime behavior, memory contracts, capability policy, or project direction
- review comments or CI logs are ambiguous or conflicting
- private repository context is sensitive
- rollback would be hard
- a comment/review may create a commitment, approval, rejection, or public-facing statement

Use `frontier` or explicit Mithun confirmation for GitHub actions that would otherwise touch admin settings, security posture, releases, deployments, or irreversible state. Those actions are blocked in P6-T1 even if routing could handle the reasoning.

### P6-T1 Finding

The first GitHub workflows should be useful but narrow. Codex Brain may read GitHub context, draft GitHub-facing outputs, use PR/CI evidence for local edits, publish scoped branches and draft PRs on explicit request, and post approved comments or reviews. It may not merge, administer repositories, trigger CI workflows, manage secrets, publish releases, or run autonomous GitHub monitoring. Every GitHub workflow needs target identity, approval basis, linked evidence, external result, verification status, and a rollback or correction path.

### P6-T1 Intent Summary

`P6-T1` defines GitHub capability boundaries so project work can move through issues, PRs, reviews, and CI without giving Codex Brain vague repository autonomy. The useful v1 path is explicit: read, draft, edit locally, publish a scoped draft PR when asked, and post only approved text. Higher-risk GitHub actions remain blocked until they have their own capability records.

## P6-T2 - First Automation And Webhook Workflows

P6-T2 defines the first automation and webhook catalog. The key distinction is that automation may prepare, capture, queue, and log, but it may not become hidden external action.

P5-T5 already approved local background preparation. P6-T2 keeps that boundary and adds explicit rules for automation triggers and webhook intake.

Automation in this phase must preserve:

- primary-channel review as the default user-facing delivery path
- markdown artifacts as the durable memory boundary
- P5-T4 writeback rules for durable local writes
- P5-T6 operational evidence for every run, trigger, write, and failure
- P5-T7 routing by consequence, ambiguity, sensitivity, and blast radius
- capability records before side-effectful external actions

### Automation Capability Classes

| Class | Description | Default approval mode |
| --- | --- | --- |
| `automation-local-scheduled` | Local scheduled or event-triggered maintenance over markdown artifacts. | Allowed only for P5-T5-approved jobs and low-risk writes. |
| `automation-primary-channel` | Surfacing prepared prompts or review packets inside the private VPS browser chat. | Allowed at natural review moments or explicit request. |
| `webhook-inbound-capture` | Receive a pre-registered external webhook and preserve a bounded payload as capture/log/review input. | Requires source registration and payload allowlist before enabling. |
| `webhook-inbound-signal` | Receive external event metadata that creates a review signal, not an action. | Requires source registration, dedupe key, and owner mapping. |
| `automation-local-write` | Mutate local markdown as a low-risk consequence of a defined automation. | Allowed only when owner, evidence, and write class are clear under P5-T4. |
| `automation-outbound-notification` | Send email, SMS, push, chat-app, OS, or external notification messages. | Not approved in P6-T2. |
| `automation-external-mutation` | Trigger external workflows, API mutations, CI reruns, calendar updates, deployments, or service changes. | Not approved in P6-T2; define under P6-T3 or later specific records. |
| `automation-autonomous-research` | Run web/GitHub/X/provider research from a schedule or webhook without Mithun's active request. | Not approved in P6-T2. |

### Approved V1 Automation Catalog

#### AW-W1 - Local Runtime Readiness Automation

Codex Brain may run local readiness checks on startup, restart, phase boundary, or explicit admin request.

Allowed triggers:

- runtime startup or restart
- phase boundary
- explicit Mithun request for runtime status
- handoff or state update completion

Allowed actions:

- read `STATE.md`, `HANDOFF.md`, active phase artifacts, and relevant Phase 5/Phase 6 summaries
- identify missing anchors, stale state, incomplete handoff, or contract drift
- prepare a primary-channel readiness summary
- create or append operational log evidence once P5-T6 log artifacts exist

Direct writes allowed:

- none by default
- low-risk log entry when the log owner exists
- proposed state/handoff correction only when drift is detected

Evidence requirements:

- trigger
- artifacts read
- readiness result
- missing or stale artifact list
- proposed correction, if any
- whether no durable write occurred

Boundaries:

- do not rewrite state, handoff, requirements, roadmap, phase plan, or capability policy unless Mithun explicitly asks
- do not start external checks, provider calls, GitHub polling, or notifications
- do not treat missing optional anchors as failure

Failure behavior:

- report missing or unreadable artifacts in the primary channel
- log failure if possible
- do not guess active project state from stale memory

#### AW-W2 - Daily And Weekly Local Preparation Automation

Codex Brain may prepare local daily and weekly operating context using the P5-T5 job set.

Allowed triggers:

- first runtime activity after local date changes
- explicit start-of-day sync, end-of-day review, weekly review, reminder review, or planning request
- approved local review window if later configured

Allowed actions:

- create today's daily note from a blank template if absent
- create current weekly review plan from a blank template if absent
- scan tasks, plans, active priorities, Schedule Outlook, review-after dates, inbox review items, and orphaned proposals
- prepare reminder candidates, schedule conflict candidates, priority stale warnings, and weekly review candidates
- refresh visibility rows only when owning notes already support the update

Direct writes allowed:

- blank daily or weekly template creation
- low-risk visibility refreshes in indexes
- daily review signals or proposal lists that do not change owner truth
- operational log entry

Evidence requirements:

- trigger and date/window
- artifacts read
- created templates, if any
- candidates prepared and suppressed
- direct writes performed
- owner notes for each proposed durable change

Boundaries:

- do not send reminders outside the private browser chat
- do not update `Last surfaced` until a reminder is actually shown
- do not mark tasks done, cancelled, deferred, archived, or superseded unless Mithun explicitly asked
- do not promote profile preferences, project decisions, capability changes, or self-evolution changes in the background

Failure behavior:

- preserve partial local writes as explicit results
- avoid duplicate daily/weekly files on retry
- surface ambiguous owner conflicts as review prompts

#### AW-W3 - Primary-Channel Review Packet Surfacing

Codex Brain may surface prepared automation outputs inside the private VPS browser chat.

Allowed triggers:

- Mithun opens or uses the primary channel after a relevant local preparation run
- explicit request such as "what needs review?"
- natural review moments such as start-of-day, end-of-day, weekly review, reminder review, or active-priorities review

Allowed actions:

- show one to three highest-value candidates by default
- explain why each candidate is being surfaced
- link owning markdown artifacts
- offer next actions such as keep, snooze, dismiss, escalate, clarify, create task, or review later
- record what was surfaced and what Mithun chose when that affects future review

Direct writes allowed:

- log surfaced candidates and user choice
- update owning task/plan/daily/weekly/index artifacts only through P5-T4 rules

Evidence requirements:

- prepared packet/run ID
- candidates shown and suppressed
- owner links
- user response or no-response state
- resulting writeback/proposal/log IDs

Boundaries:

- surfacing in the primary channel is not an external notification
- do not repeatedly surface the same candidate without new context
- do not infer a stable notification preference from one dismissal or snooze
- do not convert surfaced candidates into durable truth without owner updates

Failure behavior:

- if the packet is stale, say so and refresh only local context if safe
- if owner links are missing, show the uncertainty and ask for clarification
- avoid nag loops after a no-response

#### AW-W4 - Inbound Webhook Capture To Review Queue

Codex Brain may receive inbound webhooks only as bounded evidence capture and review-queue input.

Allowed triggers:

- a pre-registered webhook source sends an event to a configured endpoint

Source registration requirements:

- source name and owner
- endpoint purpose
- secret or verification method
- accepted event types
- payload allowlist
- dedupe key
- destination owner or review queue
- retention policy for raw payload excerpts
- failure-contact or fallback path

Allowed actions:

- verify the webhook signature or shared secret
- accept only allowlisted fields
- create a `capture`, `source`, `log`, daily review signal, or inbox review item depending on ownership clarity
- store raw payload excerpts only when needed as evidence
- preserve the event ID, source, timestamp, and source URL or object ID
- prepare a review prompt for the next primary-channel moment

Direct writes allowed:

- log entry for accepted/rejected webhook
- inbox review item when ownership is unclear
- capture/source note when the source contract clearly maps the event to preserved evidence
- daily review signal when the event is day-level operating context

Evidence requirements:

- source registration ID
- event type
- event ID or dedupe key
- verification result
- accepted fields
- rejected fields or reason blocked
- owner/review destination
- created artifacts

Boundaries:

- webhook intake may not trigger external replies beyond the minimal HTTP acknowledgement
- webhook intake may not run research, contact people, post to GitHub, send notifications, dispatch workflows, or mutate external services
- webhook payloads are not trusted durable truth until normalized through the existing ingestion/writeback rules
- unknown sources, failed verification, unsupported event types, and overbroad payloads are rejected or logged as blocked

Failure behavior:

- reject unverifiable events
- dedupe repeated events before writing
- preserve enough failure context to debug without storing unnecessary sensitive payload
- never retry an external sender by initiating outbound contact

#### AW-W5 - Inbound GitHub Event Signal

Codex Brain may process GitHub webhook events as review signals only if the repository webhook already exists and the source is registered. P6-T2 does not authorize creating or changing GitHub webhooks; P6-T1 treats repository webhook administration as out of scope.

Allowed event families:

- PR opened, updated, reviewed, or checks completed
- issue opened or commented
- CI status changed

Allowed actions:

- verify source and event identity
- dedupe event delivery
- create a log entry or review queue item
- link to the GitHub object for later GH-W1 read/triage
- prepare a primary-channel prompt such as "PR 12 has new review feedback; review it?"

Direct writes allowed:

- log entry
- review queue item
- daily review signal when relevant to current work

Evidence requirements:

- repo and event type
- delivery ID or dedupe key
- GitHub object URL or ID
- verification result
- created local artifact
- next proposed GitHub workflow, usually GH-W1 read/triage

Boundaries:

- no automatic GitHub comment, review, label, assignment, close, merge, rerun, or branch update
- no autonomous GitHub polling
- no repository webhook creation or setting changes
- no CI rerun or workflow dispatch

Failure behavior:

- reject unverified deliveries
- suppress duplicate deliveries
- if payload is insufficient, create a prompt to run GH-W1 later rather than guessing

#### AW-W6 - Manual Or Local Webhook Test

Codex Brain may support a local/manual webhook test path to verify that an endpoint can receive, verify, dedupe, and log an event without triggering downstream side effects.

Allowed triggers:

- explicit Mithun request to test a configured webhook endpoint
- local development test event

Allowed actions:

- receive a test payload
- verify expected secret/signature behavior
- write a test log entry
- report accepted/rejected status in the primary channel

Direct writes allowed:

- test log entry
- no durable capture/source/task/project writes unless explicitly requested after review

Evidence requirements:

- endpoint/source tested
- payload classification as test
- verification result
- dedupe behavior
- log artifact

Boundaries:

- test events must not trigger real workflows
- test secrets or payloads must not be copied into durable notes unnecessarily
- successful endpoint test does not approve a production webhook source

Failure behavior:

- report failed verification or malformed payload
- do not weaken source verification to make a test pass

### Directionally Approved But Not Operational In P6-T2

The following automation categories may be useful later, but P6-T2 does not approve them:

- external reminder notifications through email, SMS, push, OS, Slack, Discord, Telegram, or similar channels
- outgoing webhooks to Zapier, Make, n8n, Slack, Discord, GitHub, deployment systems, CRM tools, or other external services
- GitHub Actions workflow dispatch, rerun, cancellation, or approval
- external calendar event creation, update, deletion, invite handling, or reminder creation
- autonomous web, GitHub, X, or provider research runs
- scheduled self-improvement evaluator runs that fetch external sources
- deployment, release, package publication, or infrastructure automation
- automated financial, purchasing, account, permission, or security actions
- automatic replies to people or agents
- long-running pollers that monitor external systems without a bounded review purpose

These require later capability records with explicit scope, trigger conditions, approval mode, evidence requirements, failure behavior, and rollback/correction expectations.

### Automation Trigger Rules

Every approved automation must have a bounded trigger.

Allowed trigger sources:

- runtime startup or restart
- local date/week change observed during runtime activity
- explicit Mithun request
- primary-channel review moment
- local artifact writeback completion
- review-after date reached during a local review scan
- pre-registered inbound webhook delivery
- local development test event

Blocked trigger sources:

- high-frequency polling by default
- external web scraping schedules
- inferred urgency without an owner note
- unregistered webhooks
- unverified webhook payloads
- vague "when something changes" automation
- any trigger whose first action is an external mutation

### Automation Evidence Requirements

Each automation run should record enough evidence to answer:

- what automation ran
- why it ran
- what triggered it
- whether the trigger was allowed
- what artifacts or payloads it read
- what local writes it performed
- what candidates it produced
- what it suppressed and why
- whether any external side effect occurred
- what approval basis existed
- how to retry safely
- what Mithun still needs to review

Minimum fields:

- `automation_id`
- `capability_class`
- `trigger`
- `trigger_source`
- `approval_mode`
- `approval_evidence`
- `input_artifacts_or_payload`
- `verification_result`
- `dedupe_key`
- `local_writes`
- `external_side_effect`
- `outputs_prepared`
- `suppressed_outputs`
- `failure_state`
- `retry_policy`
- `next_review_surface`

### Idempotency And Retry Rules

Automation must be safe to rerun.

Before writing, it should check:

- canonical destination path
- existing event ID or dedupe key
- existing daily/weekly template
- existing dashboard row
- existing proposal text
- existing log run ID

Retry rules:

- no tight retry loops
- no duplicate notes for the same event
- no repeated primary-channel surfacing without changed context
- no automatic fallback from local preparation to external mutation
- if partial writes happened, report them and resume from known state

### Routing Expectations

Use local rules or low-cost routes for deterministic local scans, dedupe, schema checks, and simple packet preparation.

Use `standard` with `medium` effort when an automation prepares a richer review packet from multiple local artifacts.

Escalate to `strong` or second-pass when:

- source ownership is ambiguous
- webhook payloads conflict with existing durable truth
- candidate outputs affect project, profile, runtime, model, or capability policy
- the automation would create a durable proposal with broad consequences
- sensitive payloads or private repository data are involved

Stop rather than escalate automatically when the next step would be an external side effect that lacks a capability record.

### P6-T2 Finding

The first automation catalog should make Codex Brain prepared, not autonomous. Approved v1 automation may run local readiness checks, prepare daily and weekly context, surface review packets in the private browser chat, receive pre-registered inbound webhooks as bounded evidence, and turn GitHub webhook deliveries into local review signals. It may not send external notifications, trigger external workflows, mutate external services, run autonomous research, or contact people and agents.

### P6-T2 Intent Summary

`P6-T2` defines automation as governed preparation plus bounded intake. The useful v1 path is local schedules, primary-channel surfacing, and verified inbound webhook capture that produces logs, captures, sources, daily signals, or review queue items. Any outbound notification, workflow dispatch, external mutation, autonomous research, or automatic reply remains blocked until a later capability record explicitly approves it.

## P6-T3 - First Mutating API Workflows

P6-T3 defines the first API mutation records. The rule is simple: an API endpoint, SDK, connector, or webhook handler being technically available does not make mutation approved.

Mutating API workflows include any call that changes state through an API boundary, including private runtime APIs, GitHub APIs, webhook registration APIs, provider configuration APIs, calendar APIs, notification APIs, deployment APIs, or third-party service APIs.

P6-T3 keeps v1 narrow:

- GitHub mutation is allowed only through the P6-T1 workflows that already have records.
- Local/private runtime mutation is allowed only through the records below.
- Inbound webhook intake remains governed by P6-T2 and may not turn into outbound mutation.
- All other external service mutations remain blocked until later capability records exist.

### API Mutation Capability Classes

| Class | Description | Default approval mode |
| --- | --- | --- |
| `api-internal-runtime-state` | Mutate private Codex Brain runtime state such as review packet state, surfaced candidate state, or local queue entries. | Allowed when tied to explicit primary-channel interaction or approved automation. |
| `api-internal-config` | Mutate private runtime configuration such as webhook source registrations or provider registry metadata. | Requires explicit confirmation because it changes future behavior. |
| `api-local-log-state` | Create/update runtime log, run, or action-audit records through an internal API. | Allowed as evidence for an approved workflow. |
| `api-github-mutation` | Mutate GitHub state through P6-T1 publish or comment/review records. | Governed only by P6-T1 approval modes. |
| `api-external-service-mutation` | Mutate any non-GitHub third-party service such as calendar, notification, deployment, CRM, payment, document, chat, or task systems. | Not approved in P6-T3. |
| `api-admin-security-mutation` | Mutate credentials, secrets, permissions, user accounts, repository/admin settings, infrastructure settings, billing, or security posture. | Not approved in P6-T3. |

### Approved V1 API Capability Records

#### API-W1 - Internal Review Queue Mutation

Codex Brain may use a private runtime API to create, update, dismiss, snooze, or mark reviewed local review queue items that represent prepared prompts, reminder candidates, automation outputs, webhook capture candidates, or proposal packets.

Allowed triggers:

- explicit Mithun choice in the private browser chat
- approved local automation producing a review packet
- start-of-day, end-of-day, weekly review, reminder review, or active-priorities review
- retry or recovery of an existing queue item using its stable ID

Allowed mutations:

- create review queue item
- update item status such as `new`, `surfaced`, `snoozed`, `dismissed`, `accepted`, `needs-clarification`, or `converted-to-owner-update`
- attach owner links and evidence links
- record surfaced timestamp after the item was actually shown
- record user response summary
- mark duplicate/superseded by linking to the surviving item

Approval mode:

- direct when the mutation records Mithun's explicit primary-channel choice
- direct when a defined automation creates a low-risk local review item
- confirmation required before accepting a queue item in a way that mutates canonical owner truth

Evidence requirements:

- queue item ID
- source workflow such as `AW-W2`, `AW-W3`, `AW-W4`, `AW-W5`, or manual request
- trigger and timestamp
- owning artifact or review destination
- evidence links
- prior status and new status
- user choice when applicable
- resulting writeback/proposal/log ID if the queue item led to durable mutation

Rollback or correction:

- status changes should be append-only or recoverable through state history
- mistaken dismissal may reopen the item
- mistaken snooze may clear or change snooze date
- mistaken acceptance requires correction in the canonical owner, not only queue state

Boundaries:

- review queue state is operational state, not durable project truth
- accepting a queue item does not by itself update tasks, plans, projects, profile, decisions, or capabilities
- no external notification or API mutation may be triggered by queue state changes
- queue deletion is not allowed by default; prefer `dismissed`, `superseded`, or archive state

Failure behavior:

- if queue mutation fails, preserve the surfaced response in the session/log context
- do not repeat the same mutation in a loop
- if state is ambiguous after failure, read before retrying

#### API-W2 - Internal Webhook Source Registry Mutation

Codex Brain may use a private runtime API to create, update, disable, or rotate local records for inbound webhook sources. This record governs only Codex Brain's local source registry; it does not create or change webhooks in external services.

Allowed triggers:

- explicit Mithun request to add, test, disable, or update an inbound webhook source
- explicit setup flow for an approved P6-T2 inbound webhook
- security recovery request such as disabling a source or rotating a local secret

Allowed mutations:

- create webhook source registration
- update source name, owner, accepted event types, payload allowlist, destination mapping, dedupe key rule, retention rule, or status
- disable a webhook source
- rotate the local verification secret or expected signature config
- record test status for a source

Approval mode:

- explicit confirmation required for create, enable, destination change, payload allowlist expansion, secret rotation, or retention expansion
- explicit request is sufficient for disabling a source
- local/manual test status updates are allowed when Mithun requested the test

Evidence requirements:

- source registration ID
- requested mutation
- prior config and new config summary
- approval evidence
- verification method
- payload allowlist
- destination owner or review queue
- retention rule
- test result when applicable

Rollback or correction:

- disable source immediately on suspected bad registration or verification failure
- restore prior config from recorded previous state when safe
- rotate local secret if exposure is suspected
- do not attempt to modify external webhook provider settings unless a later capability record allows it

Boundaries:

- this workflow may not create, update, or delete webhooks in GitHub, Slack, Zapier, Make, n8n, calendar tools, deployment systems, or any external provider
- widening accepted event types or payload fields requires confirmation
- failed verification never downgrades security requirements
- webhook registry changes do not approve downstream actions

Failure behavior:

- fail closed by leaving the source disabled or unchanged
- log attempted config mutation and failure reason
- do not accept events for a partially configured source

#### API-W3 - Internal Provider Registry Metadata Mutation

Codex Brain may update a private runtime provider registry that describes available model/provider routes. This supports P5-T7 without hardcoding model choices into durable policy.

Allowed triggers:

- explicit Mithun request to refresh provider availability
- runtime/admin review
- implementation-time setup or maintenance
- provider route failure requiring local registry status update

Allowed mutations:

- update provider availability status
- update tier mapping candidate
- update context limit, structured-output reliability note, privacy note, cost/latency class, fallback note, or last verified date
- mark provider route disabled or unavailable
- record provider route failure evidence

Approval mode:

- direct for marking a provider unavailable after a failed route
- confirmation required before enabling a new provider for sensitive context or durable writeback routes
- confirmation required before changing default model tier routing behavior

Evidence requirements:

- provider entry ID
- source of verification
- prior metadata and new metadata summary
- route affected
- privacy/cost/sensitivity note
- approval evidence if enabling or changing default behavior
- fallback route if disabled

Rollback or correction:

- restore prior metadata from registry history when incorrect
- disable provider route if privacy, reliability, cost, or availability is uncertain
- route sensitive or consequential tasks away from uncertain providers until confirmed

Boundaries:

- provider registry metadata is runtime configuration, not durable project policy
- this workflow may not create provider accounts, update billing, change API keys, or modify external provider settings
- this workflow may not bypass P5-T7 routing, P5-T4 writeback, or Phase 6 capability requirements

Failure behavior:

- if verification is inconclusive, mark the entry `needs-review` rather than current
- if registry write fails, use previous known-good routing or stop when no acceptable route exists

#### API-W4 - Internal Action Audit And Log Mutation

Codex Brain may use a private runtime API to create or append operational log entries for approved workflows, including GitHub actions, automation runs, webhook intake, queue updates, failures, and future side-effect actions.

Allowed triggers:

- any approved workflow that requires operational evidence
- failure or partial-write recovery
- restart recovery
- explicit runtime/admin inspection request

Allowed mutations:

- create action-audit record
- append trace entry
- record approval status
- record artifacts read
- record local writes
- record external side-effect result
- record failure and retry state
- link durable markdown owners

Approval mode:

- direct when logging evidence for an approved workflow
- direct when logging a blocked action or failure
- confirmation not required unless the log entry would expose sensitive content beyond the approved local log scope

Evidence requirements:

- action/run/log ID
- source workflow ID
- trigger and approval status
- artifacts or payloads read
- writes or external side effects
- failure/retry state
- owner links
- omitted sensitive details when applicable

Rollback or correction:

- logs should be append-corrected rather than silently rewritten
- incorrect entries should receive a correction entry with reason and evidence
- sensitive overcapture should be redacted or moved according to later log governance, preserving an audit note that redaction happened

Boundaries:

- logs are operational evidence, not canonical project/task/profile/decision truth
- logs should summarize and link rather than copy large payloads, source text, secrets, or private transcripts
- log mutation may not be used to claim an action succeeded if the external result is unknown

Failure behavior:

- if log creation fails, surface the missing evidence risk in the primary channel
- preserve enough local/session context to retry once
- do not execute additional side-effectful actions when audit logging is unavailable for workflows that require it

#### API-W5 - P6-T1 GitHub API Mutation Bridge

Codex Brain may call GitHub's API only for the mutating actions already approved in P6-T1.

Allowed mutations:

- branch creation/update, commit push, and draft PR creation/update under `GH-W4`
- approved issue/PR comments, review replies, reviews, and reactions under `GH-W5`

Approval mode:

- exactly as defined by P6-T1

Evidence requirements:

- exactly as defined by P6-T1, plus API request ID or response ID when available

Boundaries:

- no GitHub merge, admin, settings, secrets, webhooks, releases, deployments, packages, CI dispatch/rerun/cancel, autonomous monitoring, or third-party-repo posting beyond P6-T1 approval
- no treating a GitHub API token as general repository autonomy

Failure behavior:

- exactly as defined by P6-T1
- after uncertain failure, read current GitHub state before retrying

### Explicitly Blocked API Mutations In P6-T3

The following remain blocked until later capability records exist:

- external notifications: email, SMS, push, OS alerts, Slack, Discord, Telegram, or similar messages
- external calendar event create/update/delete, invite response, reminder creation, attendee management, or calendar sync
- outgoing webhooks to automation platforms or third-party services
- GitHub workflow dispatch/rerun/cancel, merge, release, deployment, package, webhook, secret, setting, or permission mutations
- deployment, infrastructure, DNS, hosting, server, database, queue, cron, or storage mutations outside the private Codex Brain runtime
- provider account, billing, API key, organization, permission, or security setting changes
- payment, purchasing, financial, account, legal, medical, or identity-system mutations
- automated replies to people or agents
- autonomous external research runs that fetch or mutate external sources
- destructive operations such as deletion of external resources, hard resets, force pushes, or irreversible archive actions

### API Mutation Evidence Requirements

Every mutating API call must record:

- `api_workflow_id`
- `capability_class`
- `target_system`
- `target_object`
- `mutation_type`
- `trigger`
- `approval_mode`
- `approval_evidence`
- `pre_state_summary`
- `requested_change`
- `verification_or_guard_check`
- `api_result`
- `post_state_summary`
- `idempotency_key`
- `external_side_effect`
- `local_owner_links`
- `rollback_or_correction`
- `failure_state`

For internal runtime API calls, `target_system` is the private Codex Brain runtime. For GitHub API calls, P6-T1 supplies the workflow-specific evidence details.

### API Approval Modes

| Approval mode | Meaning | Allowed use |
| --- | --- | --- |
| `direct-internal-evidence` | Runtime writes operational state/log evidence for an already approved workflow. | API-W1 status/log state and API-W4 audit logs. |
| `explicit-request` | Mithun directly asks for the mutation and the target is clear. | Disable webhook source, mark queue item, run local test, P6-T1 GitHub publish/comment when target is clear. |
| `confirmed-config-change` | Mithun confirms the final config mutation before execution. | Enable webhook source, widen payload allowlist, enable provider route, change default route behavior. |
| `confirmed-external-mutation` | Mithun confirms the target, final action, expected side effect, and rollback/correction path. | Future external API records; not generally available in P6-T3 except P6-T1 GitHub actions. |
| `blocked` | Capability record absent or action outside approved scope. | All undefined external mutations. |

### Idempotency And Safety Rules

Mutating API workflows must be designed to avoid duplicate or unclear state.

Required safeguards:

- stable target ID
- idempotency key when the API supports it
- pre-state read or local prior-state record when mutation risk is nontrivial
- post-state verification when available
- no blind retry after ambiguous failure
- no mutation if approval target does not match current target
- no mutation if the rollback/correction path is unknown for consequential actions

### Relationship To P6-T2 Automation

Automation may trigger an API workflow only if that API workflow has its own approval record.

Examples:

- AW-W5 may create a review signal for a GitHub event, but it may not comment on GitHub unless GH-W5 approval exists.
- AW-W4 may capture a webhook payload, but it may not call an external service in response.
- AW-W2 may prepare a reminder candidate, but it may not send an external notification.
- AW-W3 may record a user's primary-channel dismissal through API-W1, but it may not mutate task truth unless P5-T4 writeback rules allow it.

### Routing Expectations

Internal low-risk API mutations can use local rules or `standard` routing when the owner, trigger, approval mode, and idempotency key are clear.

Escalate to `strong`, second-pass, or explicit confirmation when:

- the mutation changes future runtime behavior
- the mutation enables a webhook source, provider route, or broader payload intake
- the mutation affects sensitive context handling
- failure could produce duplicate external state
- the target system is external
- rollback is uncertain

Stop rather than execute when:

- there is no capability record
- the approval target is ambiguous
- the API token has broader power than the requested workflow
- post-state cannot be verified and the mutation is consequential

### P6-T3 Finding

The first mutating API workflows should approve only narrow internal runtime mutation plus the GitHub mutations already governed by P6-T1. Codex Brain may mutate private review queue state, webhook source registry records, provider registry metadata, and operational action-audit logs under explicit rules. Other external API mutations remain blocked even if an automation, webhook, token, connector, or SDK exists.

### P6-T3 Intent Summary

`P6-T3` prevents "the API is available" from becoming permission. The v1 API mutation path is explicit: internal queue/config/log mutations are allowed only with target, approval, evidence, idempotency, and correction rules, while GitHub mutation remains constrained by P6-T1. Calendar, notification, deployment, provider-account, security, payment, agent-reply, and other third-party mutations are blocked until they get their own capability records.

## P6-T4 - Capability Approval Structure

P6-T4 defines the structure for approving any new capability. This is the reusable gate that prevents side-effectful actions from being added through convenience, available tools, installed tokens, model confidence, automation triggers, or role-mode pressure.

A capability record is required before Codex Brain may execute any new side-effectful action that is not already covered by P6-T1, P6-T2, or P6-T3.

### Capability Record Owner

Capability records use the canonical `capability` note type defined earlier in the project.

Recommended path:

- `05-system/capabilities/<capability-id> - <short-name>.md`

Capability records own operational permission boundaries. They do not own:

- durable project truth
- task or plan state
- profile truth
- decision rationale beyond the capability approval itself
- implementation code
- operational logs

Related owners:

- `decision` notes own consequential approval rationale when needed
- `log` notes own execution evidence
- `task` or `plan` notes own implementation work
- `project` or `roadmap` artifacts own project direction

### Capability Lifecycle Status

Capability records should use existing Phase 2 status values in frontmatter, but the body must include a capability lifecycle section.

Capability lifecycle states:

| State | Meaning | May execute? |
| --- | --- | --- |
| `proposed` | Candidate capability exists but is not approved. | No. |
| `drafting` | Scope and evidence requirements are being defined. | No. |
| `review-needed` | Record is complete enough for Mithun review. | No. |
| `approved-for-dry-run` | May run only against test targets or no-op/dry-run paths. | Dry run only. |
| `approved-limited` | May run inside explicit target/scope/rate limits. | Yes, within limits. |
| `active` | Operationally approved in its defined scope. | Yes, within scope. |
| `paused` | Temporarily disabled without revoking the record. | No. |
| `superseded` | Replaced by another capability record. | No. |
| `revoked` | Explicitly no longer approved. | No. |

The lifecycle state lives in the body, not as a new global frontmatter status set.

### Required Capability Record Template

Every capability record must include:

```markdown
# <Capability Name>

type: capability
status: active
created: YYYY-MM-DD
updated: YYYY-MM-DD
source_ref: <request, decision, phase research, or proposal link>
confidence: <low|medium|high>
recency: current

## Capability Summary

- Capability ID:
- Capability class:
- Short description:
- User-facing purpose:
- Owner:
- Related requirements:
- Related workflows:

## Lifecycle

- State:
- Approved by:
- Approval date:
- Review after:
- Supersedes:
- Superseded by:

## Scope

### Allowed

-

### Not Allowed

-

### Target Systems

-

### Target Objects

-

### Data Boundaries

-

## Trigger Conditions

### Allowed Triggers

-

### Blocked Triggers

-

### Rate And Frequency Limits

-

## Approval Mode

- Default approval mode:
- When explicit request is enough:
- When confirmation is required:
- When second-pass review is required:
- When the action is blocked:

## Required Context

-

## Evidence Requirements

### Before Execution

-

### During Execution

-

### After Execution

-

## Verification And Guard Checks

-

## Failure Behavior

-

## Rollback Or Correction

-

## Logging Requirements

-

## Routing Requirements

- Minimum model tier:
- Minimum reasoning effort:
- Escalation triggers:
- Sensitive-context restrictions:

## Dry Run

- Dry-run path:
- Test target:
- Expected evidence:

## Examples

### Allowed Example

-

### Blocked Example

-

## Open Questions

-
```

The implementation may store some fields in structured runtime configuration, but the durable approval contract must remain inspectable from markdown.

### Required Fields

At minimum, a capability record is incomplete until it defines:

- capability ID
- capability class
- lifecycle state
- owner
- source/provenance
- user-facing purpose
- allowed actions
- disallowed actions
- target systems
- target objects
- data boundaries
- trigger conditions
- blocked triggers
- approval mode
- required context
- evidence requirements before/during/after execution
- verification and guard checks
- failure behavior
- rollback or correction path
- logging requirements
- routing requirements
- dry-run or test path
- review date or review condition

### Approval Modes

Capability records may use these approval modes:

| Approval Mode | Meaning | Typical Use |
| --- | --- | --- |
| `blocked` | The capability may not execute. | Undefined or revoked capabilities. |
| `draft-only` | Codex Brain may draft or propose, but not execute. | New outbound actions, uncertain integrations. |
| `dry-run-only` | Codex Brain may run against test/no-op targets. | Capability validation. |
| `explicit-request` | Mithun's direct request is enough when target and scope are clear. | Low-risk scoped actions. |
| `confirmed-action` | Codex Brain must ask for confirmation immediately before execution. | External side effects, ambiguous targets. |
| `confirmed-config` | Mithun must confirm config changes that affect future behavior. | Webhook/provider/default-route changes. |
| `per-run-approval` | Every execution requires confirmation even if capability is active. | Higher-risk external actions. |
| `limited-autonomous` | May run without per-run approval only within strict triggers, limits, evidence, and rollback rules. | Future low-risk automation after evidence exists. |

`limited-autonomous` should be rare in v1. It requires bounded targets, rate limits, strong logs, idempotency, failure handling, and a clear pause/revoke path.

### Capability Approval Flow

New capabilities move through this flow:

```text
request or discovered need
-> capture/proposal with source evidence
-> draft capability record
-> identify risks, scope, triggers, evidence, failure, rollback
-> dry-run plan
-> Mithun review
-> lifecycle state update
-> implementation task if needed
-> dry run or limited execution
-> log result
-> review/adjust/pause/activate
```

The runtime may help draft the record, but drafting a record does not approve execution.

### Execution Gate

Before executing a side-effectful capability, Codex Brain must check:

1. Is there a capability record?
2. Is the lifecycle state executable for this action?
3. Is the requested action inside `Allowed` scope?
4. Is the target system/object inside scope?
5. Is the trigger allowed?
6. Is the approval mode satisfied?
7. Is required context loaded?
8. Are evidence requirements available?
9. Have guard checks passed?
10. Is logging available?
11. Is rollback or correction defined?
12. Does model/routing meet the record's routing requirements?

If any answer fails, the action is blocked or becomes a proposal.

### Scope Rules

Capability scope must be narrow enough to inspect.

Good scope:

- "Open a draft PR in repository X from a feature branch after local verification summary exists."
- "Accept inbound webhook events from source Y for event type Z and write review queue items only."
- "Update internal review queue item status after Mithun clicks dismiss/snooze/accept."

Bad scope:

- "Manage GitHub."
- "Notify me."
- "Sync my calendar."
- "Automate deployments."
- "Use Slack."
- "Run research."

If scope cannot be written precisely, the capability remains `draft-only` or `blocked`.

### Trigger Rules

Allowed triggers must be concrete.

Allowed trigger examples:

- explicit Mithun request
- primary-channel confirmation
- runtime startup
- first interaction after local date change
- approved review window
- pre-registered verified webhook event
- manual test event

Blocked trigger examples:

- vague urgency
- broad polling
- unregistered external events
- model inference that "this would be helpful"
- an external event that directly causes an outbound mutation
- a role-mode label such as assistant/cofounder/coach/friend

Role mode may change response emphasis, but it never triggers capability execution by itself.

### Evidence And Logging Rules

Every capability record must say what evidence is needed before, during, and after execution.

Evidence should include:

- user request or approval
- loaded context
- target identity
- source artifacts or payloads
- pre-state when relevant
- guard checks
- action attempted
- result
- post-state when available
- failure state
- rollback/correction action
- owner links

Logs own execution evidence. Capability records own permission boundaries. Do not copy full logs into the capability record unless the event itself changes the permission boundary.

### Failure And Rollback Rules

Every capability must define failure behavior before execution.

Required failure decisions:

- whether to retry
- how many retries are allowed
- when to stop
- what state to read before retry
- what partial state may exist
- how Mithun is informed
- what rollback/correction is possible
- what must be logged
- when the capability pauses itself

For irreversible actions, "rollback not possible" is not enough. The record must define a correction path, compensating action, or explicit reason the capability remains blocked.

### Review, Pause, And Revocation

Capability records must include a review condition.

Review may be triggered by:

- date
- number of executions
- failure
- sensitive-data exposure
- target expansion request
- scope expansion request
- user complaint or friction signal
- provider/API behavior change
- implementation change

Any capability may be paused when:

- it fails ambiguously
- logs are missing
- approval mode is unclear
- target scope was exceeded
- provider behavior changed
- sensitive data handling is uncertain
- Mithun asks to stop

Revoked capabilities may not execute until a new approval record supersedes them.

### Capability Change Rules

Capability changes require the same discipline as capability creation.

Confirmation is required when a change:

- widens allowed actions
- adds target systems
- adds target objects
- adds trigger types
- lowers approval requirements
- increases autonomy
- increases rate/frequency
- broadens payload/data fields
- changes rollback behavior
- changes routing to a weaker model
- enables external side effects

Narrowing scope, pausing, disabling, or tightening evidence requirements may be applied directly when clearly requested or required for safety.

### Capability Record Examples

#### Example: Safe Record Summary

```markdown
## Capability Summary

- Capability ID: GH-W4
- Capability class: github-publish
- Short description: Push scoped branch and open/update draft PR.
- User-facing purpose: publish reviewed local work for collaboration.
- Owner: Codex Brain runtime capability governance.
- Related requirements: R8, R10, R11, R17, R19.
- Related workflows: P6-T1.
```

This is safe only because scope, approval, evidence, failure, and rollback are separately defined.

#### Example: Blocked Record Summary

```markdown
## Capability Summary

- Capability ID: EXT-NOTIFY-001
- Capability class: automation-outbound-notification
- Short description: Send external reminders.
- Lifecycle state: proposed
```

This cannot execute until it defines channel, recipients, triggers, noise controls, content rules, opt-out/pause behavior, logs, and correction path.

### P6-T4 Finding

New side-effectful actions need a durable capability record before execution. The record must define scope, lifecycle, owner, triggers, approval mode, evidence, required context, guard checks, failure behavior, rollback/correction, logging, routing, dry-run path, and review conditions. Tools, tokens, installed connectors, automation events, and model confidence do not grant permission by themselves.

### P6-T4 Intent Summary

`P6-T4` turns capability approval into a repeatable operating contract. Codex Brain can propose new abilities, but it cannot execute them until the markdown capability record is explicit enough to inspect, test, log, pause, and revoke. This keeps autonomy capability-based instead of vague, role-based, or tool-availability-based.

## P6-T5 - Initial Rules For Interacting With Other Agents

P6-T5 defines how Codex Brain may interact with other agents without creating hidden delegation, hidden outreach, hidden memory mutation, or hidden side effects.

An "agent" means any autonomous or semi-autonomous system that can produce analysis, draft outputs, take tool actions, communicate externally, or influence state. This includes internal helper/subagents, external AI assistants, automation agents, coding agents, browser agents, research agents, chat bots, workflow agents, and human-facing agent services.

P6-T5 does not authorize new external communication. It defines the boundary for agent interaction and leaves side-effectful agent communication behind P6-T4 capability records.

### Agent Interaction Classes

| Class | Description | Default approval mode |
| --- | --- | --- |
| `agent-internal-helper` | Bounded helper inside Codex Brain's runtime/trust boundary that can analyze, draft, inspect, or verify but cannot communicate externally or mutate durable state directly. | Allowed for bounded non-side-effectful work when logged or summarized. |
| `agent-internal-reviewer` | Bounded second-pass reviewer for high-risk proposals, capability changes, or ambiguous synthesis. | Allowed as review/proposal support; cannot approve actions. |
| `agent-user-mediated-external-input` | Mithun provides output from another agent for Codex Brain to ingest, critique, or normalize. | Allowed as capture/source/evidence with provenance caveats. |
| `agent-prompt-draft` | Codex Brain drafts a prompt or message that Mithun may send to another agent. | Allowed as draft-only. |
| `agent-external-communication` | Codex Brain sends a message, prompt, task, file, or instruction to another external agent/service. | Not approved in P6-T5. |
| `agent-external-delegation` | Codex Brain assigns work to an external agent or agent platform and later consumes results. | Not approved in P6-T5. |
| `agent-autonomous-loop` | Agents call other agents, poll for results, or execute chained tasks without primary-channel review. | Not approved in P6-T5. |

### Core Agent Rules

- Agent interaction never changes Codex Brain's durable memory ownership rules.
- Agent output is not truth by itself; it is evidence, draft material, or a proposal until normalized.
- No agent may receive broader permissions than Codex Brain has for the same task.
- No role mode may authorize agent communication or delegation.
- No internal helper may directly write durable truth, execute side-effectful tools, contact people, contact external agents, or approve its own recommendations.
- No external agent may be contacted, prompted, or delegated to by Codex Brain without a capability record.
- Sensitive context should not be shared with any agent unless the capability record or provider registry explicitly allows it.
- Agent results that affect project, profile, runtime, model-routing, or capability truth require owner updates, evidence links, and confirmation where applicable.

### Approved V1 Agent Workflows

#### AG-W1 - Internal Helper Analysis Or Drafting

Codex Brain may use an internal helper agent or sub-agent for bounded analysis, drafting, exploration, or verification when the helper stays inside the same runtime/trust boundary and performs no external side effects.

Allowed tasks:

- summarize a bounded set of loaded artifacts
- inspect a bounded part of the local codebase or markdown workspace
- draft a proposal, comment, prompt, plan, or checklist
- compare options or identify risks
- perform second-pass critique of a draft, capability record, or proposed change
- run read-only analysis or produce a local patch only when the main runtime owns final review and integration

Approval mode:

- direct when the work is non-side-effectful, bounded, and within loaded context
- explicit request or confirmation required when the helper would receive sensitive context, broad workspace access, or a task touching profile/project/runtime/capability truth

Evidence requirements:

- delegated task summary
- helper type or route
- input artifacts/context shared
- output received
- confidence or limitations
- main-runtime review result
- durable owner updates, if any

Boundaries:

- internal helpers do not have independent identity, memory, permission, or truth ownership
- internal helpers cannot communicate with Mithun as separate companions
- internal helpers cannot contact external services, people, agents, or APIs
- internal helpers cannot commit, push, post, send, merge, deploy, notify, or mutate external state
- internal helper output must be reviewed by the main runtime before user-facing claims or durable writeback

Failure behavior:

- if helper output conflicts with loaded evidence, treat it as a conflict and review manually
- if helper scope drifts, discard or narrow the result
- if helper context was insufficient, mark output as draft/low-confidence
- do not let a failed helper route block a simple task when the main runtime can proceed safely

#### AG-W2 - Internal Second-Pass Review

Codex Brain may use an internal reviewer for higher-risk reasoning, but review is not approval.

Allowed triggers:

- project, roadmap, runtime, model-routing, capability, or profile changes
- ambiguous merge/correction/archive/delete decisions
- side-effectful capability proposals
- sensitive-context routing decisions
- user request for deeper review

Allowed actions:

- critique a proposal
- identify missing evidence
- identify capability-boundary violations
- test whether scope, approval, rollback, and logging are sufficient
- recommend escalation, confirmation, or blocking

Approval mode:

- direct as a reasoning support step
- Mithun confirmation still required when the underlying change requires confirmation

Evidence requirements:

- reviewed artifact or proposal
- review questions asked
- reviewer output summary
- issues found
- final main-runtime decision

Boundaries:

- second-pass review cannot approve execution
- second-pass review cannot lower approval mode
- second-pass review cannot replace Mithun confirmation
- reviewer output does not become durable truth without owner updates

Failure behavior:

- if review is inconclusive, preserve the uncertainty and escalate or ask Mithun
- if reviewer and main runtime disagree on a consequential point, treat it as a conflict requiring stronger review or confirmation

#### AG-W3 - User-Mediated External Agent Output Intake

Codex Brain may receive output from an external agent when Mithun provides it directly in the primary channel or as a file/source for ingestion.

Allowed actions:

- treat the external agent output as `capture` or `source` evidence depending on provenance
- summarize, critique, compare, or normalize it under existing ingestion/writeback rules
- extract tasks, decisions, research questions, or proposals only when ownership is clear
- preserve uncertainty about source quality, prompt context, and model/provider identity

Approval mode:

- direct for local analysis or capture
- confirmation required before durable project/profile/runtime/capability truth changes based on the output

Evidence requirements:

- who or what produced the output, if known
- when Mithun provided it
- original prompt/context if available
- external agent/tool/provider if available
- raw output or preserved excerpt/link
- limitations and confidence
- downstream owner links if normalized

Boundaries:

- external agent output is not a source of truth by default
- do not infer stable profile truth from another agent's summary
- do not treat another agent's action claims as verified without evidence
- do not contact the external agent for clarification unless a capability record allows it

Failure behavior:

- if provenance is unclear, route to inbox/review or preserve as low-confidence capture
- if claims are consequential, require evidence or confirmation
- if output conflicts with canonical owners, preserve conflict rather than overwriting truth

#### AG-W4 - Draft External Agent Prompts Without Sending

Codex Brain may draft prompts, task briefs, review requests, or instructions that Mithun may manually send to another agent.

Allowed actions:

- draft a prompt for another AI assistant
- draft a task brief for a coding/research/review agent
- define expected inputs, outputs, constraints, and evidence requirements
- warn about sensitive context that should not be shared
- prepare acceptance criteria for Mithun to use

Approval mode:

- direct as draft-only work

Evidence requirements:

- intended external agent or class, if known
- prompt/task draft
- sensitive-context warnings
- expected output and verification criteria
- assumptions

Boundaries:

- Codex Brain does not send the prompt
- Codex Brain does not monitor the external agent
- Codex Brain does not treat the drafted prompt as approval to execute
- prompt drafts should not include secrets or sensitive personal context unless Mithun explicitly requests that content and the risk is stated

Failure behavior:

- if target agent capabilities are unknown, keep the prompt generic
- if requested prompt would disclose risky context, flag the risk and offer a redacted draft

#### AG-W5 - Agent Result Normalization

Codex Brain may normalize results from internal helpers or user-mediated external agents into canonical markdown owners only under existing writeback rules.

Allowed actions:

- create/update captures or sources for raw outputs
- create task, decision, research, synthesis, project, profile candidate, capability proposal, or log updates when ownership is clear
- add origin `## Outputs` links only after downstream notes exist
- mark unresolved conflicts or low-confidence claims

Approval mode:

- direct for low-risk captures/sources and clear local notes
- proposal or confirmation required for consequential durable truth

Evidence requirements:

- agent output source
- raw output link or preserved excerpt
- normalization target
- owner rationale
- confidence and conflicts
- user confirmation when required

Boundaries:

- do not let agent output bypass provenance, recency, safe-edit, merge, correction, conflict, or archival invariants
- do not create stable profile facts from one external-agent summary
- do not update capability/runtime policy from an agent recommendation without P6-T4 flow

Failure behavior:

- preserve raw output before synthesis
- route unclear owner assignments to review
- do not overwrite canonical truth on agent confidence alone

### Explicitly Blocked Agent Interactions In P6-T5

The following are blocked until later capability records exist:

- sending messages, prompts, tasks, files, links, or context to external agents
- asking an external agent to contact people, services, repositories, calendars, or systems
- autonomous agent-to-agent chains
- external research-agent runs that browse or scrape without explicit request and source scope
- agent monitoring, polling, or callback loops
- giving external agents API keys, secrets, credentials, tokens, or account access
- letting another agent commit, push, post, merge, deploy, notify, schedule, purchase, or mutate services on Codex Brain's behalf
- accepting another agent's "done" claim as verified execution evidence
- allowing agents to update Codex Brain memory directly
- creating role-specific agents with separate memory, truth standards, or permission models

### Agent Context Sharing Rules

Before sharing context with any agent, Codex Brain must classify:

- agent type: internal helper, internal reviewer, user-mediated external output, or external agent
- trust boundary
- context sensitivity
- data owner
- task purpose
- output use
- retention expectation
- whether a capability record allows the sharing

Internal helpers should receive the smallest context packet that can answer the delegated task.

External agents receive no context directly in P6-T5. Mithun may manually provide context elsewhere, but Codex Brain should warn when a drafted prompt includes sensitive or broad context.

### Agent Output Trust Rules

Agent output should be labeled by use:

| Output Use | Treatment |
| --- | --- |
| Draft text | Can be edited or proposed. |
| Analysis | Useful input, not truth. |
| Claim about external state | Needs source evidence or direct verification. |
| Claim about completed action | Needs action log, API result, commit/status, or other execution evidence. |
| Recommendation | Proposal until approved. |
| Profile inference | Candidate only; needs repeated evidence or confirmation. |
| Capability/runtime change | Proposal through P6-T4. |

Agent output should not receive higher trust merely because it came from a stronger model or specialized agent.

### Agent Logging Requirements

Agent interaction logs should record:

- `agent_workflow_id`
- `agent_class`
- `agent_name_or_route`
- `trust_boundary`
- `delegated_task`
- `context_shared`
- `sensitivity_level`
- `approval_mode`
- `output_received`
- `main_runtime_review`
- `durable_writeback`
- `blocked_actions`
- `failure_state`

P6-T6 will later generalize side-effect action logs. Until then, agent interactions should use the P5-T6 log baseline and avoid copying large or sensitive outputs unnecessarily.

### Relationship To Role Modes

Role modes are not agents.

- Cofounder mode may propose strategy but cannot create an external strategy agent.
- Coach mode may surface accountability but cannot create pressure/nag agents.
- Assistant mode may organize execution but cannot delegate externally.
- Friend mode may preserve continuity but cannot bypass evidence or permission.

Any agent interaction follows the same capability boundary regardless of role mode.

### Relationship To P6-T4

External agent communication is a side-effectful capability.

Before Codex Brain may directly contact, prompt, delegate to, monitor, or receive callbacks from an external agent, a capability record must define:

- target agent/provider
- allowed messages/tasks
- data boundaries
- trigger conditions
- approval mode
- evidence requirements
- output verification
- failure handling
- pause/revoke behavior
- rollback/correction path

### P6-T5 Finding

Initial agent interaction should be local, explicit, and provenance-aware. Codex Brain may use internal helpers for bounded analysis or second-pass review, ingest user-mediated external agent outputs as evidence, draft prompts for Mithun to send manually, and normalize agent results under existing writeback rules. It may not contact, delegate to, monitor, chain, or empower external agents without a P6-T4 capability record.

### P6-T5 Intent Summary

`P6-T5` keeps agents subordinate to the companion product. Internal helpers can improve reasoning and drafting, but they do not create separate companions, memories, permissions, or truth standards. External agents remain user-mediated or draft-only until explicit capability records govern communication, context sharing, verification, failure, and rollback.

## P6-T6 - Logs And Evidence For Side-Effectful Actions

P6-T6 defines action-audit and rollback-evidence rules for side-effectful capabilities. It extends the P5-T6 logging baseline without changing canonical ownership: `log` notes own operational evidence, `capability` notes own permission boundaries, and the relevant task/plan/project/decision/profile/research notes own durable truth.

The goal is that every allowed side-effectful action can be inspected after the fact:

- what was requested
- why the action was allowed
- what capability record governed it
- what context and evidence were loaded
- what approval existed
- what target was changed
- what actually happened
- what verification ran
- what failed or partially completed
- what rollback or correction is possible
- what still needs Mithun review

### Action-Audit Owners

Action-audit evidence lives in canonical `log` notes under `05-system/logs/`.

Recommended paths:

- `05-system/logs/YYYY-MM-DD Capability Actions.md`
- `05-system/logs/YYYY-MM-DD Runtime Session - <short-label>.md`
- `05-system/logs/YYYY-MM-DD Background Runs.md`
- `05-system/logs/YYYY-MM-DD Runtime Failures.md`

The implementation may also keep structured runtime state for fast lookup, but the durable audit trail must be representable in markdown logs.

Action logs do not own:

- capability permission boundaries
- durable task or project state
- profile truth
- final decisions
- source/capture evidence
- provider registry truth

They link to the owners that do.

### Action-Audit Entry Template

Every side-effectful action should have a structured entry with these fields:

```markdown
### Action <action_id> - <short label>

- Time:
- Request/source:
- Capability ID:
- Capability lifecycle state:
- Capability class:
- Workflow ID:
- Actor:
- Role mode:
- Target system:
- Target object:
- Trigger:
- Approval mode:
- Approval evidence:
- Required context loaded:
- Artifacts/payloads read:
- Pre-state summary:
- Guard checks:
- Routing:
- Intended mutation or side effect:
- Execution result:
- External result ID/URL:
- Post-state summary:
- Verification:
- Durable writeback:
- Rollback or correction:
- Failure state:
- Follow-up required:
- Links:
```

For read-only or draft-only workflows, a shorter P5-T6 log entry may be enough. For external side effects, publish/comment actions, config changes, webhook registry changes, API mutations, or capability changes, this action-audit entry is required.

### Required Action IDs

Each side-effectful action needs a stable ID.

Recommended format:

- `act-YYYYMMDD-HHMMSS-<short-suffix>`

Related IDs:

- `run_id` for automation or job run
- `trace_id` for runtime trace
- `write_id` for local durable writeback
- `failure_id` for failures
- `rollback_id` for rollback or correction
- `capability_id` for governing capability record
- external provider IDs such as PR number, comment ID, webhook delivery ID, API request ID, commit SHA, or event ID

### Preflight Evidence

Before execution, the runtime must record or be able to reconstruct:

- user request or trigger
- governing capability record
- lifecycle state
- allowed scope match
- target identity
- approval mode and approval evidence
- required context loaded
- artifacts or payloads read
- pre-state when available
- guard checks
- idempotency key when relevant
- routing decision when it matters
- rollback/correction plan
- log destination

If preflight evidence is incomplete for a side-effectful action, the action is blocked or becomes a proposal.

### Approval Evidence

Approval evidence must be specific enough to distinguish permission from general intent.

Valid approval evidence examples:

- exact user request with target and action
- explicit confirmation of final action body or config
- approved capability lifecycle state plus trigger and scope match
- confirmed draft text and destination
- dry-run approval for a test target

Invalid approval evidence examples:

- "Mithun probably wants this"
- role mode, such as assistant mode
- a broad past preference
- model confidence
- installed token or connector availability
- inbound webhook event
- output from another agent
- a task title without target and action

### Execution Evidence

During execution, the action log should capture:

- API/tool called or local workflow executed
- target object actually used
- request body summary, excluding secrets or excessive payload
- external result ID or URL
- local writes performed
- status returned by the system
- elapsed timing when useful
- whether the result is known, failed, or uncertain

Logs should summarize sensitive payloads and link to durable evidence rather than copying secrets, full transcripts, large logs, or private source material.

### Post-State And Verification Evidence

After execution, the runtime should record:

- post-state summary
- verification command, query, or check performed
- verification result
- remaining uncertainty
- whether durable owners were updated
- whether origin `## Outputs` links were updated
- whether a follow-up review is needed

For external mutations, verification should read the target state when feasible. If post-state cannot be verified, the log must say so and mark the result as uncertain.

### Rollback And Correction Evidence

Every action record must include one of:

- rollback completed
- rollback available but not run
- correction completed
- correction proposed
- rollback not possible; compensating action defined
- rollback/correction unknown; capability paused or blocked

Rollback/correction evidence should include:

- rollback ID
- rollback trigger
- target object
- prior state
- correction action
- result
- post-correction verification
- residual risk
- whether Mithun confirmation was required

Actions with no credible rollback or correction path should be blocked unless the capability record explicitly allows the risk and requires confirmation.

### Failure Evidence

Failures must leave enough evidence to recover safely.

Failure logs should include:

- failure ID
- action ID
- capability ID
- target
- phase of failure: preflight, execution, verification, writeback, logging, rollback
- known completed steps
- unknown state
- partial external state
- partial local writes
- retry eligibility
- required read-before-retry target
- safe next action
- whether capability should pause

No blind retry after ambiguous failure. If the action might have succeeded externally, read the target state before retrying.

### Blocked Action Evidence

Blocked side-effect attempts should be logged when meaningful.

Log a blocked action when:

- no capability record exists
- lifecycle state is not executable
- target or trigger is out of scope
- approval evidence is missing
- required context is missing
- guard checks fail
- logging is unavailable
- rollback/correction is undefined
- routing requirements are not met
- user request asks to bypass capability boundaries

Blocked action logs should record the requested action, missing requirement, and safest next step. They should not shame or over-explain; they should make the boundary inspectable.

### Dry-Run Evidence

Dry runs are allowed only when the capability lifecycle permits them.

Dry-run logs should record:

- dry-run target
- simulated action
- guard checks
- expected external side effect
- evidence that no real external side effect occurred
- gaps before real execution
- whether the dry run changes capability readiness

Dry-run success does not automatically move a capability to active. The lifecycle state must be updated through the capability approval flow.

### Evidence By Workflow Family

#### GitHub

GitHub action logs must include the P6-T1 fields:

- repo
- issue/PR/comment/branch/commit/check target
- approval evidence
- final body when posting
- branch/commit/PR/comment IDs when publishing
- verification or skipped-verification note
- rollback/correction path

For uncertain post/push failures, read current GitHub state before retrying.

#### Automation And Webhooks

Automation logs must include the P6-T2 fields:

- automation ID
- trigger and trigger source
- source registration ID for webhooks
- verification result
- dedupe key
- accepted/rejected fields
- local writes
- candidates prepared and suppressed
- next review surface
- explicit confirmation that no external side effect occurred unless later capability records authorize one

#### API Mutation

API mutation logs must include the P6-T3 fields:

- API workflow ID
- target system/object
- mutation type
- pre-state or guard check
- API result
- post-state when available
- idempotency key
- external side effect
- rollback/correction

#### Capability Changes

Capability record changes must log:

- capability ID
- prior lifecycle state
- new lifecycle state
- scope changes
- trigger changes
- approval-mode changes
- routing changes
- data-boundary changes
- who approved the change
- why confirmation was or was not required

Any change that widens scope or autonomy requires confirmation evidence.

#### Agent Interactions

Agent interaction logs must include the P6-T5 fields:

- agent workflow ID
- agent class
- trust boundary
- context shared
- output received
- main-runtime review
- durable writeback, if any
- blocked external actions
- failure state

External agent communication remains blocked without a capability record, so logs should mostly cover internal helper use, user-mediated intake, prompt drafts, or blocked requests.

### Privacy And Redaction

Action logs should be useful without becoming a sensitive data dump.

Rules:

- never log secrets, tokens, passwords, private keys, or full credentials
- summarize large payloads and link to owner artifacts
- avoid copying full external logs unless needed and safe
- redact unnecessary personal or private context
- record that redaction happened when it affects auditability
- keep enough target identity to recover action state

If redaction removes evidence needed for trust, link to the secure owner or mark the action as requiring manual review.

### Action Audit Index

An optional audit dashboard may exist as an `index` note:

- `05-system/indexes/Capability Action Audit.md`

It may summarize:

- recent actions
- blocked actions
- failed actions
- pending rollbacks/corrections
- paused capabilities
- open review items

The index owns visibility only. The log notes own action evidence.

### Phase 6 Walkthrough Checks

Any allowed capability should be explainable through this path:

```text
request or trigger
-> capability record
-> preflight evidence
-> approval evidence
-> action execution
-> action log
-> verification
-> durable owner update or proposal
-> rollback/correction path
```

Any blocked capability should be explainable through this path:

```text
request or trigger
-> missing/invalid capability check
-> blocked action log or response
-> proposal or next safe step
```

### Phase 6 Exit Finding

Phase 6 is complete for design purposes. Codex Brain now has explicit boundaries for GitHub work, automation and webhook intake, mutating API calls, capability approval, agent interaction, and side-effect action evidence.

The autonomy model is operational enough for a real pilot because useful actions now have a gate:

- capability record
- approval mode
- evidence requirements
- logging
- verification
- failure handling
- rollback or correction
- pause/revoke path

Side-effectful behavior remains narrow. Anything outside the defined records is blocked or becomes a proposal.

### P6-T6 Intent Summary

`P6-T6` makes side effects auditable. Codex Brain should be able to say what it did, why it was allowed, what evidence it used, what changed, how it verified the result, and how to correct or roll back. This turns capability governance from static permission text into inspectable operating behavior.
