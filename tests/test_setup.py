
import unittest
from pathlib import Path


class TestSetup(unittest.TestCase):

    def test_repository_structure(self):
        root = Path(__file__).resolve().parents[1]
        self.assertTrue((root / ".github" / "workflows").is_dir())

    def test_python_environment(self):
        import sys
        self.assertGreaterEqual(sys.version_info, (3, 12))


if __name__ == "__main__":
    unittest.main()
