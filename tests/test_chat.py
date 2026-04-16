from http.client import HTTPConnection
import json
from pathlib import Path
import tempfile
import threading
import unittest

from codex_brain_runtime.chat_server import ChatHandler, ChatServer
from codex_brain_runtime.chat_session import handle_chat_message
from codex_brain_runtime.config import RuntimeConfig, default_model_registry


class ChatTests(unittest.TestCase):
    def test_chat_message_uses_response_path_and_logs_session(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = _sample_root(Path(tmp))
            config = _config(root)

            turn = handle_chat_message(config, "Run Phase 10.", log_route=True)

            self.assertEqual(turn.response["request_class"], "runtime_admin")
            self.assertTrue((root / turn.session_log).exists())
            self.assertIn("trace_id", turn.response)

    def test_http_chat_requires_token(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = _sample_root(Path(tmp))
            config = _config(root)
            server = ChatServer(("127.0.0.1", 0), ChatHandler, config)
            thread = threading.Thread(target=server.serve_forever, daemon=True)
            thread.start()
            try:
                connection = HTTPConnection("127.0.0.1", server.server_port, timeout=5)
                connection.request("GET", "/")
                response = connection.getresponse()
                self.assertEqual(response.status, 401)
            finally:
                server.shutdown()
                server.server_close()
                thread.join(timeout=5)

    def test_http_chat_returns_response_with_token(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = _sample_root(Path(tmp))
            config = _config(root)
            server = ChatServer(("127.0.0.1", 0), ChatHandler, config)
            thread = threading.Thread(target=server.serve_forever, daemon=True)
            thread.start()
            try:
                body = json.dumps({"message": "Run Phase 10."})
                connection = HTTPConnection("127.0.0.1", server.server_port, timeout=5)
                connection.request(
                    "POST",
                    "/api/chat",
                    body=body,
                    headers={"Content-Type": "application/json", "X-Codex-Brain-Token": "test-token"},
                )
                response = connection.getresponse()
                payload = json.loads(response.read().decode("utf-8"))
                self.assertEqual(response.status, 200)
                self.assertEqual(payload["response"]["request_class"], "runtime_admin")
                self.assertTrue((root / payload["session_log"]).exists())
            finally:
                server.shutdown()
                server.server_close()
                thread.join(timeout=5)

    def test_http_writeback_creates_proposal_for_high_risk_unconfirmed_write(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = _sample_root(Path(tmp))
            (root / "05-system" / "capabilities").mkdir(parents=True, exist_ok=True)
            (root / "05-system" / "capabilities" / "local-markdown-writeback.md").write_text(
                "---\ntype: capability\nstatus: active\ncapability_id: local-markdown-writeback\n---\n# Local Markdown Writeback\n",
                encoding="utf-8",
            )
            config = _config(root)
            server = ChatServer(("127.0.0.1", 0), ChatHandler, config)
            thread = threading.Thread(target=server.serve_forever, daemon=True)
            thread.start()
            try:
                body = json.dumps({"path": "ROADMAP.md", "text": "after\n", "risk": "high"})
                connection = HTTPConnection("127.0.0.1", server.server_port, timeout=5)
                connection.request(
                    "POST",
                    "/api/writeback",
                    body=body,
                    headers={"Content-Type": "application/json", "X-Codex-Brain-Token": "test-token"},
                )
                response = connection.getresponse()
                payload = json.loads(response.read().decode("utf-8"))
                self.assertEqual(response.status, 200)
                self.assertEqual(payload["outcome"], "proposal_created")
                self.assertTrue((root / payload["proposal_path"]).exists())
            finally:
                server.shutdown()
                server.server_close()
                thread.join(timeout=5)


def _sample_root(root: Path) -> Path:
    (root / "HANDOFF.md").write_text("# Handoff\n", encoding="utf-8")
    (root / "STATE.md").write_text("# State\n", encoding="utf-8")
    (root / "ROADMAP.md").write_text("# Roadmap\n", encoding="utf-8")
    (root / "REQUIREMENTS.md").write_text("# Requirements\n", encoding="utf-8")
    (root / "05-system" / "logs").mkdir(parents=True)
    (root / "05-system" / "proposals").mkdir(parents=True, exist_ok=True)
    (root / "05-system" / "snapshots").mkdir(parents=True, exist_ok=True)
    (root / "phases" / "phase-10-private-chat").mkdir(parents=True)
    (root / "phases" / "phase-10-private-chat" / "CONTEXT.md").write_text("# Context\n", encoding="utf-8")
    return root


def _config(root: Path) -> RuntimeConfig:
    return RuntimeConfig(
        vault_root=root,
        active_phase_dir="phases/phase-10-private-chat",
        artifact_paths=("HANDOFF.md", "STATE.md", "ROADMAP.md", "REQUIREMENTS.md"),
        logs_dir="05-system/logs",
        model_registry=default_model_registry(),
        chat={
            "host": "127.0.0.1",
            "port": 0,
            "access_token": "test-token",
            "session_log_dir": "05-system/logs",
            "public_name": "Codex Brain",
        },
    )


if __name__ == "__main__":
    unittest.main()
