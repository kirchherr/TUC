# ARM64 build review for the CPU comparison

The [manual workflow](../.github/workflows/cpu-isa-arm-build.yml) proposes
one build on a GitHub-hosted AArch64 candidate for
[RFC 0347](../rfcs/0347-cpu-isa-comparison.md). It never starts the
worker. The GitHub host survey [on the source revision of #161](https://github.com/kirchherr/TUC/actions/runs/52697355819)
found matching Linux, interpreter and local Docker architectures on
[x86-64](https://github.com/kirchherr/TUC/actions/runs/52697355819/job/163088246736)
and [AArch64](https://github.com/kirchherr/TUC/actions/runs/52697355819/job/163088246473).
A subsequent job uses a different VM. The survey alone cannot prove
physical execution or exclude translation by a lower layer.

## Before dispatch

Review and authorize the full main revision, runner, toolchain,
isolation, planned commands and artifact decision separately. Inspect
the then-current runner image, Docker and BuildKit advisories and pinned
actions. Compare the [source plan](../tests/golden/proofs/cpu_isa_plans.json)
with the GCC platform manifest. Abort on changed or unexplained inputs.
The owner must supply the complete approved commit identifier as
`reviewed_commit`. The workflow allows only a first attempt on protected
main with read-only repository access. This check binds the selected
revision. Record the owner's decision separately.

**Image retention is off by default.** With `retain_image` off the
runner discards the binary when the job ends. The job log keeps a
bounded review record. To preserve the exact image for a later review,
obtain explicit approval to share the executable bytes and select
`retain_image` for the reviewed build. On this public repository,
[workflow artifacts are downloadable by signed-in readers](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/download-workflow-artifacts).
The requested retention period is three days. Retention has no effect
on permission to run the image.

## Build and static inspection

1. The job selects `ubuntu-24.04-arm` and uses the local Docker socket.
   It verifies the checkout and rechecks the [host signals](CPU_ISA_HOSTS.md).
   Missing binary format visibility stops source preparation. The
   trusted Python 3.12 environment uses a [separate hashed wheel](../requirements/cpu-isa-arm.txt)
   of the same [NumPy version](https://pypi.org/project/numpy/2.4.4/#files)
   as the existing x86 jobs.
2. The [helper](../scripts/prepare_cpu_isa_arm.py) calls the existing
   source validator and writes a sorted, fixed-metadata USTAR archive.
   Its entire 20,480 bytes must match SHA-256
   `e6be91070ade7540317b4074506fa5ca5e3987570f282231495254954ce4710b`.
   The build receives only this archive. Acquisition of the pinned GCC
   image requires the registry. Build instructions have no network.
3. The review requires the classic Docker image store. The
   [local exporter](https://github.com/moby/moby/blob/6430e49a55babd9b8f4d08e70ecb2b68900770fe/builder/builder-next/exporter/mobyexporter/export.go#L195-L220)
   reports the image ID and configuration digest. The
   [archive exporter](https://github.com/moby/moby/blob/6430e49a55babd9b8f4d08e70ecb2b68900770fe/image/tarexport/save.go#L246-L263)
   produces a separate manifest. The helper requires one manifest and
   one uncompressed layer. It checks metadata, input hashes, build log,
   live engine identity, descriptors, worker hash, plan literal and
   [ELF layout](../examples/cpu_isa_image.py). A different store or
   format needs separate review. Never load the raw export to inspect it.
4. Only the verified config, uncompressed layer and review record
   qualify for optional retention. Compare all three to the original
   job and the build record before considering a future operation.
   They are unsigned. The review record cannot authorize a preflight.

The [tests](../tests/test_cpu_isa_arm_build.py) exercise the source,
host, malformed archive, provenance and output checks with inert
fixtures. Run them with the existing development dependencies.

```bash
python -m pytest -q tests/test_cpu_isa_arm_build.py tests/test_cpu_isa_host_survey.py
```

The [ARM64 observation procedure](CPU_ISA_ARM_OBSERVATION.md) covers the
separate review of one retained build, preflight and conditional computation.
Host attribution and transfer observations follow the
[comparison procedure](CPU_ISA_COMPARISON.md). No admission or performance
conclusion follows from the build.
