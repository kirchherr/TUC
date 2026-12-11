# Research worker security refresh, December 9, 2026

The [worker built from merged main `1ce21db`](https://github.com/kirchherr/TUC/actions/runs/48315154355/job/148342459474)
installed the six previously reviewed Debian updates, passed the isolated
source request, and produced a matching OCI archive and SBOM. The archive had
SHA-256 `9a543e9415aefe0ff43bfbe10bd9c498fb79a4a521e585c042ad0b584f80612a`.

A scan of that archive with the Trivy database updated December 9 at 13:20 UTC
found 40 advisory and package matches with Debian fixes. The 40 matches cover
ten binary packages from two Debian advisories.

| Advisory | Fixed Bookworm version | Worker packages |
| --- | --- | --- |
| [DLA-4975-1](https://security-tracker.debian.org/tracker/DLA-4975-1) | `2.36-9+deb12u15` | `libc6`, `libc-bin` |
| [DLA-4976-1](https://security-tracker.debian.org/tracker/DLA-4976-1) | `2.38.1-5+deb12u4` | `bsdutils`, `libblkid1`, `libmount1`, `libsmartcols1`, `libuuid1`, `mount`, `util-linux`, `util-linux-extra` |

The signed index records the `1:` package epoch for `bsdutils`. The Bookworm
security archive signature validates the December 9 `InRelease`, which
binds the size and SHA-256 of the amd64 index. All sixteen package files in the
[lock](../../docker/research-source-worker/security-packages.json) matched the
signed index, including the six packages reviewed on December 7.
[Debian archive keys](https://ftp-master.debian.org/keys.html)

The worker installs the libc packages and the util-linux libraries before the
corresponding utilities. Docker checks each archive digest and mounts the
archives read-only for the offline install. The image job compares the installed
versions against the lock. The new image needs a scan and review of its remaining
findings before the protected candidate can be selected. The copy-only converter
has its own base-image assessment. M1 includes the operator's host filter
assessment and independent execution.
