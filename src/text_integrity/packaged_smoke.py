"""Offline smoke check for the standalone application's PDF import path."""

from __future__ import annotations

import base64

from .documents import import_document


def _sample_pdf() -> bytes:
    """Build a tiny selectable-text PDF without external files or services."""
    content = b"BT /F1 12 Tf 20 200 Td (Studio PDF smoke) Tj ET"
    objects = (
        b"<< /Type /Catalog /Pages 2 0 R >>",
        b"<< /Type /Pages /Kids [3 0 R] /Count 1 >>",
        b"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 300 300] "
        b"/Resources << /Font << /F1 4 0 R >> >> /Contents 5 0 R >>",
        b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>",
        b"<< /Length " + str(len(content)).encode("ascii") + b" >>\nstream\n"
        + content + b"\nendstream",
    )
    output = bytearray(b"%PDF-1.4\n%\xe2\xe3\xcf\xd3\n")
    offsets = [0]
    for number, body in enumerate(objects, start=1):
        offsets.append(len(output))
        output.extend(f"{number} 0 obj\n".encode("ascii") + body + b"\nendobj\n")
    xref_offset = len(output)
    output.extend(f"xref\n0 {len(offsets)}\n0000000000 65535 f \n".encode("ascii"))
    for offset in offsets[1:]:
        output.extend(f"{offset:010d} 00000 n \n".encode("ascii"))
    output.extend(
        f"trailer\n<< /Size {len(offsets)} /Root 1 0 R >>\n"
        f"startxref\n{xref_offset}\n%%EOF\n".encode("ascii")
    )
    return bytes(output)


def check_pdf_import() -> None:
    """Fail if the bundled importer or pypdf cannot extract selectable text."""
    result = import_document("smoke.pdf", base64.b64encode(_sample_pdf()).decode("ascii"))
    if result["text"].strip() != "Studio PDF smoke":
        raise RuntimeError("Packaged PDF text extraction returned unexpected content.")
    if result["structure"] != {"pages": 1}:
        raise RuntimeError("Packaged PDF import returned unexpected page metadata.")
    if not any("does not preserve layout" in warning for warning in result["warnings"]):
        raise RuntimeError("Packaged PDF import omitted the layout warning.")
