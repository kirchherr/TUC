# Host and image review for TUC 0.2.0

16 December 2026 · [M1 validation](PROJECT_REPRODUCTION_9FB35EF.md) ·
[Release procedure](../release/README.md)

## Decision proposed for Codeowner review

Use the original wheel and source distribution from
[protected build 48736079581](https://github.com/kirchherr/TUC/actions/runs/48736079581)
for the bounded CPU model scope. Limit the host finding to the new project
run below. Retain the original worker archive as signed evidence only.
Exclude both the worker image and untrusted source conversion from the
deployment recommendation. A different host needs its own assessment.

The [release procedure review](https://github.com/kirchherr/TUC/pull/152)
merged as `6ddcbca` with the reviewed tree. It left the host question open.
This proposed disposition covers the new evidence only. The release owner
still needs to verify the PyPI binding, review activation, run the protected
dry run and authorize publication. The release pin keeps acceptance unset.

## What ran on Linux

The [first attempt](https://github.com/kirchherr/TUC/actions/runs/49741173118/job/153229965732)
stopped before the model tests. Both Docker and runc reported libseccomp
2.5.5 after installation of the pinned 2.6.2 library. The
[runc version accessor](https://github.com/opencontainers/runc/blob/v1.5.3/libcontainer/seccomp/seccomp_linux.go#L327)
uses [libseccomp-golang v0.12.0](https://github.com/opencontainers/runc/blob/v1.5.3/go.mod#L20).
That [accessor](https://github.com/seccomp/libseccomp-golang/blob/v0.12.0/seccomp.go#L433-L437)
reports the lower of the compile-time and run-time versions.

The [successful repeat](https://github.com/kirchherr/TUC/actions/runs/49741476923/job/153230946359)
used a fresh GitHub-hosted Ubuntu 24.04 x86-64 runner, CPython 3.12.16,
Docker 28.0.4, cgroup v2 and the built-in seccomp profile. The
[temporary workflow](https://github.com/kirchherr/TUC/blob/a572316b19ce4ec0ad2e5d89981eec847321257e/.github/workflows/rehearse-patched-host.yml)
verified the [Debian amd64 package](https://packages.debian.org/sid/amd64/libseccomp2/download)
and its library by SHA-256 before installing it on that disposable runner.
It restarted containerd and Docker. Mixing a Debian package into that test
VM is specific to this experiment. Use supplier-supported updates for
other hosts.

The [host check](https://github.com/kirchherr/TUC/blob/a572316b19ce4ec0ad2e5d89981eec847321257e/scripts/check_rehearsal_host.py)
recorded identical observations before and after the exercise.
The default runtime, version and commit reported by Docker agreed with the
pinned runc 1.5.3 executable from the [transfer run](../release/hosted-rehearsal.json).
The loader initialized the expected library for the runc version probe.
Its path, SHA-256 and library API all matched [2.6.2](https://github.com/seccomp/libseccomp/releases/tag/v2.6.2),
which includes the [reviewed fixes](../release/SECURITY-REVIEW.md).
The recorded 2.5.5 ceiling remains visible in the [host log](host-recheck-9fb35ef/host-log.json).

This establishes the installed patch and the runtime probe on the tested
host. It does not trace every invocation or certify the effective filter,
the earlier M1 host, Docker Desktop or a future operator's host.
No external operator participated. The recorded acceptance flags remain false.

The supplied wheel passed all three consumer audits and 133 focused tests.
All 36 artifact members were checked against M1. The twelve native records,
offline audit, signed verification outputs and delivery record matched byte
for byte. The host record, checksum list and four timestamp-dependent pilot
outputs changed. The [synthetic pilot](host-recheck-9fb35ef/observations/pilot-summary.json)
recovered the original scores after a calibration change. It also rejected
incomplete input and overwriting a result. No customer measurements were used.

## What would be published

The [archive inventory and scan comparison](host-recheck-9fb35ef/images.json)
uses the checksums in the [candidate pin](../release/tuc-0.2.0-pin.json).
The 176 wheel files and 533 source-distribution files contain no worker OCI
archive, worker Dockerfile, worker package lock or Debian packages. Both
contain the Python converter with its original base-image reference.
The model pilot does not invoke that converter. The newer worker is a
separate build. Substituting it in the candidate would invalidate the
reviewed archive digest and require a new candidate review.

## Image findings and scope

Trivy 0.76.2 scanned both workers using the same December 16 database at
01:11 UTC, with OS and language packages enabled and an empty ignore file.
The counts are package and advisory pairs. They include duplicate advisories
across binary packages.

| Worker archive | Total | Critical | High | Medium | Low | Unknown | With package fix |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| [Candidate on December 15](../release/SECURITY-REVIEW.md) | 345 | 2 | 69 | 140 | 118 | 16 | 0 |
| Same candidate on December 16 | 380 | 2 | 71 | 139 | 118 | 50 | 2 |
| [Updated image on December 16](https://github.com/kirchherr/TUC/actions/runs/49741659218/job/153231537852) | 378 | 2 | 71 | 139 | 118 | 48 | 0 |

- [DLA-4990-1](https://security-tracker.debian.org/tracker/DLA-4990-1)
  supplied the two new fixes. The updated recipe installs `login` and
  `passwd` at `1:4.13.1+dfsg1-0+deb12u1` before creating the fixed worker
  account. Both [Debian security archive keys](https://ftp-master.debian.org/keys.html)
  for Bookworm and Bullseye authenticated the same signed index.
  The package sizes and hashes matched all eighteen
  [locked inputs](../../docker/research-source-worker/security-packages.json).
  The updated job verified the installed versions and accepted the fixed
  source request. It had no permission to publish.
- The two additional high rows cover the
  [SQLite shell](https://security-tracker.debian.org/tracker/CVE-2026-119586)
  and a reclassified [dpkg source-package finding](https://security-tracker.debian.org/tracker/CVE-2026-91094).
  The worker runs a fixed Python entry point. It neither invokes the SQLite
  shell nor unpacks Debian source packages. Build inputs are hash-pinned
  binary packages. The other new rows concern Kerberos and Perl packages.
  The [earlier SQLite and MiniZip review](RESEARCH_CANDIDATE_9FB35EF.md)
  still applies to the two critical rows within the fixed scope.
- The pinned copy-only converter base and the current Bookworm tag now differ.
  Both scans reported 437 rows, including 59 with fixes across eighteen
  Debian packages and pip. Changing the tag alone would leave these findings
  open. Do not extend this model review to general container or converter use.
- The December 16 PyPI and GitHub advisory recheck matched the
  [previous 21 locked packages and seven build tools](../release/security-review.json).
  No active match was returned for those exact versions. The separate
  [historical CI warning](https://github.com/advisories/GHSA-xmj3-9gf7-h52w)
  still concerns setuptools 84.0.0. The reviewed candidate uses 84.1.0.

Recheck the deployment host, image findings and package availability before
release. The [offline tests](../../tests/test_release_host_recheck.py)
reconcile the retained evidence. They cannot establish GitHub execution
origin, private account settings or human approval.
