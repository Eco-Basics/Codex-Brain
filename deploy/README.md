# Codex Brain Deployment

This directory contains deployment templates for the private browser chat runtime.

## Boundaries

- Keep the chat token private.
- Bind the Python app to `127.0.0.1` unless a reverse proxy or firewall boundary is explicitly configured.
- Persist the repository/vault directory so `05-system/logs/` survives restarts.
- Do not expose the service publicly without a stronger access layer.

## Example Flow

```bash
python3 -m venv .venv
. .venv/bin/activate
pip install -e .
cp deploy/codex-brain.env.example deploy/codex-brain.env
```

Edit `deploy/codex-brain.env` and replace `CODEX_BRAIN_CHAT_TOKEN`.

Run locally on the server:

```bash
set -a
. deploy/codex-brain.env
set +a
PYTHONPATH=runtime python3 -m codex_brain_runtime serve
```

Install the service only after the paths and token are correct:

```bash
sudo cp deploy/codex-brain.service.example /etc/systemd/system/codex-brain.service
sudo systemctl daemon-reload
sudo systemctl enable --now codex-brain.service
```

## Smoke Checks

```bash
curl -s http://127.0.0.1:8765/health
curl -i "http://127.0.0.1:8765/?token=$CODEX_BRAIN_CHAT_TOKEN"
```

Expected:

- `/health` returns JSON with `ok: true`;
- authenticated UI request returns HTML;
- `05-system/logs/` remains writable by the service user.
