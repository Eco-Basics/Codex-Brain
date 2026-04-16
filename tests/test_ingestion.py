from datetime import date
from http.client import HTTPConnection
import json
from pathlib import Path
import tempfile
import threading
import unittest

from codex_brain_runtime.chat_server import ChatHandler, ChatServer
from codex_brain_runtime.config import RuntimeConfig, default_model_registry
from codex_brain_runtime.ingestion import (
    ingest_direct_text,
    ingest_markdown_file,
    ingest_url_source_stub,
    normalization_proposal,
)


class IngestionTests(unittest.TestCase):
    def test_direct_text_capture_preserves_raw_input(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = _sample_root(Path(tmp))
            config = _config(root)
            raw = "Codex Brain should preserve this exact sentence before interpreting it."

            result = ingest_direct_text(config, raw, title="Preserve Raw Input", day=date(2026, 4, 15))

            self.assertEqual(result.workflow, "direct_text")
            self.assertEqual(result.classification, "capture")
            target = root / result.owner_links[0]
            self.assertTrue(target.exists())
            text = target.read_text(encoding="utf-8")
            self.assertIn("type: capture", text)
            self.assertIn("status: raw", text)
            self.assertIn(raw, text)

    def test_direct_text_unclassified_routes_to_inbox_with_candidates(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = _sample_root(Path(tmp))
            config = _config(root)

            result = ingest_direct_text(
                config,
                "We decided to change the product direction.",
                title="Potential Decision",
                route="unclassified",
                classification_candidates=("capture", "decision"),
                day=date(2026, 4, 15),
            )

            self.assertEqual(result.classification, "unclassified")
            self.assertTrue(result.owner_links[0].startswith("00-inbox/unclassified/"))
            text = (root / result.owner_links[0]).read_text(encoding="utf-8")
            self.assertIn("status: needs-classification", text)
            self.assertIn("- decision", text)

    def test_markdown_file_import_preserves_upstream_frontmatter_without_trusting_it(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = _sample_root(Path(tmp))
            import_path = root / "incoming.md"
            import_path.write_text(
                "---\ntitle: Imported Article\nurl: https://example.com/article\n---\n# Imported Article\n\nSource body.\n",
                encoding="utf-8",
            )
            config = _config(root)

            result = ingest_markdown_file(config, import_path, classification="source", day=date(2026, 4, 15))

            self.assertEqual(result.workflow, "markdown_file")
            self.assertEqual(result.classification, "source")
            text = (root / result.owner_links[0]).read_text(encoding="utf-8")
            self.assertTrue(text.startswith("---\ntype: source\nstatus: raw\n"))
            self.assertIn("## Imported Frontmatter", text)
            self.assertIn("url: https://example.com/article", text)
            self.assertIn("## Imported Markdown", text)

    def test_url_source_stub_preserves_source_ref_without_fetching(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = _sample_root(Path(tmp))
            config = _config(root)

            result = ingest_url_source_stub(
                config,
                "# Example Page\n\nConverted markdown body.",
                source_ref="https://example.com/page",
                title="Example Page",
                day=date(2026, 4, 15),
            )

            self.assertEqual(result.workflow, "url_source_stub")
            text = (root / result.owner_links[0]).read_text(encoding="utf-8")
            self.assertIn('source_ref: "https://example.com/page"', text)
            self.assertIn("network fetch omitted", result.omissions)

    def test_normalization_is_proposal_only(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = _sample_root(Path(tmp))
            config = _config(root)

            result = normalization_proposal(
                config,
                "01-captures/example.md",
                "# Proposed Task\n\n## State\n\nproposed\n",
                destination_type="task",
                reason="test normalization",
            )

            self.assertEqual(result.workflow, "normalization_proposal")
            self.assertEqual(len(result.proposals), 1)
            self.assertTrue((root / result.proposals[0]).exists())
            self.assertFalse((root / "04-operating/tasks/Proposed Task.md").exists())

    def test_http_ingest_endpoint_runs_direct_text_capture(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = _sample_root(Path(tmp))
            config = _config(root)
            server = ChatServer(("127.0.0.1", 0), ChatHandler, config)
            thread = threading.Thread(target=server.serve_forever, daemon=True)
            thread.start()
            try:
                body = json.dumps({"workflow": "text", "text": "Capture this.", "title": "HTTP Capture"}).encode("utf-8")
                connection = HTTPConnection("127.0.0.1", server.server_port, timeout=5)
                connection.request(
                    "POST",
                    "/api/ingest",
                    body=body,
                    headers={"Content-Type": "application/json", "X-Codex-Brain-Token": "test-token"},
                )
                response = connection.getresponse()
                payload = json.loads(response.read().decode("utf-8"))
                self.assertEqual(response.status, 200)
                self.assertEqual(payload["workflow"], "direct_text")
                self.assertTrue((root / payload["owner_links"][0]).exists())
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
        active_phase_dir="phases/phase-13-ingestion-v0",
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
