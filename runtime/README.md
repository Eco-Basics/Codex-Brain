# Codex Brain Runtime

Phase 8 creates a local runtime foundation that can inspect and safely write the markdown brain.

## Local Commands

Run commands from the repository root.

```bash
PYTHONPATH=runtime python3 -m codex_brain_runtime health
PYTHONPATH=runtime python3 -m codex_brain_runtime manifest
PYTHONPATH=runtime python3 -m codex_brain_runtime classify "Run Phase 9"
PYTHONPATH=runtime python3 -m codex_brain_runtime packet "Run Phase 9"
PYTHONPATH=runtime python3 -m codex_brain_runtime route "Run Phase 9"
PYTHONPATH=runtime python3 -m codex_brain_runtime respond "Run Phase 9"
PYTHONPATH=runtime python3 -m codex_brain_runtime capabilities
PYTHONPATH=runtime python3 -m codex_brain_runtime governed-write HANDOFF.md --text "preview"
PYTHONPATH=runtime python3 -m codex_brain_runtime continuity-check --expected-phase "Phase 11 - Durable Writeback, Logs, And Capability Records" --expected-task "P11-T1 - Create standalone capability notes for approved v1 workflows" --phase-dir phases/phase-11-writeback-capabilities
PYTHONPATH=runtime python3 -m codex_brain_runtime operating start-day
PYTHONPATH=runtime python3 -m codex_brain_runtime operating priority-review
PYTHONPATH=runtime python3 -m codex_brain_runtime operating reminder-review
PYTHONPATH=runtime python3 -m codex_brain_runtime operating end-day
PYTHONPATH=runtime python3 -m codex_brain_runtime ingest text --text "Capture this."
PYTHONPATH=runtime python3 -m codex_brain_runtime ingest markdown-file ./note.md
PYTHONPATH=runtime python3 -m codex_brain_runtime ingest url-source --source-ref "https://example.com" --markdown "# Converted markdown"
PYTHONPATH=runtime python3 -m codex_brain_runtime ingest normalize-proposal 01-captures/example.md --destination-type task --proposed-update "# Proposed Task"
PYTHONPATH=runtime python3 -m codex_brain_runtime phase14 deployment-readiness
PYTHONPATH=runtime python3 -m codex_brain_runtime phase14 provider-refresh
PYTHONPATH=runtime python3 -m codex_brain_runtime serve
PYTHONPATH=runtime python3 -m unittest discover -s tests
```

Append local routing evidence:

```bash
PYTHONPATH=runtime python3 -m codex_brain_runtime route "Run Phase 9" --log
```

Preview a write without changing the file:

```bash
PYTHONPATH=runtime python3 -m codex_brain_runtime write-preview HANDOFF.md --text "preview"
```

Append a correction preview:

```bash
PYTHONPATH=runtime python3 -m codex_brain_runtime append-correction HANDOFF.md --message "Correction text"
```

Both write commands are dry-run by default. Use `--apply` only for explicit local markdown writes.

## Private Chat

The Phase 10 chat server binds to `127.0.0.1:8765` by default and requires a token.

Open:

```text
http://127.0.0.1:8765/?token=local-dev-token
```

VPS-ready overrides:

```bash
CODEX_BRAIN_CHAT_HOST=127.0.0.1
CODEX_BRAIN_CHAT_PORT=8765
CODEX_BRAIN_CHAT_TOKEN=replace-this
PYTHONPATH=runtime python3 -m codex_brain_runtime serve
```
