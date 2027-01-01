# M4 decision for the x86-64 and AArch64 comparison

**Accept this pair under [RFC 0347](../../rfcs/0347-cpu-isa-comparison.md) on
the protected merge of this review.** On each native Linux target, one
4 × 8 by 8 × 2 FP32 matrix multiplication and one ReLU matched the reference
byte for byte. Checking the intermediate result matters because ReLU maps
four negative values to zero. A wrong projection could otherwise pass.

The project owner `kirchherr` authorized the operations. The project used
Codex for collection, hardware review and compiler review. The evidence
covers this fixed C11 program, public input and two configurations.
Independent reproduction, general ARM64 runtime support, accelerator
portability, performance and organizational acceptance remain outside
the claim. TUC 0.2.0 still admits only the released Linux x86-64 CPU path.

## Replay the evidence offline

With the development dependencies installed, run from the repository root

```bash
python -m examples.cpu_isa_reference --check
python -m examples.cpu_isa_plans --check
python -m pytest -q tests/test_cpu_isa_evidence.py
```

The [test](../../tests/test_cpu_isa_evidence.py) verifies the four
[original stdout lines](cpu-isa-0347.jsonl) in order, including their LF
terminators. The 928-byte file has SHA-256
`cd54b142220f22ed59db215b627dc013adf01e9ef14f486d9d2ec30db5284fbf`.
All four processes exited 0 with empty stderr. The replay uses these recorded
statuses and the [transcript checker](../../examples/cpu_isa_transcript.py).
It needs no Docker engine, live artifact or worker start. It checks the
bytes and plans. Attribution rests on the separate reviews below.

| Line | Target and operation | Process start in UTC | Bytes | SHA-256 including LF |
| --- | --- | --- | ---: | --- |
| 1 | x86-64 preflight | 2026-12-30 16:57:49 | 232 | `adb7512e350b9cff8bcac1e6db52539f80a605139dcb81b2476e90c892c53208` |
| 2 | x86-64 computation | 2026-12-31 06:17:44 | 231 | `1087f0a791f9d1fd9c97da624a74afc6ee00ed694fb4d80c2401f10381eb7ec3` |
| 3 | AArch64 preflight | 2027-01-01 09:36:41 | 233 | `3ac300039c22bd13306923609e1ba20b96a3c6129f84a4a9162bc7af2fd4fcb2` |
| 4 | AArch64 computation | 2027-01-01 09:38:11 | 232 | `510d3c176b451a8910329a8a8a69f3263ba18027bfe60e7ee5b631cecfe3167c` |

## Hardware and operator review

**x86-64 control accepted.** The maintainer's Intel Xeon workstation ran
Linux under WSL2 with Docker Desktop 4.85.0 and Engine 29.6.2. The physical
CPU, Linux machine, interpreter and worker ELF machine 62, local amd64 daemon
and image agreed. No visible binary format handler matched the x86-64 ELF.
The operator checked the host again before the separately authorized
computation. Both local jobs used the same immutable image below. Lines 1
and 2 identify their outputs. The historical RFC 0303 run supplied neither
line.

