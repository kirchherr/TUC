# Protected 0.2.0 candidate from `9fb35ef`

This packet submits TUC 0.2.0 for the M0 freeze review at
`9fb35efc442d75cb0df73beb5025ee89258df978`. The proposed support scope is the
bounded model API, reusable sessions and installed `tuc-model-app` on Linux
x86-64, CPython 3.12 and local Docker with the all-C11 execution boundary.
[Release scope](../RELEASE_SECURITY.md)

## Source and artifacts

PR #149 merged through the normal Codeowner path. The approved PR tree, its
test-merge tree and protected `main` have Git tree
`361d6b799ae79a7ed0969c60115e385098aff237`. At candidate dispatch, 31 checks on
that `main` SHA had succeeded and two were expected skips. The main Python
job passed 7,801 tests and two skips. The protected candidate completed all
27 build steps, including Ruff, strict Mypy and 7,801 tests with two skips.
[Merged review](https://github.com/kirchherr/TUC/pull/149) ·
[Main regression](https://github.com/kirchherr/TUC/actions/runs/48732441070/job/149804773872) ·
[Candidate build](https://github.com/kirchherr/TUC/actions/runs/48736079581/job/149816737750)

| Item | SHA-256 |
| --- | --- |
| Candidate ZIP, 56,367,126 bytes | `fe0a0782b4683486a68a0b67636fd6bdfe89a87740fc24e508d0968ed6cda36f` |
| `tuc-0.2.0-py3-none-any.whl` | `ee28960379611e1c20ccef9b08fbf298119accf388005c9045956e680a1ce2a6` |
| `tuc-0.2.0.tar.gz` | `013c1ff8a86d8467af7735960e0144e33eeccba9953d3c72bdabdc699c9a0941` |
| Candidate worker OCI archive | `84dc4d9c0d5efd7e4120503fabfbbd8afe9cb90d584b206ff7ae4b587927cca7` |
| Research build lock | `88847096f470feeb70f9e14bd61d2e9a7ab6f1ebf48b4beb069d1be08f05ab1f` |

The download matched GitHub's ZIP digest and length, the ten expected files
and nine checksums. The worker SBOM binds nine material paths and the 16
Debian package pins. A separate local verification used GitHub CLI 2.106.1
and the public attestations to check five SLSA provenance statements and
three CycloneDX SBOM statements. It checked the source and signer digests,
workflow path, repository ID `1260144654`, owner ID `159765997`, hosted-runner
identity and the actual dispatch run and attempt.
[Candidate archive](https://github.com/kirchherr/TUC/actions/runs/48736079581/artifacts/16498177920) ·
[Artifact manifest](research-candidate-9fb35ef/candidate-artifacts.json) ·
[Attestations](research-candidate-9fb35ef/provenance-verification.json)

## Worker review

The merged worker job checked all 16 installed Debian versions, the fixed
source request, the OCI image identity and rejection of the host-network
build request. A separate scan read the candidate's actual OCI archive using
Trivy 0.76.2 and the database published December 11 at 07:12 UTC. It reports
341 advisory/package matches, zero with an available fix and zero language
package matches. The package rows and unfiltered scan digest are retained.
[Worker job](https://github.com/kirchherr/TUC/actions/runs/48732440811/job/149804773250) ·
[Scan receipt](research-candidate-9fb35ef/image-security-triage.json) ·
[Advisory rows](research-candidate-9fb35ef/worker-advisory-matches.json)

- The Bookworm SQLite row requires an SQL execution path. The bounded worker
  accepts the fixed source protocol and its six-module closure has no SQL
  interface. [Debian CVE-2025-7458](https://security-tracker.debian.org/tracker/CVE-2025-7458)
- The zlib row refers to MiniZip. Debian's Bookworm zlib excludes the affected
  component, and the worker inventory contains no MiniZip package.
  [Debian CVE-2023-45853](https://security-tracker.debian.org/tracker/CVE-2023-45853)

The copy-only installed converter has a separate Python Bookworm base. Both
its pinned image and the current official tag have 57 rows with available
fixes. The reviewed entry point admits the bounded UTF-8/JSON source protocol,
uses fixed imports, and runs without caller-selected encodings, external tools,
partition probing, mounting or package installation. The reported base
findings remain visible for that image. Review this scope when approving the
candidate. [December package review](RESEARCH_WORKER_SECURITY_20261209.md)

## Supplied-wheel rehearsal and acceptance

The GitHub-hosted rehearsal used the exact protected wheel in a fresh
environment outside the checkout. All 15 steps passed, including 37 targeted
tests, wheel provenance and the native model, session and CLI runs. The
12 observation JSON files were checked again locally by the offline auditor.
Its output matched the CI audit byte for byte.
[Linux rehearsal](https://github.com/kirchherr/TUC/actions/runs/48798034191/job/150028279766) ·
[Rehearsal archive](https://github.com/kirchherr/TUC/actions/runs/48798034191/artifacts/16527154921) ·
[Verification index](research-candidate-9fb35ef/rehearsal-verification.json) ·
[Retained hashes](research-candidate-9fb35ef/SHA256SUMS)

The rehearsal checked 18 scalar results and four rejection controls per
audit. It recorded two session builds, four native invocations, three
successes and sequences `[1,2,1]`. The CLI recorded three successful requests,
seven rejection controls, batch `[1,2]`, single `1` and clean workspaces.
[Supplied-wheel observations](research-candidate-9fb35ef/supplied-wheel/rehearsal.json)

The GitHub runner reported runc 1.5.3, libseccomp 2.5.5 and Docker's built-in
seccomp profile. [PR #150](https://github.com/kirchherr/TUC/pull/150)
merged this evidence on December 15. The
[post-review project run](PROJECT_REPRODUCTION_9FB35EF.md) supplies the
M1 observations, host inventory and scope limits for 0.2.0. Independent
reproduction remains optional. M2 needs the accepted project result, review
of applicable host and image findings, and the protected publishing path.
[Operator procedure](../SUPPLIED_CANDIDATE_OPERATOR.md) ·
[Upstream libseccomp fixes](https://github.com/seccomp/libseccomp/releases/tag/v2.6.2)
