from pathlib import Path
import tempfile
import unittest

from codex_brain_runtime.capabilities import list_capabilities, require_active_capability
from codex_brain_runtime.config import RuntimeConfig, default_model_registry
from codex_brain_runtime.continuity import check_continuity
from codex_brain_runtime.governed_writeback import governed_markdown_write


class GovernedWritebackTests(unittest.TestCase):
    def test_capability_records_are_discoverable(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = _sample_root(Path(tmp))
            records = list_capabilities(root)

            self.assertEqual(records[0].capability_id, "local-markdown-writeback")
            self.assertTrue(require_active_capability(root, "local-markdown-writeback").active)

    def test_low_risk_write_dry_run_logs_action_without_mutating(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = _sample_root(Path(tmp))
            target = root / "note.md"
            target.write_text("before\n", encoding="utf-8")
            config = _config(root)

            result = governed_markdown_write(config, "note.md", "after\n", trigger="test dry run")

            self.assertEqual(result.outcome, "dry_run")
            self.assertTrue((root / result.audit_log).exists())
            self.assertEqual(target.read_text(encoding="utf-8"), "before\n")

    def test_high_risk_write_creates_proposal_without_mutating(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = _sample_root(Path(tmp))
            target = root / "ROADMAP.md"
            target.write_text("before\n", encoding="utf-8")
            config = _config(root)

            result = governed_markdown_write(config, "ROADMAP.md", "after\n", trigger="test proposal", risk_level="high")

            self.assertEqual(result.outcome, "proposal_created")
            self.assertIsNotNone(result.proposal_path)
            self.assertTrue((root / result.proposal_path).exists())
            self.assertEqual(target.read_text(encoding="utf-8"), "before\n")

    def test_confirmed_apply_creates_snapshot_and_writes(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = _sample_root(Path(tmp))
            target = root / "note.md"
            target.write_text("before\n", encoding="utf-8")
            config = _config(root)

            result = governed_markdown_write(
                config,
                "note.md",
                "after\n",
                trigger="test apply",
                risk_level="medium",
                confirmed=True,
                apply=True,
            )

            self.assertEqual(result.outcome, "applied")
            self.assertIsNotNone(result.snapshot_path)
            self.assertEqual((root / result.snapshot_path).read_text(encoding="utf-8"), "before\n")
            self.assertEqual(target.read_text(encoding="utf-8"), "after\n")

    def test_continuity_check_detects_required_files(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = _sample_root(Path(tmp))
            (root / "STATE.md").write_text(
                "Phase 12 - Operating Workflow V0\nP12-T1 - Implement start-of-day sync\n",
                encoding="utf-8",
            )
            (root / "HANDOFF.md").write_text(
                "Phase 12 - Operating Workflow V0\nP12-T1 - Implement start-of-day sync\n",
                encoding="utf-8",
            )
            phase_dir = root / "phases" / "phase-12-operating-workflow"
            phase_dir.mkdir(parents=True)
            for filename in ("CONTEXT.md", "RESEARCH.md", "PLAN.md", "UPGRADES.md", "VERIFICATION.md", "SUMMARY.md"):
                (phase_dir / filename).write_text("# fixture\n", encoding="utf-8")
            (root / "05-system" / "logs" / "fixture.md").write_text("# Log\n", encoding="utf-8")

            result = check_continuity(
                root,
                "Phase 12 - Operating Workflow V0",
                "P12-T1 - Implement start-of-day sync",
                "phases/phase-12-operating-workflow",
            )

            self.assertTrue(result.ok)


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
        active_phase_dir="phases/phase-11-writeback-capabilities",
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
