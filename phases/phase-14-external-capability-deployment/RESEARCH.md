# Phase 14 Research

Status: completed
Phase: `Phase 14 - External Capability Pilot And Deployment Hardening`

## P14-T1 Private Runtime Deployment

Phase 14 added deployment templates:

- `deploy/README.md`;
- `deploy/codex-brain.env.example`;
- `deploy/codex-brain.service.example`.

The runtime also exposes a deployment readiness check:

- `PYTHONPATH=runtime python3 -m codex_brain_runtime phase14 deployment-readiness`

Current finding on 2026-04-16: Mithun provided the Phase 14 deployment decisions.

- Access mode: SSH tunnel.
- VPS: `204.168.209.135`.
- SSH user and port: `root`, port `22`.
- Existing repo path: `/root/Codex-Brain`.
- Token handling: generate during deployment; do not commit the token.
- Permissions: SSH access, systemd install/update, service user creation/use, and service restart are approved.
- Persistent storage: within the deployed project directory, with durable logs under `05-system/logs/`.
- Draft PR publish pilot: explicitly not approved.

SSH transport was initially reachable, but authentication failed:

```text
root@204.168.209.135: Permission denied (publickey,password).
```

The auth issue was resolved by copying the Windows-mounted VPS key into Linux `~/.ssh/codex_brain_vps` with `0600` permissions.

Deployment result:

- `/root/Codex-Brain` existed but was empty.
- `/root` is `0700`, so the app could not safely run from `/root/Codex-Brain` as the unprivileged service user.
- The deployed app path is `/opt/codex-brain`.
- Service user: `codex`.
- systemd unit: `/etc/systemd/system/codex-brain.service`.
- Service name: `codex-brain`.
- Bind address: `127.0.0.1:8765`.
- Access mode: SSH tunnel.
- Production token: generated on the VPS and stored only in `/opt/codex-brain/deploy/codex-brain.env`.
- Persistent logs: `/opt/codex-brain/05-system/logs`.

During deployment, the startup log was found to print the token. `runtime/codex_brain_runtime/chat_server.py` was changed to print only the base localhost URL, the production token was rotated, and the service was restarted. The active journal tail no longer includes the token.

## P14-T2 Provider Registry Refresh

Provider registry refresh lives in `runtime/codex_brain_runtime/phase14.py`.

The refreshed runtime config maps abstract tiers to current provider records while preserving the Phase 5 rule that exact provider/model names are runtime configuration, not durable policy.

OpenAI's official GPT-5.4 guidance was checked during Phase 14:

- `https://developers.openai.com/api/docs/guides/latest-model`
- `https://developers.openai.com/api/docs/models`

Relevant Phase 14 conclusions:

- `gpt-5.4` is the default route for important general-purpose, coding, and agentic work;
- `gpt-5.4-mini` and `gpt-5.4-nano` are the smaller/faster routes;
- `gpt-5.4` supports a 1M token context window;
- provider calls remain not invoked by the local runtime.

Applied runtime mapping:

- `local-rules`: `local-runtime` / `deterministic-rules`;
- `economy`: `openai` / `gpt-5.4-nano`;
- `standard`: `openai` / `gpt-5.4-mini`;
- `strong`: `openai` / `gpt-5.4`;
- `frontier`: `openai` / `gpt-5.4`;
- `second-pass`: `openai` / `gpt-5.4`.

## P14-T3 GitHub Read/Triage Integration

GitHub read/triage uses the active `github-read-triage` capability record.

The GitHub connector inspected `Eco-Basics/Codex-Brain` read-only:

- repository: `Eco-Basics/Codex-Brain`;
- default branch: `main`;
- visibility: `public`;
- repository size: `0`;
- issues returned: `0`;
- pull requests returned: `0`.

Local evidence was written to:

- `05-system/github/triage-20260415T105135Z-Eco-Basics-Codex-Brain.md`.

No GitHub labels, comments, branches, commits, pull requests, settings, or CI state were changed.

## P14-T4 Draft-Only GitHub Pilot

The draft-only GitHub pilot uses the active `github-draft-output` capability record.

Local proposal created:

- `05-system/proposals/github-draft-20260415T105140Z-Eco-Basics-Codex-Brain.md`.

The draft summarizes the read-only repo finding and recommends a future baseline commit/draft PR only after explicit approval of branch, scope, verification, and rollback path.

No GitHub post, commit, push, branch, PR, label, reaction, or CI mutation occurred.

## P14-T5 Optional Draft-PR Publish Pilot

Not run.

Reason: the `github-draft-pr-publish` capability requires explicit confirmation for target repo, branch, commit scope, base branch, verification result, and rollback/correction path. The user requested Phase 14 broadly but did not explicitly approve draft PR publication, and the local repo still has no baseline commit.

## P14 Finding

The provider refresh, GitHub read/triage integration, draft-only pilot, and private VPS deployment are implemented and verified. Phase 14 is complete. Phase 15 still needs to be defined or confirmed in `ROADMAP.md` before the project state advances.
