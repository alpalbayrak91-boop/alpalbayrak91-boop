import json
import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent


class TestProfileHygiene(unittest.TestCase):
    def test_license_and_portrait_notice_cover_all_profile_assets(self):
        lic = (ROOT / "LICENSE").read_text(encoding="utf-8")
        self.assertIn("MIT License", lic)
        profile_dir = ROOT / "assets" / "profile"
        notice = (profile_dir / "NOTICE.txt").read_text(encoding="utf-8")
        self.assertIn("All rights reserved", notice)
        asset_files = [
            p.name for p in sorted(profile_dir.iterdir())
            if p.is_file() and p.name != "NOTICE.txt"
        ]
        self.assertGreater(len(asset_files), 0)
        for fname in asset_files:
            self.assertIn(fname, notice, f"{fname} must be explicitly listed in assets/profile/NOTICE.txt")

    def test_readme_license_section_and_no_private_404_links(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertIn("## License", readme)
        self.assertIn("assets/profile/NOTICE.txt", readme)
        self.assertIn("10.5281/zenodo.25422221", readme)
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



    def test_latest_zenodo_versions_and_oeis(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        for latest_doi in (
            "10.5281/zenodo.25454247",
            "10.5281/zenodo.25442242",
            "10.5281/zenodo.25423413",
            "10.5281/zenodo.25528373",
        ):
            self.assertIn(latest_doi, readme)
        self.assertIn("A403586", readme)
        self.assertIn("alpalbayrak91-boop/knownwrong", readme)
        self.assertNotIn("3MZ4LSPP", readme)



    def test_research_md_no_dead_404_links_and_readme_pr_oeis_consistency(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        research = (ROOT / "RESEARCH.md").read_text(encoding="utf-8")
        for dead in (
            "alpalbayrak91-boop/wonderkid-forge",
            "alpalbayrak91-boop/tastetwin",
            "alpalbayrak91-boop.github.io/flow-shotspec-studio",
            "alpalbayrak91-boop.github.io/alplab-vitrin",
        ):
            self.assertNotIn(dead, research)
        facts = json.loads((ROOT / "research/public-index.json").read_text())
        oeis = facts["oeis"]
        section = readme.split("#### Sequences I authored", 1)[1].split("#### Terms I contributed", 1)[0]
        identifiers = re.findall(r"^- [*][*]\[(A[0-9]{6})\]\(https://oeis[.]org/\1\)", section, re.M)
        self.assertGreater(len(identifiers), 0)
        self.assertEqual(sorted(identifiers), sorted(oeis["authored_approved"]))
        self.assertEqual(len(identifiers), len(set(identifiers)))
        self.assertIn(f"**{len(identifiers)} published sequences**", readme)
        self.assertFalse(set(identifiers) & set(oeis["extensions"]))
        for key in oeis["unreviewed"]:
            self.assertIn(key, identifiers)
            self.assertRegex(section, rf"(?m)^- [*][*].{key}.*unreviewed")
        for key in oeis["extensions"]:
            self.assertIn("https://oeis.org/" + key, readme.split("#### Terms I contributed", 1)[1])
        records = facts["zenodo_latest"]
        self.assertIn(f"**{len(records)} records on [Zenodo]", readme)
        self.assertIn(f"Research outputs — {len(records)} Zenodo records", readme)
        table = readme.split("### Publications and research archives", 1)[1].split("All Zenodo records", 1)[0]
        ids = [re.search(r"doi[.]org/10[.]5281/zenodo[.]([0-9]+)", line.rsplit(" | ", 1)[-1])[1]
               for line in table.splitlines() if line.startswith("| **")]
        self.assertCountEqual(ids, records.keys())
        self.assertEqual(len(records), len(set(ids)))
        self.assertIn(f"{sum(t == 'Preprint' for t in records.values())} preprints", readme)
        # The counts change whenever a pull request is merged, so check that the page agrees with itself
        # instead of pinning one day's numbers here.
        summary = re.search(r"\*\*(\d+) pull requests merged and (\d+) open\*\*", readme)
        detail = re.search(r"\*\*(\d+) merged and (\d+) open pull requests\*\*", readme)
        self.assertIsNotNone(summary, "README summary line with the Formal Conjectures counts is missing")
        self.assertIsNotNone(detail, "README Formal Conjectures section with the counts is missing")
        self.assertEqual(summary.groups(), detail.groups())
        self.assertEqual(summary.groups(), tuple(str(facts["github"]["google-deepmind/formal-conjectures:" + k])
                                                 for k in ("merged", "open")))
        self.assertIn("formal-conjectures/pull/11712", readme)
        self.assertIn("prereg/wp1_lean4_repair_ablation_v17", readme)


if __name__ == "__main__":
    unittest.main()
