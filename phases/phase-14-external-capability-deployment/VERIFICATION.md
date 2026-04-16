# Phase 14 Verification

Status: completed
Phase: `Phase 14 - External Capability Pilot And Deployment Hardening`
Verified: 2026-04-16

## Checks

| Check | Command | Result |
| --- | --- | --- |
| Full test suite | `PYTHONPATH=runtime python3 -m unittest discover -s tests` | passed; 37 tests |
| Local deployment readiness | `PYTHONPATH=runtime python3 -m codex_brain_runtime phase14 deployment-readiness` | blocked locally as expected when checked-in config uses `local-dev-token` |
| Provider registry refresh | `PYTHONPATH=runtime python3 -m codex_brain_runtime phase14 provider-refresh --apply` | passed; runtime config updated, no provider call |
| GitHub connector read | GitHub app read of `Eco-Basics/Codex-Brain` | passed; repo metadata read, no mutation |
| GitHub read triage evidence | `PYTHONPATH=runtime python3 -m codex_brain_runtime phase14 github-triage ...` | passed; local evidence written |
| Draft-only GitHub pilot | `PYTHONPATH=runtime python3 -m codex_brain_runtime phase14 github-draft ...` | passed; local proposal written |
| Draft PR publish pilot | not run | intentionally skipped; Mithun answered `Run draft PR publish pilot: no` |
| Continuity check | `PYTHONPATH=runtime python3 -m codex_brain_runtime continuity-check ...` | passed |
| SSH transport | `ssh -p 22 root@204.168.209.135 ...` | reached host, authentication failed: `Permission denied (publickey,password)` |
| Full test suite rerun | `PYTHONPATH=runtime python3 -m unittest discover -s tests` | passed; 37 tests on 2026-04-16 |
| Continuity rerun | `PYTHONPATH=runtime python3 -m codex_brain_runtime continuity-check ...` | passed on 2026-04-16 |
| SSH authentication | `ssh -i ~/.ssh/codex_brain_vps ... root@204.168.209.135` | passed |
| Remote full test suite | `cd /opt/codex-brain; ... python3 -m unittest discover -s tests` | passed; 37 tests |
| Remote deployment readiness | `cd /opt/codex-brain; ... python3 -m codex_brain_runtime phase14 deployment-readiness` | passed; status `ready`, 0 blockers |
| Remote continuity check | `cd /opt/codex-brain; ... python3 -m codex_brain_runtime continuity-check ...` | passed |
| systemd service | `systemctl enable --now codex-brain`; `systemctl is-active codex-brain` | enabled and active |
| Private bind | `ss -ltnp` | listening on `127.0.0.1:8765` only |
| Health endpoint | `curl http://127.0.0.1:8765/health` | passed; `ok: true`, private access required, external side effects unreachable |
| Auth gate | unauthenticated UI request | passed; HTTP 401 |
| Authenticated UI | token header request to `/` | passed |
| Authenticated chat API | token header request to `/api/chat` | passed; wrote `05-system/logs/2026-04-16 Chat Session Log.md` |
| Authenticated Phase 14 API | token header request to `/api/phase14` | passed; deployment readiness `ready`, 0 blockers |
| Token log redaction | `journalctl -u codex-brain -n 3` | passed after code fix and token rotation; startup log does not print token |

## Verified Artifacts

- `deploy/README.md`
- `deploy/codex-brain.env.example`
- `deploy/codex-brain.service.example`
- `/opt/codex-brain`
- `/etc/systemd/system/codex-brain.service`
- `/opt/codex-brain/deploy/codex-brain.env`
- `codex-brain-runtime.json`
- `05-system/github/triage-20260415T105135Z-Eco-Basics-Codex-Brain.md`
- `05-system/proposals/github-draft-20260415T105140Z-Eco-Basics-Codex-Brain.md`

## Verified Behaviors

- Deployment readiness identifies the local development token as a blocker in local checked-in config.
- Deployed readiness passes with the VPS-only production token.
- The service runs as `codex` under systemd from `/opt/codex-brain`.
- The HTTP runtime is private to localhost and intended for SSH tunnel access.
- The UI/API are token-gated.
- Runtime logs persist under `/opt/codex-brain/05-system/logs`.
- Provider registry refresh updates runtime configuration without invoking provider APIs.
- GitHub read/triage uses connector evidence and writes local evidence.
- Draft-only pilot creates a local proposal and does not post externally.
- Optional draft PR publication remains skipped without explicit approval.

## Remaining Risk

- The repository has no baseline commit.
- Provider registry entries are configured but not used for provider calls by the local runtime.
- `ROADMAP.md` has no Phase 15 section yet.
