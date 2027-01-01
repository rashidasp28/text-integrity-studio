# Public release checklist

The latest release-candidate build is from merged commit
[`5b3a8aed`](https://github.com/rashidasp28/text-integrity-studio/commit/5b3a8aed97e0b7a32e407129d5dde61e3118671f).
Its [Windows, macOS and Linux build](https://github.com/rashidasp28/text-integrity-studio/actions/runs/52960564757)
passed on 31 December 2026, along with the matching
[corpus](https://github.com/rashidasp28/text-integrity-studio/actions/runs/52960564697)
and [release-readiness](https://github.com/rashidasp28/text-integrity-studio/actions/runs/52960564766)
workflows. The latter includes unit tests, Bandit, pip-audit and SBOM generation.
The three uploaded artifact ZIPs were downloaded and independently verified on
1 January 2027 using `scripts/verify_release_artifact.py` from that exact
commit. Each archive SHA-256 matched GitHub's reported artifact digest, and
each executable SHA-256 matched its bundled `SHA256SUMS.txt`:

| Platform | Artifact ZIP SHA-256 | Executable SHA-256 |
|---|---|---|
| Linux | `276f665ae6176b068755ea051e9383d45940d56e743b351737f64a0c3fc6b236` | `386a999eeddc5020b57baae939dd1dd346eda41640405e474196b4129830e53a` |
| macOS | `062b4a8c05c38d706d95531e1d79cf226f5379a67cfbd387bb94a380a40611d9` | `7f73a174a654f06a3f3d2400b72a492613b92f2ad27d2515e7b7d82e01d55b1e` |
| Windows | `cfd6133ff0ad1b07e0c48d714ccd734e208e5d3022e996342b0d91ede08a8b42` | `5f7686e5f335411962b8321ef97fad7997f141fff3ad7e7f0245b83576b57fc3` |

This checks the downloaded bytes against GitHub's artifact digests and the
bundled manifests. It does not establish signing, cross-run reproducibility
or interactive platform acceptance. The earlier build evidence below remains
historical.

## Automated gates

The previous `pypdf` 7.4.2 release-candidate build is from merged commit
[`fd7f864`](https://github.com/rashidasp28/text-integrity-studio/commit/fd7f86448ffd89c4a414fd1b1889039fb9c2797f).
Its [Windows, macOS and Linux build](https://github.com/rashidasp28/text-integrity-studio/actions/runs/52331880503)
passed on 29 December 2026 after the cancelled macOS job was retried. The
matching [corpus](https://github.com/rashidasp28/text-integrity-studio/actions/runs/52331880413)
and [release-readiness](https://github.com/rashidasp28/text-integrity-studio/actions/runs/52331880467)
workflows passed, including unit tests, Bandit, pip-audit and SBOM generation.

The three uploaded artifact ZIPs were downloaded and independently checked on
29 December 2026. Each ZIP SHA-256 matched GitHub's reported artifact digest,
and each executable SHA-256 matched the manifest bundled in that ZIP:

| Platform | Artifact ZIP SHA-256 | Executable SHA-256 |
|---|---|---|
| Linux | `bab0d2d75d8d34950ab4d5d7830be15dffb83e71257e02e2e10ccfc809a468c1` | `85e8e6739813b655541b97d2e2b256daa858fb34a3185b4ccd55d1bb949480d2` |
| macOS | `963278e3dfd049fd9d0f86faf9806db4a30dc64859efb8b453dc40a435145737` | `bdfa40e976872df579b2ff19aad2397c50333af020cd682e89df348db91a3207` |
| Windows | `4c5da3f6bdbbe0184a143cd0ced157cf272586be7ce81c3f6d5195f61d5e323d` | `e74a77c117f134ed6ddb7e0c4eb26760898757e9260f8a26fee5277d22c8f8b0` |

This verifies those downloads against GitHub's digests and internal manifests.
It does not establish signing, cross-run reproducibility or interactive
platform acceptance. The 7.4.1 evidence below is retained as history.

The previous `pypdf` 7.4.1 release-candidate build is from merged commit
[`a740173`](https://github.com/rashidasp28/text-integrity-studio/commit/a74017390a0127a257dd06fca95072df5a5f4606).
Its [Windows, macOS and Linux build](https://github.com/rashidasp28/text-integrity-studio/actions/runs/51581087107)
passed on 24 December 2026, including regression tests, packaged PDF-import
smoke tests and generated-checksum verification on each platform. The matching
[corpus](https://github.com/rashidasp28/text-integrity-studio/actions/runs/51581087117)
and [release-readiness](https://github.com/rashidasp28/text-integrity-studio/actions/runs/51581087163)
workflows passed. The latter includes Bandit, pip-audit, unit tests and SBOM
generation. These CI checks do not establish binary reproducibility, signing or
interactive acceptance.

The three uploaded archives from that build were downloaded and independently
verified on 26 December 2026. Each ZIP's SHA-256 matched GitHub's reported
artifact digest, and each packaged executable matched the `SHA256SUMS.txt`
inside its downloaded archive:

| Platform | Artifact ZIP SHA-256 | Executable SHA-256 |
|---|---|---|
| Linux | `2254431e12db00e088836dd1e8020225d011012eece84e5ad1bc678f862fdd0a` | `a28e26937bf47447f483e1f6bc2d1f2bd99e3468100034c7df16aa70f41e397e` |
| macOS | `6a20a85e50ae0aa1c3bacadcae76a16372cc469627385622dc382079c0ae972e` | `077e6083f1116cedd33f8c8e1fd590f564f29a18381b2b9e73c6616053f4b1f0` |
| Windows | `dcbc87c48073fd0f999515f682490efc30160a14b367cae03a144fcdc35876a1` | `a9355431ef7a45805403c9e23f7c22f1aa5da8d4b1980accb758daad9307471c` |

The check used `scripts/verify_release_artifact.py` against each downloaded ZIP
and GitHub-reported digest. It establishes integrity of these downloads against
those digests and bundled manifests, not reproducibility across separate builds,
signing or interactive platform acceptance.

The previous standalone release-candidate build reviewed here is from commit
[`f39e8e7`](https://github.com/rashidasp28/text-integrity-studio/commit/f39e8e759819da0eecdaac0860375320ddbd0e0d),
which includes the non-object JSON request fix. Its
[Windows, macOS and Linux build](https://github.com/rashidasp28/text-integrity-studio/actions/runs/50291044662)
passed on 18 December 2026, including packaged PDF smoke and generated
checksum verification steps. The corresponding
[corpus](https://github.com/rashidasp28/text-integrity-studio/actions/runs/50291044623)
and [release-readiness](https://github.com/rashidasp28/text-integrity-studio/actions/runs/50291044627)
workflows also passed. These automated checks do not establish independent
artifact download verification, binary reproducibility, signing or interactive
platform acceptance for this commit.

The previous independently verified application build includes the local HTTP
security fix merged as
[`4d2cf3f`](https://github.com/rashidasp28/text-integrity-studio/commit/4d2cf3ff4628fa425b8e0ea1be4d52a9787c7df1).
Its [Windows, macOS and Linux build](https://github.com/rashidasp28/text-integrity-studio/actions/runs/49535283440)
passed packaged PDF smoke and checksum steps. The uploaded archives were
downloaded and independently verified on 15 December 2026 against GitHub's
reported ZIP digests and each executable's bundled `SHA256SUMS.txt`:

| Platform | Artifact ZIP SHA-256 | Executable SHA-256 |
|---|---|---|
| Linux | `bb73b8bdcfe4e08f0983c14b3ac9ff78bb745848648cad8a5763a7f8fbb5735e` | `35ab9587677f9114140ff97961a40e9103ed05738b5fb5a462cfb832c2862c72` |
| macOS | `ba617d72fae56002c83d6f176e4e667c2922eb31096c2355697cd392a3171689` | `f7bbdd7d24c39c5c60b70630c5227aae80305c2b10a97c40073b76750bc03520` |
| Windows | `5d495f0867f00fc7f21537fee5c63fe9ae0928464bfdf23a7ee426b5fe7652b1` | `3e45a0bdd5614036e8fa946e062c6c45842fe43afe13624df49d5453945c5c97` |

These are integrity checks, not evidence of reproducibility, signing or
interactive platform acceptance. The earlier pypdf 7.3.1 build evidence below
remains historical after the security fix.

The current release dependency is `pypdf` 7.3.1, merged to `main` on
14 December 2026 as commit
[`6450a4d`](https://github.com/rashidasp28/text-integrity-studio/commit/6450a4d5e6651c72353a45028d9834ccaa95c2c9).
Its [dependency PR](https://github.com/rashidasp28/text-integrity-studio/pull/25)
and merged `main` commit passed corpus validation and release readiness.
The [three-platform build](https://github.com/rashidasp28/text-integrity-studio/actions/runs/49241151301)
for that commit passed its packaged PDF smoke test and checksum steps on
Windows, macOS and Linux. Its uploaded ZIP archives were downloaded and
independently checked on 14 December 2026. Each ZIP's SHA-256 matched the
digest reported by GitHub, and the executable inside each ZIP matched its
bundled `SHA256SUMS.txt`:

| Platform | Artifact ZIP SHA-256 | Executable SHA-256 |
|---|---|---|
| Linux | `ca57d03cdbaaf6cac451eb56c30a0f47bb269dba4dded2bd8fe960a8d015ab68` | `bb66bd0228e1932d1183e5ade404c4c977bdafe5be68171c9e306999a03d0ddb` |
| macOS | `62265b38ca897127cf4183715e51f282dbec91aec9270b6dd58a396f4a24c18b` | `80c49eb2692a8b72ecf7bda3ee6fda6f22e0db1b551cefef377d879e8ce7285e` |
| Windows | `f5f5e4bc2dfb0276c8e5897b38f0b91c1c716c612cac12fe67c72b0cb2d1d06f` | `804afe7d5b0388a2b55edd572b3ec381147ef81d840049d04be52efeb80067b5` |

The verification can be repeated with `python scripts/verify_release_artifact.py
<downloaded-artifact.zip> --expected-archive-sha256 <GitHub-artifact-digest>`.
These checks establish the integrity of these downloaded archives against the
reported digests and bundled manifests, not reproducibility across separate
builds or suitability for public release.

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
The `python scripts/release_check.py --production` gate requires version
`1.0.0`, the reviewed signing marker and every human-gate checkbox above. A
checked box records a human decision; it does not substitute for the test,
review or signing evidence. Keep that evidence with the release review.
The standalone build workflow passes its GitHub ref to this gate: a `v1.*` tag
uses production checks, and every tag must match the project version. This
prevents a v1.0.0 tag from taking the release-candidate-only path. Signing and
acceptance evidence still require human review before a production release.
