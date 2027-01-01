import tempfile
import unittest
from pathlib import Path

from redirects import target, write

NEW = {"/", "/examples/", "/handbuch/", "/handbuch/freemapper/", "/handbuch/freemapper/11-ocad/", "/de/",
       "/de/beispiele/", "/app/"}


class Target(unittest.TestCase):
    def test_english_moves_to_the_root(self):
        self.assertEqual(target("/en/", NEW), "/")
        self.assertEqual(target("/en/examples/", NEW), "/examples/")
        self.assertEqual(target("/en/app/", NEW), "/app/")

    def test_german_moves_to_de(self):
        self.assertEqual(target("/beispiele/", NEW), "/de/beispiele/")

    def test_english_page_keeps_a_shared_address(self):
        self.assertIsNone(target("/handbuch/freemapper/11-ocad/", NEW))

    def test_gone_page_leads_to_its_parent(self):
        self.assertEqual(target("/en/handbuch/freemapper/99-gone/", NEW), "/handbuch/freemapper/")
        self.assertEqual(target("/handbuch/freemapper/99-gone/", NEW), "/de/")


class Write(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.public = Path(tmp.name)
        for url in ("", "examples/", "de/", "de/beispiele/"):
            (self.public / url).mkdir(parents=True, exist_ok=True)
            (self.public / url / "index.html").write_text("page", encoding="utf-8")

    def test_stubs_without_touching_pages(self):
        self.assertEqual(write(self.public, ["/", "/en/", "/en/examples/", "/beispiele/"]), 3)
        self.assertEqual((self.public / "index.html").read_text(encoding="utf-8"), "page")
        stub = (self.public / "en/examples/index.html").read_text(encoding="utf-8")
        script = 'location.replace("/examples/" + location.search + location.hash)'
        refresh = '<meta http-equiv="refresh" content="0; url=/examples/">'
        self.assertIn('<link rel="canonical" href="https://freemapper.de/examples/">', stub)
        # The script keeps query and anchor, so it must run before the refresh.
        self.assertLess(stub.index(script), stub.index(refresh))
        self.assertIn('<html lang="de">', (self.public / "beispiele/index.html").read_text(encoding="utf-8"))

    def test_old_address_of_an_alias_leads_to_its_page(self):
        (self.public / "app").mkdir()
        (self.public / "app/index.html").write_text(
            '<noscript><meta content="0; url=https://freemapper.de/examples/" http-equiv=refresh></noscript>', encoding="utf-8")
        write(self.public, ["/en/app/"])
        # The alias page of Zola drops the query, so the redirect goes past it.
        self.assertIn('url=/examples/">', (self.public / "en/app/index.html").read_text(encoding="utf-8"))

    def test_a_stub_is_no_target(self):
        write(self.public, ["/en/", "/en/gone/"])
        self.assertIn('url=/">', (self.public / "en/gone/index.html").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
