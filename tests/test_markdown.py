from pathlib import Path
import tempfile
import unittest

from codex_brain_runtime.markdown import read_markdown, resolve_vault_path, write_markdown


FIXTURE_ROOT = Path(__file__).parent / "fixtures" / "sample_vault"


class MarkdownAdapterTests(unittest.TestCase):
    def test_frontmatter_is_preserved_when_body_changes(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            target = root / "frontmatter.md"
            target.write_text((FIXTURE_ROOT / "frontmatter.md").read_text(encoding="utf-8"), encoding="utf-8")

            document = read_markdown(root, "frontmatter.md")
            updated = document.with_body("\n# Body\n\nUpdated text.\n")
            write_markdown(updated)

            written = target.read_text(encoding="utf-8")
            self.assertTrue(written.startswith("---\ntype: test\nstatus: draft\n---\n"))
            self.assertIn("Updated text.", written)

    def test_path_traversal_is_rejected(self) -> None:
        with self.assertRaises(ValueError):
            resolve_vault_path(FIXTURE_ROOT, "../outside.md")


if __name__ == "__main__":
    unittest.main()
