"""Independently verify a downloaded release-candidate artifact ZIP."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import zipfile
from pathlib import Path


MAX_EXECUTABLE_BYTES = 100 * 1024 * 1024
MANIFEST_PATH = "dist/SHA256SUMS.txt"
EXECUTABLES = ("dist/Text-Integrity-Studio", "dist/Text-Integrity-Studio.exe")


def _sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as source:
        for chunk in iter(lambda: source.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def verify_artifact(path: Path, expected_archive_sha256: str) -> dict[str, str]:
    """Check the ZIP digest and the executable against its internal manifest."""
    if not re.fullmatch(r"[0-9a-f]{64}", expected_archive_sha256):
        raise ValueError("Expected archive SHA-256 must be 64 lowercase hex characters.")
    archive_sha256 = _sha256_file(path)
    if archive_sha256 != expected_archive_sha256:
        raise ValueError("Artifact ZIP SHA-256 does not match the reported digest.")
    try:
        with zipfile.ZipFile(path) as archive:
            names = archive.namelist()
            if len(names) != len(set(names)):
                raise ValueError("Artifact ZIP has duplicate member names.")
            for info in archive.infolist():
                # Windows normalizes backslashes in filename; validate the stored name.
                name = info.orig_filename
                if (not name or name.startswith("/") or re.match(r"^[A-Za-z]:", name) or "\\" in name or "\x00" in name
                        or any(part in (".", "..") for part in name.split("/"))
                        or (info.external_attr >> 16) & 0o170000 == 0o120000):
                    raise ValueError("Artifact ZIP has an unsafe member path or link.")
            executables = [name for name in EXECUTABLES if name in names]
            if MANIFEST_PATH not in names or len(executables) != 1:
                raise ValueError("Artifact ZIP must contain one executable and its checksum manifest.")
            executable = executables[0]
            if archive.getinfo(MANIFEST_PATH).file_size > 256:
                raise ValueError("Artifact checksum manifest is unexpectedly large.")
            if archive.getinfo(executable).file_size > MAX_EXECUTABLE_BYTES:
                raise ValueError("Artifact executable exceeds the verification size limit.")
            manifest = archive.read(MANIFEST_PATH).decode("ascii")
            match = re.fullmatch(r"([0-9a-f]{64}) [ *](Text-Integrity-Studio(?:\.exe)?)\n?", manifest)
            if match is None or match.group(2) != Path(executable).name:
                raise ValueError("Artifact checksum manifest is malformed or names a different executable.")
            digest = hashlib.sha256()
            with archive.open(executable) as source:
                for chunk in iter(lambda: source.read(1024 * 1024), b""):
                    digest.update(chunk)
            executable_sha256 = digest.hexdigest()
            if executable_sha256 != match.group(1):
                raise ValueError("Artifact executable SHA-256 does not match its manifest.")
    except (zipfile.BadZipFile, UnicodeError) as error:
        raise ValueError("Artifact ZIP or checksum manifest could not be read safely.") from error
    return {
        "archive_sha256": archive_sha256,
        "executable": Path(executable).name,
        "executable_sha256": executable_sha256,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("--expected-archive-sha256", required=True)
    args = parser.parse_args()
    try:
        result = verify_artifact(args.archive, args.expected_archive_sha256)
    except (OSError, ValueError) as error:
        parser.exit(1, f"Artifact verification failed: {error}\n")
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
