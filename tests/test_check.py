
import tempfile
import unittest
from pathlib import Path

from repo_healthcheck.check import inspect_repository


class InspectRepositoryTests(unittest.TestCase):
    def test_detects_present_files(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            for name in ("README.md", "LICENSE", "CONTRIBUTING.md"):
                (root / name).write_text("test")
            (root / "tests").mkdir()

            result = inspect_repository(root)
            self.assertTrue(all(result.values()))

    def test_reports_missing_items(self):
        with tempfile.TemporaryDirectory() as temp:
            result = inspect_repository(Path(temp))
            self.assertFalse(any(result.values()))


if __name__ == "__main__":
    unittest.main()
