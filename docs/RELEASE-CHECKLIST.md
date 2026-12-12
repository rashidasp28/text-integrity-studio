# Public release checklist

## Automated gates

The current release dependency is `pypdf` 7.2.0, merged to `main` on
12 December 2026 as commit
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
- [ ] Verify the packaged PDF import regression in each standalone application
- [ ] Independently verify the executable checksums in each uploaded `SHA256SUMS.txt` and record the package hashes

Future builds run an automated packaged PDF-import smoke check and verify
executable checksums before upload. The boxes above remain open for the
current build until new three-platform evidence is available; interactive
acceptance and independent artifact verification remain separate gates.

GitHub reports these SHA-256 digests for the uploaded artifact ZIP archives from
that build. They are **archive digests, not checksums of the packaged executables**:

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
