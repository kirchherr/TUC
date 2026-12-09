# Research worker security refresh, December 7, 2026

The December 7 scan of the previously proposed `fdfcc19` worker identified
eleven package matches with Debian fixes. The scan used Trivy 0.76.2 and the
database updated at 13:03 UTC. It read the original OCI archive with SHA-256
`3ab4ade87e13549ed16a30427b454a64cbb6cb7b41f3bf3eac37f0f0c52e16d7`.
The raw scan SHA-256 is
`fb277a75b9778523f21867deb926d12eb503749be7244d57b57c0a7e7a9ea9de`.

| Package family | Fixed Bookworm version | Advisory | Matches |
| --- | --- | --- | ---: |
| PAM | `1.5.2-6+deb12u3` | [CVE-2025-6020](https://security-tracker.debian.org/tracker/CVE-2025-6020), [CVE-2024-22365](https://security-tracker.debian.org/tracker/CVE-2024-22365) | 8 |
| Zstandard | `1.5.4+dfsg2-5+deb12u1` | [CVE-2026-124851](https://security-tracker.debian.org/tracker/CVE-2026-124851) | 1 |
| zlib | `1:1.2.13.dfsg-1+deb12u1` | [CVE-2026-85091](https://security-tracker.debian.org/tracker/CVE-2026-85091), [CVE-2026-27171](https://security-tracker.debian.org/tracker/CVE-2026-27171) | 2 |

The official Python Bookworm image published on November 24 still contained
all eleven matches. The Python Trixie image checked the same day retained
available Zstandard, OpenSSL and shadow fixes. Applying the six exact Debian
packages keeps the reviewed CPython and Bookworm runtime profile.

Debian's Bookworm security signing key authenticated the December 7
`InRelease` metadata. The signed SHA-256 and size bound the amd64 package
index, and all six downloaded packages matched that index. The aligned
[package lock](../../docker/research-source-worker/security-packages.json)
records the repository, index, signing key and package identities. The
[Debian key list](https://ftp-master.debian.org/keys.html) identifies the
trusted primary key.

The research Dockerfile uses a scratch stage for the six hash-checked HTTPS
downloads. A temporary read-only mount supplies them to the offline `dpkg`
step. The packaged worker retains the existing source closure and runtime
limits. The SBOM lists the six packages and binds the lock. CI checks the
installed versions and archive absence from the actual image filesystem.

The installed converter retains its copy-only Bookworm recipe. Its scoped
assessment covers this package set separately. The converter reads bounded
plain UTF-8 input without PAM login, zstd/zip intake or user-controlled imports.
The old source, wheel, OCI archive and review in
[#145](https://github.com/kirchherr/TUC/pull/145) are retained engineering
evidence. The next protected candidate requires its own build, image scan,
attestations and supplied-wheel rehearsal before freeze. R7 still requires
the independently controlled operator's host filter assessment for M1.
