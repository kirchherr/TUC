# Candidate security review, 15 December 2026

[PR #150](https://github.com/kirchherr/TUC/pull/150) merged the candidate
evidence for `9fb35ef`. This refresh keeps the [December 11 reports](../evidence/RESEARCH_CANDIDATE_9FB35EF.md)
intact. The [machine-readable review](security-review.json)
contains the package rows, changes, upstream version checks and report hashes.
This assessment leaves the release decision open. Recheck the findings
before publication.

## What changed

The recheck used Trivy 0.76.2 on the original worker OCI archive with SHA-256
`84dc4d9c0d5efd7e4120503fabfbbd8afe9cb90d584b206ff7ae4b587927cca7`.
The database was updated at 01:13 UTC on December 15. The scan had no
ignore entries and covered OS and language packages.

| Candidate worker | December 11 | December 15 |
| --- | ---: | ---: |
| Package and advisory matches | 341 | 345 |
| Critical | 2 | 2 |
| High | 69 | 69 |
| Medium | 134 | 140 |
| Low | 118 | 118 |
| Unknown severity | 18 | 16 |
| Rows with a reported package fix | 0 | 0 |
| Language package matches | 0 | 0 |

One new glibc advisory accounts for two binary package rows. Two new Perl
advisories account for one row each. Four older rows changed severity from
unknown to medium. These counts describe the database and this image at the
time of the scan. They can change as suppliers publish updates.

- [Debian's glibc assessment](https://security-tracker.debian.org/tracker/CVE-2026-148716)
  concerns DNS resolution. The fixed worker uses the bounded UTF-8/JSON
  protocol. The six reviewed Python modules have no DNS dispatch. The
  converter inherits the isolated runtime's disabled network.
- The [first](https://security-tracker.debian.org/tracker/CVE-2026-151128)
  and [second Perl advisories](https://security-tracker.debian.org/tracker/CVE-2026-151129)
  concern Module::Load. The worker's Python entry point has no Perl module
  loading or helper invocation for input handling.
- The two critical rows still concern [SQLite](https://security-tracker.debian.org/tracker/CVE-2025-7458)
  and [MiniZip](https://security-tracker.debian.org/tracker/CVE-2023-45853).
  The worker offers no SQL execution path. Debian records that the Bookworm
  zlib package excludes the affected MiniZip component.

The assessment covers only this entry point and import set. Changing its
imports, privilege, network, protocol or processing paths requires reassessment.
Review the [fixed converter](https://github.com/kirchherr/TUC/blob/9fb35efc442d75cb0df73beb5025ee89258df978/src/tuc/runtime/bounded_cpu_source.py)
and [container arguments](https://github.com/kirchherr/TUC/blob/9fb35efc442d75cb0df73beb5025ee89258df978/src/tuc/runtime/bounded_c11_application.py).

## Execution host

The [M1 execution record](../evidence/project-reproduction-9fb35ef/project-host.json)
and [M2 transfer record](hosted-rehearsal.json) both show runc 1.5.3,
libseccomp 2.5.5 and Ubuntu package `2.5.5-1ubuntu3.1`. The two jobs ran on
different kernels. Only M1 exercised the installed native model. On the
transfer runner, the inspected runc binary depends on `libseccomp.so.2`.
That observation does not identify the exact binary used by the M1 daemon
or establish the effective filter rules.

The reported upstream version falls within the ranges in
[GHSA-35x7-vh54-jvqf](https://github.com/seccomp/libseccomp/security/advisories/GHSA-35x7-vh54-jvqf),
[GHSA-qxh5-4cq9-6mjx](https://github.com/seccomp/libseccomp/security/advisories/GHSA-qxh5-4cq9-6mjx)
and [GHSA-q75f-27j4-2h7j](https://github.com/seccomp/libseccomp/security/advisories/GHSA-q75f-27j4-2h7j).
[GHSA-84vx-jqqr-h4f2](https://github.com/seccomp/libseccomp/security/advisories/GHSA-84vx-jqqr-h4f2)
covers 2.6.0 and 2.6.1 only. The
[fixed runtime arguments](https://github.com/kirchherr/TUC/blob/9fb35efc442d75cb0df73beb5025ee89258df978/src/tuc/runtime/bounded_c11_application.py#L482-L490)
give the model no choice of filter profile. Neither the successful numerical
results nor a version string establishes which vendor fixes are present.

Keep `host_filter_patch_accepted` false. Before accepting a host, document
the actual runtime, its library and evidence of the [upstream fixes](https://github.com/seccomp/libseccomp/releases/tag/v2.6.2)
or the vendor's equivalent backports. Repeat the bounded execution checks
on the assessed host if it differs from M1. Record the disposition of
these findings in the separate release review.

## Other inputs

The installed source converter builds from a distinct copy-only base. Both
the pinned Linux amd64 image `0f086103` and the official Python Bookworm tag
resolved on December 15 to the same respective digests as on December 11.
Each scan lists 402 matches, including 57 with a fix available. Of those,
51 affect sixteen Debian packages and six affect pip. The original scope review
covers the restricted converter entry point. These fixes remain relevant to
general use of the base images. The pilot runs a fixed model batch and does
not need source conversion.

All 21 locked candidate packages matched PyPI file hashes. The PyPI records
and public GitHub advisories returned no active matches for those versions or
the seven checked build tools on December 15. Historical CI still pins
setuptools 84.0.0. The open low-severity warning previously identified for it
covers legacy Windows wheel installation. The candidate lock uses 84.1.0.
[Setuptools advisory](https://github.com/advisories/GHSA-xmj3-9gf7-h52w)

The local pilot helper uses the [pip 26.3.1 wheel](https://pypi.org/project/pip/26.3.1/#files)
to install the two pinned input wheels without a package index. The official
[GitHub CLI 2.106.1 archive](https://github.com/cli/cli/releases/tag/v2.106.1)
is checked separately from the executable. Offline replay uses the trust roots
recorded in December. Before any release, reassess current advisories, trust
material, the actual execution host, the publisher binding and approvals.
