# Security review for v0.8.0 release candidate

## Boundaries reviewed

- The local server accepts connections only on loopback addresses.
- The local browser server rejects foreign Host and Origin headers, requires
  JSON POSTs, and rejects non-positive or oversized request lengths. This
  reduces DNS-rebinding and cross-site request risks; it does not replace
  independent browser security testing.
- Request bodies, individual documents, archives, extracted text and batch files
  have explicit limits.
- The local API rejects JSON values other than an object with a client error,
  so malformed top-level requests do not abort the request handler.
- Integrity-review exclusions reject nested or non-string JSON values with a
  client error, leaving the local request handler available for later requests.
- The optional authorship-transparency statement accepts text only; a non-text
  JSON value returns a client error without stopping later audit requests.
- Long text uses a coarser diff alignment to avoid costly matching on common
  repeated-character inputs. The original and output remain reconstructible;
  unusually shaped input may still require substantial processing time.
- Authorised-corpus comparison rejects excessive estimated repeated-token
  matching work with a client error, rather than silently omitting matches.
  This heuristic is not a strict worst-case execution-time guarantee.
- DOCX input is processed as data. Archive paths, macros, entry counts,
  decompressed sizes and compression ratios are checked.
- HTML script, style and noscript content is excluded during extraction.
- Encrypted and oversized PDFs are rejected. PDF extraction is text-only.
- Source text, file paths and decoded payloads are excluded from server logs.
- Public-source search and external rewrite services remain disabled.

## Automated evidence

The Release readiness workflow runs Bandit, pip-audit, corpus validation, unit
tests and CycloneDX SBOM generation. Reports are retained as workflow artifacts.
The standalone release-candidate build also reruns on main when release-verification
scripts, regression tests, or the runtime pin file change, so a merged verifier or
pin update receives cross-platform build and smoke-test evidence.

## Residual risks

- Artifact verification rejects unsafe ZIP member paths and symbolic links before
  accepting a downloaded release candidate. It does not make unsigned builds
  trustworthy or prove cross-run reproducibility. Regression tests construct
  unsafe ZIP names directly so checks are portable across host platforms.
  Verification checks original stored names before Windows path normalization
  and rejects embedded NULs before ZIP readers can truncate member names.
- PyInstaller executables are not yet signed.
- DOCX and PDF parsers process complex attacker-controlled formats.
- The browser interface has not completed independent penetration testing.
- The loopback API has no per-session authentication; other local processes can
  still send HTTP requests with trusted headers.
- Unicode policies can produce false positives in multilingual material.
- Cross-run binary reproducibility has not been independently established;
  dependencies are pinned, and each artifact carries its own checksum.

These items block the final v1.0.0 release where indicated in the release
checklist. The release candidate is intended for controlled testing.