**AArch64 candidate accepted.** The [observation job](https://github.com/kirchherr/TUC/actions/runs/53120224860/job/164493576461)
used GitHub's [Arm hardware](https://github.blog/news-insights/product-news/arm64-on-github-actions-powering-faster-more-efficient-build-systems/)
on a [hosted Ubuntu 24.04 ARM64 VM](https://docs.github.com/en/actions/reference/runners/github-hosted-runners).
The job reported runner image `20261213.212.1`, Linux AArch64, ELF machine
183 for the interpreter and worker, an arm64 Docker daemon and no matching
binary format handler. The visible implementer and part (`0x41`, `0xd49`)
match [Arm Neoverse N2 in Linux](https://github.com/torvalds/linux/blob/v6.12/arch/arm64/include/asm/cputype.h#L49-L81).
These checks support a native guest on the provider's arm64 hardware.
They provide no independent attestation of the underlying hypervisor.

An [earlier attempt](https://github.com/kirchherr/TUC/actions/runs/53112941973/job/164470721551)
produced no receipt and skipped computation. The [Docker review](../CPU_ISA_ARM_OBSERVATION.md#docker-inspection-on-the-hosted-arm-vm)
explains the configuration change reproduced separately. The owner
authorized a fresh observation on the [corrected protected revision](https://github.com/kirchherr/TUC/commit/fc160978de934da4bde02b2c14141e48660fc7fe).

1. The first container exited and was removed before the
   [one-day receipt](https://github.com/kirchherr/TUC/actions/runs/53120224860/artifacts/18393966915)
   was shared. Both preflights in the table made zero copies and zero
   generated calls. Neither reported numerical results.
2. The operator verified the ARM ZIP and the complete `preflight.json`,
   checked the host, image and controls, then confirmed the file digest.
   The [confirmation job](https://github.com/kirchherr/TUC/actions/runs/53120395884/job/164494104115)
   completed at 09:38:07 UTC. It started no worker.
3. The original observation job rechecked the boot commitment, VM software,
   plan, image and preflight before starting a separate container on that VM.
   Both dispatches were first attempts by `kirchherr` on the same commit.
   The receipt in the log matched the uploaded file exactly.

| ARM evidence | SHA-256 |
| --- | --- |
| One-day ZIP, 1382 bytes, expires 2027-01-02 09:36:42 UTC | `19ef260c4291c3f0f099dcd115febdac730d7cf3fab23693bc040e124a0ed11b` |
| Confirmed preflight JSON including LF | `c5cde38e0b675203bcd1c304517bb6af23159e7834e1cab653696d0d6fbca254` |
| Computation JSON including LF | `6dc229cd6fe9dbbd1485648320b9c1c22ccbe21044fa27ea10f8c55ff0d25bc7` |

All four processes passed the UID and GID 10001, capability, no-new-privileges
and seccomp checks. The operator checked the read-only scratch containers
before and after each run. Each used the built-in seccomp profile, private
IPC, one CPU, eight PIDs, 128 MiB memory, the same combined memory and swap
limit, 4 MiB shared memory, no network, no host mounts and no device requests.
The collectors required completion within 20 seconds and at most 512 bytes
of stdout. On ARM, Docker 28.0.4 with runc 1.5.3 reported
`OomKillDisable` as `false` at creation and `null` after exit for both
containers. There were no OOM kills or restarts. All containers were removed.

## Build and compiler review

The [x86-64 build source](https://github.com/kirchherr/TUC/commit/fd73416daf1b32b6bc2d10002bcedea0573ae829)
and [AArch64 build source](https://github.com/kirchherr/TUC/commit/ffe057b102159136c58abb83ba74304bcdb55093)
use identical generated C11 functions, headers, worker and vector.
The [two plans](../../tests/golden/proofs/cpu_isa_plans.json) record the
source hashes, GCC 14.3.0 platform manifests and target-specific bindings.
The [review procedure](../CPU_ISA_COMPARISON.md) describes the flags.
The x86-64 build ran locally. The [ARM build](https://github.com/kirchherr/TUC/actions/runs/52914728973/job/163820365298)
produced [artifact 18309197619](https://github.com/kirchherr/TUC/actions/runs/52914728973/artifacts/18309197619),
a 288155-byte ZIP with SHA-256
`640e5e69c36abc0e60f60e6c1d7fd5092c3676bd9d0a90950fc56f035c8a3bb9`. The observation job
checked this exact artifact and loaded the reviewed config and layer.

| Binding | x86-64 | AArch64 |
| --- | --- | --- |
| Plan | `sha256:781fec1ffe74eab719b5dc044cee0d999374308a8fc8bc5bc02265486eb3cb2a` | `sha256:d2402d757caca7a53a584ebb25e9ae1f60171eb5a1d054a9a575a568e0afb961` |
| Build context SHA-256 | `a476c3b0b9cc146f5b1ea6d21ca94586a6ceb19ddcfc8aca3be40393c97088a2` | `e6be91070ade7540317b4074506fa5ca5e3987570f282231495254954ce4710b` |
| Image config | `sha256:09df1a00ff133032cd29d5a4a87308b64b9a9aeea4cc7eddb28c67da02106556` | `sha256:4c10777900e9e1947d0fbc83b3a4402247739f3d9f52e7468d35638ab7aa0b0a` |
| Static worker bytes | 706904 | 599880 |
| Worker SHA-256 | `bbfeeb1c4fd4a4e28869cf8ae1bb957dd0eb03013d6c1b0382a83fd01e37e3a0` | `adfe5a2b0b4356d106cb9f00cacaff30be9be31f5dd8e8f5796a5a5fd2f5cb07` |

The review checked each image descriptor, layer and binary. The two static
little-endian ELF files contained the same read-only inputs and expected
buffers. The [reference calculation](../../examples/cpu_isa_reference.py)
checks exact binary32 representability of all 64 products and partial sums.
The [worker](../../docker/cpu-isa/worker.c#L76-L100) fills both output buffers
with sentinels. It compares all 32 projection bytes before ReLU and all 32
terminal bytes before reporting success. These hashes identify the reference
bytes used in the direct comparisons.

| Reference buffer | SHA-256 |
| --- | --- |
| Projection | `4cdbc9db510c8358b74eac64f9e886eb0141dc2acc0c2bc11aea66e5b7a7c7b7` |
| ReLU | `ca8a88b5b1b9592c4b60a8111c0d2cc91ca0130c7315db13f587177c518aa0ef` |

**Compiler and transfer evidence accepted.** The disassembly of each
identified binary agreed with the two calls and successful checks in its
computation line. The input copies at worker lines 84–85 moved 128 and
64 bytes into host buffers. Each ReLU consumed the same 32-byte projection
that MatMul had produced in that process. The terminal 32 bytes stayed
on the host for comparison.

| Instruction sites | x86-64 | AArch64 |
| --- | --- | --- |
| Input copies | `0x40176f`, `0x401784` | `0x4007d0` through `0x400808` |
| Projection call and comparison | `0x4017dc`, `0x4017f0` | `0x400848`, `0x400858` |
| ReLU call and comparison | `0x401803`, `0x401817` | `0x400868`, `0x400878` |

The four logical buffers occupy 256 bytes. Neither run needed an
accelerator transfer. This experiment measured no memory traffic or
performance. New executions require their own authorization.
