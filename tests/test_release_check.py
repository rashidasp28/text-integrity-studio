"""Release metadata must track the pinned runtime dependencies."""

import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from scripts import release_check


class ReleaseMetadataTests(unittest.TestCase):
    def test_runtime_notices_match_pinned_versions(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "docs").mkdir()
            project = root / "pyproject.toml"
            project.write_text('[project]\nversion = "0.8.0"\ndependencies = ["pypdf==7.3.1"]\n', encoding="utf-8")
            (root / "requirements-runtime.txt").write_text("pypdf==7.3.1\n", encoding="utf-8")
            notice = root / "docs/THIRD-PARTY-NOTICES.md"
            licence = root / "docs/LICENSING-STATUS.md"
            notice.write_text("pypdf 7.3.1", encoding="utf-8")
            licence.write_text("pypdf 7.3.1", encoding="utf-8")

            with patch.object(release_check, "ROOT", root):
                matching = release_check.run_checks()
                notice.write_text("pypdf 6.17.0", encoding="utf-8")
                stale = release_check.run_checks()
                notice.write_text("pypdf 7.3.1", encoding="utf-8")
                licence.write_text("pypdf 6.17.0", encoding="utf-8")
                stale_licence = release_check.run_checks()
                licence.write_text("pypdf 7.3.1", encoding="utf-8")
                project.write_text('[project]\nversion = "0.8.0"\ndependencies = ["pypdf==7.2.0"]\n', encoding="utf-8")
                mismatched_project = release_check.run_checks()

            check = "runtime-notice:THIRD-PARTY-NOTICES.md:pypdf"
            matching_checks = {item["check"]: item for item in matching["checks"]}
            stale_checks = {item["check"]: item for item in stale["checks"]}
            self.assertTrue(matching_checks[check]["passed"])
            self.assertFalse(stale_checks[check]["passed"])
            self.assertIn(check, stale["blocking_failures"])
            self.assertIn("runtime-notice:LICENSING-STATUS.md:pypdf", stale_licence["blocking_failures"])
            self.assertIn("runtime-pins-match-project", mismatched_project["blocking_failures"])


if __name__ == "__main__":
    unittest.main()
