"""Regression coverage for the standalone PDF import smoke check."""

import unittest
from unittest.mock import patch

from text_integrity.packaged_smoke import check_pdf_import


class PackagedSmokeTests(unittest.TestCase):
    def test_selectable_pdf_import_and_warning(self):
        check_pdf_import()

    def test_missing_pdf_support_fails_the_smoke_check(self):
        with patch(
            "text_integrity.packaged_smoke.import_document",
            side_effect=ValueError("PDF extraction support is not installed."),
        ):
            with self.assertRaisesRegex(ValueError, "PDF extraction support"):
                check_pdf_import()


if __name__ == "__main__":
    unittest.main()
