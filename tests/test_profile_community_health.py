import ast
import pathlib
import unittest

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
REQUIRED = [
    "README.md",
    "LICENSE",
    "CODE_OF_CONDUCT.md",
    "CONTRIBUTING.md",
    ".github/ISSUE_TEMPLATE.md",
    ".github/PULL_REQUEST_TEMPLATE.md",
    ".github/workflows/ci.yml",
]

class TestProfileCommunityHealth(unittest.TestCase):
    def test_01_required_files_exist(self):
        missing = [r for r in REQUIRED if not (REPO_ROOT / r).is_file() or (REPO_ROOT / r).stat().st_size < 40]
        self.assertEqual(missing, [], f"Missing files: {missing}")

    def test_02_license_is_mit(self):
        text = (REPO_ROOT / "LICENSE").read_text(encoding="utf-8")
        self.assertIn("MIT License", text)
        self.assertIn("Permission is hereby granted, free of charge", text)

    def test_03_zero_0x24_and_zero_bare_assert(self):
        for r in REQUIRED[1:] + ["tests/test_profile_community_health.py"]:
            self.assertNotIn(0x24, (REPO_ROOT / r).read_bytes(), f"0x24 in {r}")
        tree = ast.parse(pathlib.Path(__file__).read_text(encoding="utf-8"))
        self.assertEqual([n.lineno for n in ast.walk(tree) if isinstance(n, ast.Assert)], [])

if __name__ == "__main__":
    unittest.main(verbosity=2)
