"""Release metadata must track the pinned runtime dependencies."""

import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from scripts import release_check


class ReleaseMetadataTests(unittest.TestCase):
    def test_production_requires_every_human_approval(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            for relative in release_check.REQUIRED_FILES:
                path = root / relative
                path.parent.mkdir(parents=True, exist_ok=True)
                path.touch()
            (root / "pyproject.toml").write_text(
                '[project]\nversion = "1.0.0"\ndependencies = []\n', encoding="utf-8"
            )
            (root / "LICENSE").write_text("MIT License\n", encoding="utf-8")
            (root / "packaging/SIGNING-READY").touch()
            checklist = root / "docs/RELEASE-CHECKLIST.md"
            approved = "## Human gates\n\n" + "".join(
                f"- [x] {label}\n" for label in release_check.PRODUCTION_APPROVALS
            )
            with patch.object(release_check, "ROOT", root):
                checklist.write_text(approved, encoding="utf-8")
                ready = release_check.run_checks(production=True)
                tagged_ready = release_check.run_checks(github_ref="refs/tags/v1.0.0")
                tagged_mismatch = release_check.run_checks(github_ref="refs/tags/v1.0.1")
                for label in release_check.PRODUCTION_APPROVALS:
                    checklist.write_text(
                        approved.replace(f"- [x] {label}", f"- [ ] {label}"),
                        encoding="utf-8",
                    )
                    report = release_check.run_checks(production=True)
                    self.assertIn(f"human-approval:{label}", report["blocking_failures"])
                    self.assertFalse(report["passed"])
                checklist.write_text(approved, encoding="utf-8")
                (root / "pyproject.toml").write_text(
                    '[project]\nversion = "0.8.0"\ndependencies = []\n', encoding="utf-8"
                )
                wrong_version = release_check.run_checks(production=True)
            self.assertTrue(ready["passed"])
            self.assertTrue(tagged_ready["passed"])
            self.assertEqual(tagged_ready["release_level"], "production")
            self.assertIn("tag-matches-project-version", tagged_mismatch["blocking_failures"])
            self.assertIn("production-version", wrong_version["blocking_failures"])

    def test_version_tag_selects_production_gate_and_must_match_project(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "pyproject.toml").write_text(
                '[project]\nversion = "0.8.0"\ndependencies = []\n', encoding="utf-8"
            )
            with patch.object(release_check, "ROOT", root):
                branch = release_check.run_checks(github_ref="refs/heads/main")
                candidate = release_check.run_checks(github_ref="refs/tags/v0.8.0")
                mismatched = release_check.run_checks(github_ref="refs/tags/v0.8.1")
                production = release_check.run_checks(github_ref="refs/tags/v1.0.0")
            self.assertEqual(branch["release_level"], "release-candidate")
            self.assertEqual(candidate["release_level"], "release-candidate")
            self.assertNotIn("tag-matches-project-version", candidate["blocking_failures"])
            self.assertIn("tag-matches-project-version", mismatched["blocking_failures"])
            self.assertEqual(production["release_level"], "production")
            self.assertIn("production-version", production["blocking_failures"])

    def test_standalone_build_passes_ref_into_release_gate(self):
        workflow = (
            Path(__file__).resolve().parents[1] / ".github/workflows/build-alpha.yml"
        ).read_text(encoding="utf-8")
        self.assertIn('release_check.py --github-ref "${{ github.ref }}"', workflow)

    def test_main_build_covers_release_verifier_changes(self):
        workflow = (
            Path(__file__).resolve().parents[1] / ".github/workflows/build-alpha.yml"
        ).read_text(encoding="utf-8")
        push_triggers = workflow.split("  push:\n", 1)[1].split("\npermissions:", 1)[0]
        for path in ("scripts/**", "tests/**", "requirements-runtime.txt"):
            with self.subTest(path=path):
                self.assertIn(f'      - "{path}"', push_triggers)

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
