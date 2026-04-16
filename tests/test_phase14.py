from http.client import HTTPConnection
import json
from pathlib import Path
import tempfile
import threading
import unittest

from codex_brain_runtime.chat_server import ChatHandler, ChatServer
from codex_brain_runtime.config import RuntimeConfig, default_model_registry
from codex_brain_runtime.phase14 import (
    deployment_readiness,
    github_draft_only_pilot,
    github_read_triage,
    refresh_provider_registry,
)


class Phase14Tests(unittest.TestCase):
    def test_deployment_readiness_blocks_default_token(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = _sample_root(Path(tmp), token="local-dev-token")
            config = _config(root, token="local-dev-token")

            result = deployment_readiness(config)

            self.assertEqual(result.workflow, "deployment_readiness")
            self.assertEqual(result.status, "blocked")
            self.assertTrue(any("production chat token" in blocker for blocker in result.blockers))

    def test_provider_refresh_updates_runtime_config_when_applied(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = _sample_root(Path(tmp))
            config_path = root / "codex-brain-runtime.json"
            config_path.write_text(
                json.dumps(
                    {
                        "vault_root": ".",
                        "active_phase_dir": "phases/phase-14-external-capability-deployment",
                        "logs_dir": "05-system/logs",
                        "chat": {"access_token": "test-token"},
                        "model_registry": default_model_registry(),
                    }
                ),
                encoding="utf-8",
            )
            config = _config(root, config_path=config_path)

            result = refresh_provider_registry(config, apply=True)

            self.assertEqual(result.status, "applied")
            raw = json.loads(config_path.read_text(encoding="utf-8"))
            self.assertEqual(raw["model_registry"]["last_verified"], "2026-04-15")
            tiers = [route["tier"] for route in raw["model_registry"]["routes"]]
            self.assertIn("frontier", tiers)

    def test_github_read_triage_writes_local_evidence_without_mutation(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = _sample_root(Path(tmp))
            config = _config(root)

            result = github_read_triage(
                config,
                repo="Eco-Basics/Codex-Brain",
                repo_metadata={"default_branch": "main", "visibility": "public"},
                issues=[],
                prs=[],
            )

            self.assertEqual(result.workflow, "github_read_triage")
            self.assertEqual(result.status, "completed")
            text = (root / result.artifacts[0]).read_text(encoding="utf-8")
            self.assertIn("External mutation: none", text)
            self.assertIn("Eco-Basics/Codex-Brain", text)

    def test_github_draft_only_pilot_creates_proposal(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = _sample_root(Path(tmp))
            config = _config(root)

            result = github_draft_only_pilot(
                config,
                target="Eco-Basics/Codex-Brain",
                evidence_path="05-system/github/triage-example.md",
                draft_text="Draft only.",
            )

            self.assertEqual(result.workflow, "github_draft_only_pilot")
            self.assertEqual(result.status, "completed")
            text = (root / result.artifacts[0]).read_text(encoding="utf-8")
            self.assertIn("status: pending-confirmation", text)
            self.assertIn("External mutation: none", text)

    def test_http_phase14_endpoint_runs_deployment_readiness(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = _sample_root(Path(tmp))
            config = _config(root)
            server = ChatServer(("127.0.0.1", 0), ChatHandler, config)
            thread = threading.Thread(target=server.serve_forever, daemon=True)
            thread.start()
            try:
                body = json.dumps({"workflow": "deployment-readiness"}).encode("utf-8")
                connection = HTTPConnection("127.0.0.1", server.server_port, timeout=5)
                connection.request(
                    "POST",
                    "/api/phase14",
                    body=body,
                    headers={"Content-Type": "application/json", "X-Codex-Brain-Token": "test-token"},
                )
                response = connection.getresponse()
                payload = json.loads(response.read().decode("utf-8"))
                self.assertEqual(response.status, 200)
                self.assertEqual(payload["workflow"], "deployment_readiness")
            finally:
                server.shutdown()
                server.server_close()
                thread.join(timeout=5)


def _sample_root(root: Path, *, token: str = "test-token") -> Path:
    (root / "05-system" / "logs").mkdir(parents=True)
    (root / "05-system" / "proposals").mkdir(parents=True)
    (root / "deploy").mkdir(parents=True)
    (root / "deploy" / "README.md").write_text("# Deploy\n", encoding="utf-8")
    (root / "deploy" / "codex-brain.service.example").write_text("[Service]\n", encoding="utf-8")
    (root / "deploy" / "codex-brain.env.example").write_text(f"CODEX_BRAIN_CHAT_TOKEN={token}\n", encoding="utf-8")
    return root


def _config(root: Path, *, token: str = "test-token", config_path: Path | None = None) -> RuntimeConfig:
    return RuntimeConfig(
        vault_root=root,
        active_phase_dir="phases/phase-14-external-capability-deployment",
        artifact_paths=("HANDOFF.md", "STATE.md"),
        logs_dir="05-system/logs",
        model_registry=default_model_registry(),
        chat={
            "host": "127.0.0.1",
            "port": 0,
            "access_token": token,
            "session_log_dir": "05-system/logs",
            "public_name": "Codex Brain",
        },
        config_path=config_path,
    )


if __name__ == "__main__":
    unittest.main()
