# Public release checklist

## Automated gates

The current release dependency is `pypdf` 7.3.1, merged to `main` on
14 December 2026 as commit
[`6450a4d`](https://github.com/rashidasp28/text-integrity-studio/commit/6450a4d5e6651c72353a45028d9834ccaa95c2c9).
Its [dependency PR](https://github.com/rashidasp28/text-integrity-studio/pull/25)
and merged `main` commit passed corpus validation and release readiness.
The [three-platform build](https://github.com/rashidasp28/text-integrity-studio/actions/runs/49241151301)
contains the current dependency; review its status before distributing artifacts.

### Historical 7.2.0 evidence

The earlier `pypdf` 7.2.0 was merged to `main` on 12 December 2026 as commit
[`f125afc`](https://github.com/rashidasp28/text-integrity-studio/commit/f125afca9c10d43650abf624bc6d28169c35cba2).
The dependency pull-request commit `4609b058948e7233351b3231aff259fa50766f78`
passed [Phase 0 corpus validation](https://github.com/rashidasp28/text-integrity-studio/actions/runs/46289274244)
and [release readiness](https://github.com/rashidasp28/text-integrity-studio/actions/runs/46289274235).
The merged `main` commit also passed
[Phase 0 corpus validation](https://github.com/rashidasp28/text-integrity-studio/actions/runs/48960237905)
and [release readiness](https://github.com/rashidasp28/text-integrity-studio/actions/runs/48960237857).
These jobs include the behavioral corpus, unit tests, CLI smoke test,
release-gate verification, Bandit static analysis, dependency vulnerability
audit, CycloneDX SBOM generation and regression automation.

- [x] Behavioral corpus and unit tests pass for the 7.2.0 `main` commit
- [x] Bandit static scan passes for the 7.2.0 `main` commit
- [x] pip-audit reports no known dependency vulnerabilities for the 7.2.0 `main` commit
- [x] CycloneDX SBOM is generated for the 7.2.0 `main` commit
- [x] Windows, macOS and Linux standalone artifacts rebuilt from the 7.2.0 `main` commit in the [three-platform build](https://github.com/rashidasp28/text-integrity-studio/actions/runs/48960237856)
- [x] Verify the packaged PDF import regression in each standalone application
- [x] Independently verify the executable checksums in each uploaded `SHA256SUMS.txt` and record the package hashes

The [12 December 2026 three-platform build](https://github.com/rashidasp28/text-integrity-studio/actions/runs/48972563362)
passed the packaged PDF-import smoke check and checksum-verification steps on
Windows, macOS and Linux. The smoke check imports a one-page selectable-text
PDF and checks extracted text, page count and layout warning. It does not
replace the interactive acceptance tests below.

The uploaded artifact ZIP archives were downloaded independently. Each ZIP's
SHA-256 matched GitHub's reported artifact digest, and each executable's
SHA-256 matched the `SHA256SUMS.txt` inside that downloaded archive:

| Platform | Artifact ZIP SHA-256 | Executable SHA-256 |
|---|---|---|
| Linux | `f98180a03dcb506f292fb8520c4b8494b9155af03c66e8326d8068a138a231c3` | `b028a0ac62b2f21114de4c48da70c6f986f64ac88a9471589c03844facf85654` |
| macOS | `814ec9426f6703e3a8a8e3049ed62b51f64aff223c545f3dff40d1f5cd325164` | `8f99327b19fda44fd2eb55cb8c64dcaa0cf1b332b68d963cf8671c4012aa28f6` |
| Windows | `ec86eeeafaf6fde5c7ee383dc5e3040e5eb3d7986ec8e749de5849baa72d5038` | `9a1776b5ad1cc6786576b9c15e86a38c7882daaec71d79b16f50bcdedfccf242` |

GitHub reported these SHA-256 digests for the earlier 7.2.0 rebuild's uploaded
artifact ZIP archives. They are **archive digests, not checksums of the packaged
executables**, and remain historical evidence:

- Linux archive: `sha256:aa56bd77fee9a6c3d65c3fcf890df2a39c14911d40ecc4c678a50db369c6f634`
- macOS archive: `sha256:6d4b5be47b88295c7f15afea56f33e3810430e95da960e6b2ae822f36b676f8d`
- Windows archive: `sha256:cb3837fe27be3fdc1a6e08b7a6463d877b8e52beb929904d6d0647ef6593526c`

The [previous three-platform build](https://github.com/rashidasp28/text-integrity-studio/actions/runs/35691283538)
was for `pypdf` 6.19.0 on 22 September 2026 and is historical evidence only.
Automated checks do not replace platform-specific human acceptance tests.

## Human gates

- [ ] Acceptance tests completed on Windows
- [ ] Acceptance tests completed on macOS
- [ ] Acceptance tests completed on Linux
- [x] Project licence selected: MIT
- [ ] Project licence legal review recorded
- [ ] Third-party notices reviewed
- [ ] Windows signing certificate configured
- [ ] Apple signing identity and notarisation configured
- [ ] Linux distribution/signing decision recorded
- [ ] Privacy and security documentation reviewed

Version 1.0.0 must not be tagged until every critical gate is complete.
