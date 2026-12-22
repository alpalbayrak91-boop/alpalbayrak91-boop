import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent


class TestProfileHygiene(unittest.TestCase):
    def test_license_and_portrait_notice_present(self):
        lic = (ROOT / "LICENSE").read_text(encoding="utf-8")
        self.assertIn("MIT License", lic)
        notice = (ROOT / "assets" / "profile" / "NOTICE.txt").read_text(encoding="utf-8")
        self.assertIn("All rights reserved", notice)

    def test_no_known_private_404_links_in_readme(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        for dead in (
            "alpalbayrak91-boop/wonderkid-forge",
            "alpalbayrak91-boop/tastetwin",
            "alpalbayrak91-boop.github.io/flow-shotspec-studio",
            "alpalbayrak91-boop.github.io/alplab-vitrin",
        ):
            self.assertNotIn(dead, readme)

    def test_oeis_a403585_listed(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertIn("A403585", readme)


if __name__ == "__main__":
    unittest.main()
