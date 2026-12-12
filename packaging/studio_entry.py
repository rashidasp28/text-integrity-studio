"""Standalone application entry point used by PyInstaller."""

import sys

from text_integrity.packaged_smoke import check_pdf_import
from text_integrity.studio import run_studio


if __name__ == "__main__":
    if sys.argv[1:] == ["--smoke-pdf"]:
        check_pdf_import()
        print("Packaged PDF import smoke test passed.")
    else:
        run_studio()
