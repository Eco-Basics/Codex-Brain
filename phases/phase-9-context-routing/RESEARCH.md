# Phase 9 Research

Status: completed
Phase: `Phase 9 - Context Packet And Model Routing Engine`

## P9-T1 Request Classification

Phase 9 implements deterministic request classification in `runtime/codex_brain_runtime/classification.py`.

Supported request classes:

- `capture`
- `daily_sync`
- `priority_review`
- `task_update`
- `decision_support`
- `runtime_admin`
- `general_conversation`

Classification records also include:

- confidence;
- risk level;
- ambiguity level;
- capability class;
- memory mutation candidate;
- blast radius;
- reasoning basis.

This is deliberately rule-based. The goal is not semantic perfection; it is a testable first runtime contract that can be improved later.

## P9-T2 Context Packet Assembly

Context packet assembly lives in `runtime/codex_brain_runtime/context_packet.py`.

The packet contains:

- request text and timestamp;
- classification;
- runtime contract flags;
- active artifact records selected from the Phase 8 manifest;
- owner references;
- evidence records;
- omissions.

The packet intentionally includes artifact records, not full artifact bodies. That keeps Phase 9 bounded and makes later context loading explicit.

## P9-T3 Model-Tier Routing Configuration

`codex-brain-runtime.json` now includes a `model_registry` shape with tier records.

The registry records:

- tier;
- provider;
- model;
- context limit;
- tool support;
- structured-output reliability;
- privacy note;
- cost class;
- latency class;
- availability;
- fallback tier.

The Phase 9 registry uses placeholder provider/model names because Phase 9 does not call providers. Exact provider choices remain runtime configuration and must not become durable policy.

## P9-T4 Routing Logs

Routing logs are appended locally by `runtime/codex_brain_runtime/routing_log.py`.

Log entries include:

- packet ID;
- task class;
- risk and ambiguity;
- blast radius;
- capability class;
- selected tier and effort;
- provider/model config record;
- route availability;
- routing reason;
- verification gates;
- explicit `external_side_effect: none`.

The CLI writes routing logs only when `--log` is passed.

## P9-T5 Response Shell

The response shell lives in `runtime/codex_brain_runtime/response.py`.

It returns JSON with:

- response type;
- packet ID;
- request class;
- selected route;
- assumptions;
- artifact links;
- confirmation prompts;
- routing log path when present;
- short message.

The response shell does not present model output as truth. It is a local runtime/admin shell ready for the Phase 10 chat surface.

## P9 Finding

Codex Brain now has a local request loop shape. It can classify a request, select bounded artifact context, choose an abstract route from runtime config, leave local routing evidence, and return a response shell without using external model APIs or side-effectful tools.
