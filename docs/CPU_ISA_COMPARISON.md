# CPU comparison review for RFC 0347

The [offline reference](../examples/cpu_isa_reference.py) and the
[review plans](../examples/cpu_isa_plans.py) cover one fixed Matmul and
ReLU program. Use a trusted checkout with the development dependencies.
These commands regenerate the original functions, validate the fixed
inputs and check the new plans without invoking a compiler or container.

```bash
python -m examples.cpu_isa_reference --check
python -m examples.cpu_isa_plans --check
python -m pytest -q tests/test_cpu_isa_reference.py tests/test_cpu_isa_plans.py tests/test_cpu_isa_image.py
```

[RFC 0347](../rfcs/0347-cpu-isa-comparison.md) requires separate review and
authorization for each native configuration. The [M4 decision](evidence/CPU_ISA_0347.md)
records the two observed configurations and explains how to replay the
four process outputs offline. The original approvals are spent.

## Inspect the sources

The [plan record](../tests/golden/proofs/cpu_isa_plans.json) contains two
targets. Both bind the [original emitted C11 functions](../docker/c11-observation/generated_compiler_emitted_c11_functions.c),
declarations, vector header and [worker](../docker/cpu-isa/worker.c).
The historical x86-64 report, its original plan and the TUC runtime stay
unchanged. The reference binds the original intent and workload digests.

| Target | Platform | GCC options specific to the target |
| --- | --- | --- |
| x86-64 | `linux/amd64` | `-march=x86-64 -fcf-protection=full` |
| AArch64 | `linux/arm64` | `-march=armv8-a -mbranch-protection=standard` |

For each target, `reviewed_contexts()` returns an in-memory mapping of
eight fixed names to bytes after validating the entire plan record.
It accepts no paths or flags. The two contexts share four files. The
review header fixes the target and the projection reference bytes. The
recipe fixes the platform, GCC 14.3.0 image by manifest digest, static
link flags and ELF checks. The plan ID covers these six file hashes,
target details, builder identity and reference digest. A separate header
carries that ID into the worker. The checksum list covers all six build
inputs consumed by GCC. Verify the whole context externally before use.
The build's internal checksum list cannot authenticate a substituted
recipe or a changed list.

Review the platform manifests against the recorded OCI index. Check the
toolchain and its advisories again before authorizing a build. A change to
the compiler, image, flags, source or vector requires fresh plans and review.
A matching manifest digest identifies the selected image. It supplies no
evidence of an actual compilation or of the physical machine.

## What the two processes check

Both modes require real and effective UID and GID 10001, zero effective,
permitted and inheritable capabilities, no new privileges and an active
seccomp filter. The operator must also inspect the actual filter and
container settings. The preflight makes zero copies and zero generated
function calls. An invalid invocation or guard failure produces no success
record. The operator must verify the preflight before authorizing the
execution step on the same host and immutable image.

The execution path copies the two fixed arrays into host memory and
checks the copied bytes. It fills both output arrays with a sentinel
before the calls. The worker compares all 32 projection bytes directly
against the generated reference before calling ReLU. It then compares
all 32 output bytes against the fixed vector header. This detects a
missing zero store, a sign change on zero, or a negative projection error
hidden by ReLU. The Python review derives the expected buffer hashes from
the exact values and tests both C representations. These hashes identify
the expected bytes. The worker reports the results of direct byte comparisons
and emits neither tensor values nor purported measurements of memory traffic.

The [transcript checker](../examples/cpu_isa_transcript.py) matches a
preflight and execution capture for each target against the two local
plan IDs. The only valid output is the exact one-line ASCII record with
LF, exit code zero and empty standard error. Each collector must bound
output during capture, stop on a bad preflight and preserve the original
process results. The [tests](../tests/test_cpu_isa_plans.py) use synthetic
records. A fabricated matching message can pass the consistency check.
The checker cannot establish that a process ran, identify its hardware,
measure transfers or authorize another operation.

## Inspect an image without running the binary

The [static image check](../examples/cpu_isa_image.py) is an offline
review step for output from an authorized build. Call
`inspect_worker_image` with the exact target CPU, raw OCI config bytes,
the one uncompressed layer, the config digest from the descriptor
and the final worker SHA-256 from the separate build record. Check
the recorded job and source provenance independently. Reject inputs
over 64 KiB for the config or 8 MiB for the uncompressed layer during
collection. The helper accepts bytes in memory and performs no archive
extraction, decompression or execution.

The review recomputes the [OCI layer DiffID](https://github.com/opencontainers/image-spec/blob/main/config.md#layer-diffid)
and accepts only the proposed scratch layout, one root-owned regular file
named `worker` with mode 0555 and no other entries. It checks the
unprivileged user, default preflight, platform and worker identity.
The [ELF segment checks](https://gabi.xinuos.com/elf/07-pheader.html)
require a matching little-endian ELF64 executable with a file-backed
executable entry point, a non-executable stack and a RELRO segment.
The checker rejects interpreter and dynamic segments, overlapping load
ranges and writable executable loads.

The [test corpus](../tests/test_cpu_isa_image.py) uses synthetic headers.
The review checks layout and agreement with supplied identities. It cannot
prove that a program is safe, that the reviewed source produced the
program or that the host executes it natively. Preserve the separate
authorization and provenance checks. An unexpected image format requires
review before any change to the checker.

## Review requirements for each new comparison

Use the [Linux host survey](CPU_ISA_HOSTS.md) to screen candidates
before committing to a build. Repeat the checks on the actual hosts.

1. Obtain a reviewed source revision and hashes of the exported contexts.
   Check the builder manifests, compile and link settings, native machine
   provenance, isolation policy and exact invocations before a build.
   An architecture label or a successful cross-build cannot establish
   native execution. Reject emulation and unknown host provenance.
2. After an authorized build, inspect the static ELF, platform, binary
   digest, layer contents, image identity, entrypoint, user and default
   preflight independently. Bind those results to the build job. Review
   the exact runtime image and execution request before a native run.
3. Preserve the [C11 isolation boundary](BOUNDED_COMPILER_EMITTED_C11_THREAT_MODEL.md).
   Use an unprivileged read-only worker with no network, host mounts,
   devices, capabilities or compiler. Verify private IPC, no new privileges,
   architecture-appropriate seccomp, one CPU, eight PIDs, 128 MiB memory,
   4 MiB shared memory and a 20 second deadline. Bound each stdout to
   512 bytes and reject any stderr. Record effective controls outside the worker.
4. Bind capture order, the two copy sites and byte counts, intermediate
   residency and terminal check to each job. Collect operator and reviewer
   decisions separately. Only a source-bound review with physical and
   transfer evidence can close M4. M5 and M6 remain separate.
