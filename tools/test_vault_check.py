"""Run with python3 -m unittest discover -s tools."""

import tempfile
import unittest
from pathlib import Path

from vault_check import check


class ProjectStatusTests(unittest.TestCase):
    def test_project_status(self):
        with tempfile.TemporaryDirectory() as folder:
            hub = Path(folder, "10-Projects", "Demo", "Demo.md")
            hub.parent.mkdir(parents=True)
            fields = "---\ncreated: 2027-01-01\nupdated: 2027-01-01\ntype: project\ntags: []\n"
            for status in ("status: active", "status: archived", "", "status:",
                           "status: []", "status: [active]", "status: unknown"):
                with self.subTest(status=status):
                    hub.write_text(fields + status + "\n---\n# Demo\n", encoding="utf-8")
                    errors = check(folder)["errors"]
                    if status in ("status: active", "status: archived"):
                        self.assertEqual(errors, [])
                    else:
                        self.assertEqual(len(errors), 1)
                        self.assertIn("project hub needs status", errors[0]["problem"])


if __name__ == "__main__":
    unittest.main()
