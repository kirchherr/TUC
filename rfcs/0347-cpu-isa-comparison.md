# RFC 0347 — Compare one fixed C11 workload across CPU instruction sets

**Proposed.** The reference and two [source plans](../docs/CPU_ISA_COMPARISON.md)
can be checked offline. Both new physical observations, the target-specific
build review and authorization are open.
This proposal grants no permission to build or execute native artifacts.

## Experiment

Can two native Linux CPU targets preserve both the projection and terminal
FP32 bits for the same fixed Source Intent and transfer boundaries?
Use x86-64 as the control and little-endian AArch64 as the candidate.
Changing the instruction set while keeping C11 and the public inputs fixed
isolates the question better than changing both language and workload.

Reuse the exact [Source Intent](../docker/c11-observation/compiler_emitted_source_intent.v0.json)
and [public vector](../docker/c11-observation/compiler_emitted_workload.v0.json)
from [RFC 0303](0303-bounded-compiler-target-equivalence-proof.md). These
are a 4 by 8 matrix, an 8 by 2 matrix, a 4 by 2 projection and an explicit
ReLU. The [earlier observation](../tests/golden/proofs/bounded_compiler_emitted_c11_observation_report.json)
establishes a historical x86-64 reference. Its worker used a terminal
tolerance and reported no projection digest. It cannot fill either new
observation slot.

## Check the reference offline

From a trusted checkout with the development dependencies installed, run

```bash
python -m examples.cpu_isa_reference --check
```

The [reference calculation](../examples/cpu_isa_reference.py) invokes the
existing source and C11 observation validators, including fresh emission
checks. For these fixed inputs it computes all 64 products and partial sums
as exact fractions and checks each for exact binary32 representation.
Row-major little-endian binary32 words, including positive zero after
ReLU, form two separate buffers. Four negative intermediate values become
zero. Comparing the projection as well as the terminal result detects
errors masked by ReLU.

The [reference file](../tests/golden/proofs/cpu_isa_reference.json)
retains SHA-256 values for both buffers. It contains expected data only.
The command neither compiles C nor runs a worker. It accepts no input
path, target override or execution switch. A successful check leaves M4 open.

The [source preparation](../examples/cpu_isa_plans.py) keeps the shared
functions fixed and binds each target to its own builder manifest and
compiler guards. The [new worker](../docker/cpu-isa/worker.c) compares
both complete buffers with the reference before reporting success.
The [transcript checks](../examples/cpu_isa_transcript.py) cover exact
metadata bytes using synthetic examples. Actual host and image provenance
must come from separately reviewed records.

## Required physical evidence

1. **Review the build.** Record the exact source revision, target-specific
   emission plans, harness and toolchain digests, pinned builder images,
   static binaries and runtime image identities. Keep target details out
   of the shared Source Intent. Require the exact generated C11 function
   bytes on both sides. Changing the source or vector restarts review.
2. **Verify the ISA.** The [existing harness](../docker/c11-observation/bounded_compiler_emitted_c11_observation.c)
   embeds the string `x86_64`. A new reviewed harness must report the
   actual compiler target. Cross-check this against the static ELF machine,
   image platform and independently recorded native runner information.
   Require attributable control of the physical hosts and a check for
   emulation. A label, cross-build, emulator or unverified host cannot
   supply physical evidence.
3. **Review authority.** Bind separate authorization to the exact source,
   images, runner classes and commands before any target run. Preserve
   the [C11 isolation requirements](../docs/BOUNDED_COMPILER_EMITTED_C11_THREAT_MODEL.md)
   on each platform. Require a zero-call preflight. Use an unprivileged,
   read-only static worker without network, devices, host mounts or a
   runtime compiler. Review effective limits and filters for each ISA.
4. **Compare results.** Require exactly one projection call and one ReLU
   call on each host. Bind both expected buffer digests to the exact
   comparison bytes. Require both direct byte comparisons in each run
   and compare the two observations. Reject non-finite results, changed
   order, mismatched provenance or a fallback. Retain the report, operator,
   job, reviewed inputs and image bindings for both runs.
5. **Account for data movement.** The data buffers occupy 256 bytes.
   Require observed input copies of 128 and 64 bytes into host buffers,
   a 32-byte projection consumed by ReLU on the same host, and a 32-byte
   terminal buffer checked locally. Record the copy sites, byte counts
   and residency separately from the numerical checks. The logical sizes
   do not measure memory traffic. No host-to-device transfer is required.

The hardware operator and compiler/runtime reviewer must assess both runs
before a separate evidence decision can close M4. A pass would apply only
to this program, vector and pair of native configurations. It would confer
no general backend admission, cross-vendor accelerator support, performance
claim or M6 acceptance.
