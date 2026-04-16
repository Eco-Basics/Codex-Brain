from pathlib import Path
import tempfile
import unittest

from codex_brain_runtime.writeback import append_correction, preview_or_write


class WritebackTests(unittest.TestCase):
    def test_dry_run_write_does_not_modify_file(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            target = root / "note.md"
            target.write_text("before\n", encoding="utf-8")

            result = preview_or_write(root, "note.md", "after\n", dry_run=True)

            self.assertTrue(result.changed)
            self.assertTrue(result.dry_run)
            self.assertIn("-before", result.diff)
            self.assertEqual(target.read_text(encoding="utf-8"), "before\n")

    def test_apply_write_modifies_only_local_file(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            target = root / "note.md"
            target.write_text("before\n", encoding="utf-8")

            result = preview_or_write(root, "note.md", "after\n", dry_run=False)

            self.assertEqual(result.side_effect, "local-filesystem-only")
            self.assertEqual(target.read_text(encoding="utf-8"), "after\n")

    def test_append_correction_is_dry_run_by_default(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            target = root / "note.md"
            target.write_text("# Note\n", encoding="utf-8")

            result = append_correction(root, "note.md", "Corrected detail.", dry_run=True)

            self.assertIn("Correction -", result.diff)
            self.assertEqual(target.read_text(encoding="utf-8"), "# Note\n")


if __name__ == "__main__":
    unittest.main()
