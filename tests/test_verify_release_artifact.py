"""Independent verification of uploaded release-candidate packages."""

import hashlib
import tempfile
import unittest
import warnings
import zipfile
from pathlib import Path

from scripts.verify_release_artifact import verify_artifact


class ReleaseArtifactTests(unittest.TestCase):
    def _archive(self, path: Path, *, executable: bytes = b"standalone", checksum: str | None = None) -> str:
        expected = checksum or hashlib.sha256(executable).hexdigest()
        with zipfile.ZipFile(path, "w") as archive:
            archive.writestr("dist/Text-Integrity-Studio", executable)
            archive.writestr("dist/SHA256SUMS.txt", f"{expected}  Text-Integrity-Studio\n")
        return hashlib.sha256(path.read_bytes()).hexdigest()

    def test_valid_archive_and_executable(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "release.zip"
            expected = self._archive(path)
            result = verify_artifact(path, expected)
            self.assertEqual(result["archive_sha256"], expected)
            self.assertEqual(result["executable_sha256"], hashlib.sha256(b"standalone").hexdigest())

    def test_rejects_wrong_archive_digest(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "release.zip"
            self._archive(path)
            with self.assertRaisesRegex(ValueError, "ZIP SHA-256"):
                verify_artifact(path, "0" * 64)

    def test_rejects_wrong_executable_digest(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "release.zip"
            expected = self._archive(path, checksum="0" * 64)
            with self.assertRaisesRegex(ValueError, "executable SHA-256"):
                verify_artifact(path, expected)

    def test_windows_binary_manifest(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "windows.zip"
            executable = b"windows-standalone"
            checksum = hashlib.sha256(executable).hexdigest()
            with zipfile.ZipFile(path, "w") as archive:
                archive.writestr("dist/Text-Integrity-Studio.exe", executable)
                archive.writestr("dist/SHA256SUMS.txt", f"{checksum} *Text-Integrity-Studio.exe\n")
            expected = hashlib.sha256(path.read_bytes()).hexdigest()
            self.assertEqual(verify_artifact(path, expected)["executable_sha256"], checksum)

    def test_rejects_manifest_for_different_executable(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "release.zip"
            with zipfile.ZipFile(path, "w") as archive:
                archive.writestr("dist/Text-Integrity-Studio", b"standalone")
                archive.writestr("dist/SHA256SUMS.txt", "0" * 64 + "  Other-Application\n")
            expected = hashlib.sha256(path.read_bytes()).hexdigest()
            with self.assertRaisesRegex(ValueError, "different executable"):
                verify_artifact(path, expected)

    def test_rejects_unsafe_extra_member(self):
        for member in ("../unexpected", "/absolute", "C:/drive"):
            with self.subTest(member=member), tempfile.TemporaryDirectory() as directory:
                path = Path(directory) / "release.zip"
                checksum = self._archive(path)
                with zipfile.ZipFile(path, "a") as archive:
                    archive.writestr(member, b"unexpected")
                checksum = hashlib.sha256(path.read_bytes()).hexdigest()
                with self.assertRaisesRegex(ValueError, "unsafe member"):
                    verify_artifact(path, checksum)

    def test_rejects_backslash_member_on_all_platforms(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "release.zip"
            self._archive(path)
            with zipfile.ZipFile(path, "a") as archive:
                archive.writestr("dist/unexpected", b"unexpected")
            # ZIP writers on Windows normalize backslashes, so alter the stored
            # member name in both headers without changing its byte length.
            data = path.read_bytes().replace(b"dist/unexpected", b"dist\\unexpected")
            path.write_bytes(data)
            checksum = hashlib.sha256(data).hexdigest()
            with self.assertRaisesRegex(ValueError, "unsafe member"):
                verify_artifact(path, checksum)

    def test_rejects_nul_in_stored_member_name(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "release.zip"
            self._archive(path)
            with zipfile.ZipFile(path, "a") as archive:
                archive.writestr("dist/extra", b"extra")
            # ZIP readers truncate names at NUL; patch both equal-length headers.
            data = path.read_bytes()
            self.assertEqual(data.count(b"dist/extra"), 2)
            data = data.replace(b"dist/extra", b"dist/x\x00tra")
            path.write_bytes(data)
            checksum = hashlib.sha256(data).hexdigest()
            with self.assertRaisesRegex(ValueError, "unsafe member"):
                verify_artifact(path, checksum)

    def test_rejects_symlink_member(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "release.zip"
            self._archive(path)
            link = zipfile.ZipInfo("dist/extra-link")
            link.create_system = 3
            link.external_attr = 0o120777 << 16
            with zipfile.ZipFile(path, "a") as archive:
                archive.writestr(link, "target")
            checksum = hashlib.sha256(path.read_bytes()).hexdigest()
            with self.assertRaisesRegex(ValueError, "unsafe member"):
                verify_artifact(path, checksum)

    def test_rejects_duplicate_members(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "release.zip"
            with zipfile.ZipFile(path, "w") as archive:
                archive.writestr("dist/Text-Integrity-Studio", b"one")
                with warnings.catch_warnings():
                    warnings.simplefilter("ignore", UserWarning)
                    archive.writestr("dist/Text-Integrity-Studio", b"two")
                archive.writestr("dist/SHA256SUMS.txt", "0" * 64 + "  Text-Integrity-Studio\n")
            expected = hashlib.sha256(path.read_bytes()).hexdigest()
            with self.assertRaisesRegex(ValueError, "duplicate"):
                verify_artifact(path, expected)


if __name__ == "__main__":
    unittest.main()
