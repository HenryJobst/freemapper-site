import tempfile
import unittest
from pathlib import Path

import layout


class Checkout(unittest.TestCase):
    def checkout(self, *names: str) -> Path:
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        for name in names:
            (Path(tmp.name) / name).write_text("", encoding="utf-8")
        return Path(tmp.name)

    def test_old_layout(self):
        root = self.checkout("CHANGELOG.md", "CHANGELOG.en.md")
        self.assertEqual(layout.pair(root, "CHANGELOG"), {"de": "CHANGELOG.md", "en": "CHANGELOG.en.md"})

    def test_new_layout_by_changelog(self):
        root = self.checkout("CHANGELOG.md", "CHANGELOG.de.md")
        self.assertEqual(layout.pair(root, "CHANGELOG"), {"de": "CHANGELOG.de.md", "en": "CHANGELOG.md"})
        self.assertEqual(layout.pair(root, "README"), {"de": "README.de.md", "en": "README.md"})

    def test_new_layout_by_readme_decides_layers(self):
        root = self.checkout("README.md", "README.de.md")
        self.assertEqual(layout.pair(root, "layers"), {"de": "layers.de.md", "en": "layers.md"})

    def test_first_that_exists(self):
        root = self.checkout("germany.en.md")
        self.assertEqual(layout.first(root, "germany.md", "germany.en.md"), root / "germany.en.md")


if __name__ == "__main__":
    unittest.main()
