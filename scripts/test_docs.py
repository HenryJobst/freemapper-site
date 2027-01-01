import tempfile
import unittest
from pathlib import Path

from docs import Docs


def docs(*names: str) -> Docs:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / "docs/manual").mkdir(parents=True)
        for name in ("docs/manual/de.md", "docs/manual/en.md", *names):
            (root / name).write_text("# Manual\n", encoding="utf-8")
        found = Docs(root, "freemapper", "v1", root, root)
        # The names of the files are read while the checkout is still there.
        found.links = {n: found.target(f"../../{n}", "docs/manual", "en", True) for n in names}
        return found


class Links(unittest.TestCase):
    def test_old_release_tag(self):
        links = docs("README.md", "README.en.md", "CHANGELOG.md", "CHANGELOG.en.md").links
        self.assertEqual(links["README.md"], "@/freemapper.de.md")
        self.assertEqual(links["README.en.md"], "@/freemapper.md")
        self.assertEqual(links["CHANGELOG.en.md"], "@/aenderungen/freemapper.md")

    def test_new_release_tag(self):
        links = docs("README.md", "README.de.md", "CHANGELOG.md", "CHANGELOG.de.md").links
        self.assertEqual(links["README.md"], "@/freemapper.md")
        self.assertEqual(links["README.de.md"], "@/freemapper.de.md")
        self.assertEqual(links["CHANGELOG.md"], "@/aenderungen/freemapper.md")
        self.assertEqual(links["CHANGELOG.de.md"], "@/aenderungen/freemapper.de.md")


if __name__ == "__main__":
    unittest.main()
