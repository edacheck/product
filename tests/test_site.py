"""Publishing contract and broken-link regression checks."""

import struct
import unittest

from tools.check import PUBLIC, Page, check, validate


class SiteTests(unittest.TestCase):
    def test_publishable_site(self):
        self.assertEqual(check(), [])

    def test_missing_file_is_rejected(self):
        self.assertTrue(validate('<h1>Site</h1><img src="missing.png" alt="">'))

    def test_broken_section_is_rejected(self):
        self.assertTrue(validate('<h1>Site</h1><a href="#missing">More</a>'))

    def test_asset_escape_is_rejected(self):
        self.assertTrue(validate('<h1>Site</h1><a href="../README.md">File</a>'))

    def test_duplicate_section_is_rejected(self):
        self.assertTrue(validate('<h1 id="main">Site</h1><p id="main">Text</p>'))

    def test_screenshots_have_matching_dimensions_and_descriptions(self):
        page = Page()
        page.feed((PUBLIC / "index.html").read_text(encoding="utf-8"))
        prefix = "assets/screenshots/"
        screenshots = [image for image in page.images if image.get("src", "").startswith(prefix)]
        self.assertCountEqual(
            [image["src"] for image in screenshots],
            [f"{prefix}{name}.png" for name in ("diary", "fridge", "meal-plan", "shopping")],
        )
        for image in screenshots:
            with self.subTest(src=image["src"]):
                header = (PUBLIC / image["src"]).read_bytes()[:24]
                self.assertEqual(header[:8], b"\x89PNG\r\n\x1a\n")
                self.assertEqual(struct.unpack(">II", header[16:]), (int(image["width"]), int(image["height"])))
                self.assertTrue(image["alt"].strip())

    def test_support_and_contact_contract(self):
        markup = (PUBLIC / "index.html").read_text(encoding="utf-8")
        for required in (
            "Фонда содействия инновациям", "«Студенческий стартап»",
            "«Платформа университетского технологического предпринимательства»",
            "«Технологии»", "mailto:edacheckru@gmail.com",
            "https://legal.edacheck.ru/privacy/", "https://legal.edacheck.ru/terms/",
            "https://legal.edacheck.ru/deletion/", 'lang="ru"',
        ):
            with self.subTest(required=required):
                self.assertIn(required, markup)

    def test_public_directory_has_only_web_files(self):
        allowed = {".html", ".css", ".svg", ".png"}
        for filename in PUBLIC.rglob("*"):
            if filename.is_file():
                with self.subTest(filename=filename):
                    self.assertTrue(filename.suffix in allowed or filename.name in {"CNAME", ".nojekyll"})
                    self.assertLess(filename.stat().st_size, 2_000_000)


if __name__ == "__main__":
    unittest.main()
