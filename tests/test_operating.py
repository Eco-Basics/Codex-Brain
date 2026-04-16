from datetime import date
from http.client import HTTPConnection
import json
from pathlib import Path
import tempfile
import threading
import unittest

from codex_brain_runtime.chat_server import ChatHandler, ChatServer
from codex_brain_runtime.config import RuntimeConfig, default_model_registry
from codex_brain_runtime.operating import (
    end_of_day_review,
    priority_review,
    reminder_review,
    start_of_day_sync,
    task_plan_update_proposal,
)


class OperatingWorkflowTests(unittest.TestCase):
    def test_start_of_day_creates_operating_surfaces(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = _sample_root(Path(tmp))
            config = _config(root)

            result = start_of_day_sync(config, date(2026, 4, 15))

            self.assertEqual(result.workflow, "start_of_day_sync")
            self.assertTrue((root / "04-operating/daily/2026-04-15.md").exists())
            self.assertTrue((root / "05-system/indexes/Active Priorities.md").exists())
            self.assertTrue((root / "05-system/indexes/Schedule Outlook.md").exists())
            self.assertGreaterEqual(len(result.writes), 3)

    def test_priority_review_creates_refresh_proposal(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = _sample_root(Path(tmp))
            config = _config(root)
            start_of_day_sync(config, date(2026, 4, 15))

            result = priority_review(config, proposed_refresh="## Now\n\n- [[Task A]]\n")

            self.assertEqual(result.workflow, "priority_review")
            self.assertEqual(len(result.proposals), 1)
            self.assertTrue((root / result.proposals[0]).exists())

    def test_reminder_review_surfaces_at_most_three_candidates(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = _sample_root(Path(tmp))
            (root / "04-operating/tasks").mkdir(parents=True)
            for index in range(5):
                (root / "04-operating/tasks" / f"task-{index}.md").write_text(
                    f"# Task {index}\n\nReminder: check item {index}\n",
                    encoding="utf-8",
                )
            config = _config(root)

            result = reminder_review(config)

            self.assertEqual(result.workflow, "reminder_review")
            self.assertEqual(len(result.reminders), 3)

    def test_task_plan_update_is_proposal_only(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = _sample_root(Path(tmp))
            config = _config(root)

            result = task_plan_update_proposal(config, "04-operating/tasks/example.md", "## State\n\nactive", reason="test")

            self.assertEqual(result.workflow, "task_plan_update_proposal")
            self.assertEqual(len(result.proposals), 1)
            self.assertFalse((root / "04-operating/tasks/example.md").exists())

    def test_end_of_day_creates_carry_forward_proposal(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = _sample_root(Path(tmp))
            config = _config(root)
            start_of_day_sync(config, date(2026, 4, 15))

            result = end_of_day_review(config, date(2026, 4, 15))

            self.assertEqual(result.workflow, "end_of_day_review")
            self.assertEqual(len(result.proposals), 1)
            self.assertTrue((root / result.proposals[0]).exists())

    def test_http_operating_endpoint_runs_start_day(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = _sample_root(Path(tmp))
            config = _config(root)
            server = ChatServer(("127.0.0.1", 0), ChatHandler, config)
            thread = threading.Thread(target=server.serve_forever, daemon=True)
            thread.start()
            try:
                body = json.dumps({"workflow": "start-day"}).encode("utf-8")
                connection = HTTPConnection("127.0.0.1", server.server_port, timeout=5)
                connection.request(
                    "POST",
                    "/api/operating",
                    body=body,
                    headers={"Content-Type": "application/json", "X-Codex-Brain-Token": "test-token"},
                )
                response = connection.getresponse()
                payload = json.loads(response.read().decode("utf-8"))
                self.assertEqual(response.status, 200)
                self.assertEqual(payload["workflow"], "start_of_day_sync")
            finally:
                server.shutdown()
                server.server_close()
                thread.join(timeout=5)


def _sample_root(root: Path) -> Path:
    (root / "05-system" / "capabilities").mkdir(parents=True)
    (root / "05-system" / "logs").mkdir(parents=True)
    (root / "05-system" / "proposals").mkdir(parents=True)
    (root / "05-system" / "snapshots").mkdir(parents=True)
    (root / "05-system" / "capabilities" / "local-markdown-writeback.md").write_text(
        "---\ntype: capability\nstatus: active\ncapability_id: local-markdown-writeback\n---\n# Local Markdown Writeback\n",
        encoding="utf-8",
    )
    return root


def _config(root: Path) -> RuntimeConfig:
    return RuntimeConfig(
        vault_root=root,
        active_phase_dir="phases/phase-12-operating-workflow",
        artifact_paths=("HANDOFF.md", "STATE.md"),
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
