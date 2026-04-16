from pathlib import Path
import unittest

from codex_brain_runtime.config import RuntimeConfig
from codex_brain_runtime.discovery import build_context_manifest


FIXTURE_ROOT = Path(__file__).parent / "fixtures" / "sample_vault"


class DiscoveryTests(unittest.TestCase):
    def test_manifest_lists_root_phase_and_log_artifacts(self) -> None:
        config = RuntimeConfig(
            vault_root=FIXTURE_ROOT.resolve(),
            active_phase_dir="phases/phase-8-v0-runtime",
            artifact_paths=("HANDOFF.md", "STATE.md", "MISSING.md"),
            logs_dir="05-system/logs",
        )

        manifest = build_context_manifest(config)

        root_paths = {record["path"]: record for record in manifest["root_artifacts"]}
        self.assertTrue(root_paths["HANDOFF.md"]["exists"])
        self.assertFalse(root_paths["MISSING.md"]["exists"])
        self.assertEqual(manifest["active_phase_artifacts"][0]["path"], "phases/phase-8-v0-runtime/CONTEXT.md")
        self.assertEqual(manifest["runtime_logs"][0]["path"], "05-system/logs/sample-log.md")
        self.assertFalse(manifest["external_side_effects_reachable"])


if __name__ == "__main__":
    unittest.main()
