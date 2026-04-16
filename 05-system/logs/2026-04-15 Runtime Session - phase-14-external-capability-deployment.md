# Runtime Session - Phase 14 External Capability Pilot And Deployment Hardening

Date: 2026-04-15
Status: completed
Active Phase: `Phase 14 - External Capability Pilot And Deployment Hardening`
Active Task: `P14-T1 - Deploy the private chat runtime to the VPS`

## Summary

Implemented Phase 14 local deployment readiness, provider registry refresh, GitHub read/triage evidence capture, draft-only GitHub proposal output, and private VPS deployment. The runtime is live under `/opt/codex-brain` as systemd service `codex-brain` and is accessible through SSH tunnel mode.

## Completed

- added `runtime/codex_brain_runtime/phase14.py`;
- added Phase 14 CLI workflows;
- added token-gated `/api/phase14`;
- added Phase 14 tests;
- added deployment templates under `deploy/`;
- refreshed `codex-brain-runtime.json` provider registry;
- captured GitHub read-only evidence under `05-system/github/`;
- created draft-only GitHub proposal under `05-system/proposals/`.
- deployed the runtime to `/opt/codex-brain` on the VPS;
- installed and started `codex-brain.service`;
- fixed startup logging to avoid printing the token;
- rotated the production token after the logging fix.

## Verification

- `PYTHONPATH=runtime python3 -m unittest discover -s tests` passed with 37 tests.
- local `PYTHONPATH=runtime python3 -m codex_brain_runtime phase14 deployment-readiness` returned blocked as expected because checked-in config uses `local-dev-token`.
- remote deployment readiness under `/opt/codex-brain` returned `ready` with 0 blockers.
- remote full test suite passed with 37 tests.
- remote continuity check passed.
- systemd service, health endpoint, auth gating, authenticated UI/API, Phase 14 API readiness, and log persistence were verified.
- `PYTHONPATH=runtime python3 -m codex_brain_runtime phase14 provider-refresh --apply` passed.
- GitHub connector read of `Eco-Basics/Codex-Brain` passed without mutation.
- `PYTHONPATH=runtime python3 -m codex_brain_runtime phase14 github-triage ...` passed.
- `PYTHONPATH=runtime python3 -m codex_brain_runtime phase14 github-draft ...` passed.

## External Side Effects

- GitHub read: performed.
- GitHub mutation: omitted.
- Provider API calls: omitted.
- VPS/SSH/systemd mutation: performed with user approval.
- DNS/firewall mutation: omitted.
- Deployment: performed to `/opt/codex-brain`.
- Draft PR publish: omitted.

## Remaining Open Items

- `ROADMAP.md` has no Phase 15 section yet.
- Draft PR publish remains intentionally skipped unless Mithun later approves branch, scope, verification, and rollback details.

## Next

Phase 14 is complete. Define or confirm Phase 15 before advancing project state.

`HANDOFF.md` now records the completed deployment and next-phase boundary. `ROADMAP.md` currently has no Phase 15 section; define or confirm the Phase 15 roadmap slice before changing `STATE.md` to Phase 15.

## Resume Attempt - 2026-04-16

Mithun provided the Phase 14 deployment decisions:

- Access mode: SSH tunnel.
- VPS: `204.168.209.135`.
- SSH user and port: `root`, port `22`.
- Existing repo path: `/root/Codex-Brain`.
- Token handling: generate during deployment.
- Permissions granted: SSH, systemd install/update, service user create/use, and service restart.
- Persistent storage: inside the deployed project directory.
- Draft PR publish pilot: no.

SSH transport reached the host, but authentication failed:

```text
root@204.168.209.135: Permission denied (publickey,password).
```

Verification rerun:

- `PYTHONPATH=runtime python3 -m unittest discover -s tests` passed with 37 tests.
- `PYTHONPATH=runtime python3 -m codex_brain_runtime phase14 deployment-readiness` remained locally blocked because checked-in config uses `local-dev-token`.
- `PYTHONPATH=runtime python3 -m codex_brain_runtime continuity-check ...` passed.

External side effects:

- SSH login attempt: performed.
- VPS mutation: omitted.
- Token generation/install: omitted.
- systemd/service user changes: omitted.
- GitHub mutation or draft PR publish: omitted.

SSH authentication was later resolved in the same 2026-04-16 deployment session.

## Deployment Completion - 2026-04-16

Deployment result:

- SSH key used from this workspace: `~/.ssh/codex_brain_vps`.
- Existing VPS path `/root/Codex-Brain` was empty.
- `/root` was not readable by the unprivileged service user, so the deployed path is `/opt/codex-brain`.
- Service user: `codex`.
- systemd service: `codex-brain`.
- Unit path: `/etc/systemd/system/codex-brain.service`.
- Bind address: `127.0.0.1:8765`.
- Access mode: SSH tunnel.
- Production token: generated on the VPS and stored only in `/opt/codex-brain/deploy/codex-brain.env`.
- Persistent logs: `/opt/codex-brain/05-system/logs`.

Security correction during deployment:

- The runtime startup log printed the token during the first service start.
- `runtime/codex_brain_runtime/chat_server.py` was updated to print only `http://127.0.0.1:8765/`.
- The production token was rotated after the fix.
- The service was restarted and the active journal tail no longer prints the token.

Verification:

- SSH authentication passed.
- Remote full test suite passed with 37 tests.
- Remote deployment readiness returned `ready` with 0 blockers.
- Remote continuity check passed.
- `codex-brain.service` is enabled and active.
- `ss` shows the runtime listening on `127.0.0.1:8765`.
- `/health` returns `ok: true`, private access required, and external side effects unreachable.
- Unauthenticated UI request returns HTTP 401.
- Authenticated UI and chat API requests pass.
- Authenticated `/api/phase14` deployment readiness returns `ready`.
- `05-system/logs/` is writable and new chat/routing logs were created.

External side effects:

- SSH login: performed.
- VPS file deployment to `/opt/codex-brain`: performed.
- Service user creation/use: performed.
- systemd install/enable/restart: performed.
- Production token generation and rotation: performed.
- Public exposure, DNS, firewall, reverse proxy, GitHub mutation, provider API calls, and draft PR publish: omitted.

Phase 14 exit gate passed. Next action is to define or confirm Phase 15 before advancing project state.
