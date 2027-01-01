# One ARM64 observation for RFC 0347

The [M4 review](evidence/CPU_ISA_0347.md) records the successful preflight
and computation on the corrected collector. Use the retained outputs for
offline review. The previous approvals are spent.

The [manual workflow](../.github/workflows/cpu-isa-arm-observe.yml) is specific
to [one build job](https://github.com/kirchherr/TUC/actions/runs/52914728973/job/163820365298)
on [the reviewed source](https://github.com/kirchherr/TUC/commit/ffe057b102159136c58abb83ba74304bcdb55093).
It compares the fixed 4 × 8 by 8 × 2 projection and ReLU to the references
in the worker. It cannot build, publish an image or accept a replacement
program. The [build procedure](CPU_ISA_ARM_BUILD.md) remains separate.

## Review before starting

1. Check the original job, operator, toolchain, source, image review,
   current runner software and the authorization for this exact host class.
   The [GitHub-hosted runner specification](https://docs.github.com/en/actions/reference/runners/github-hosted-runners)
   lists `ubuntu-24.04-arm` as Linux arm64. Verify the provider and physical
   attribution independently of the [Linux signals](CPU_ISA_HOSTS.md).
   Reject evidence of emulation, changed inputs or unknown provenance.
2. Check that [artifact 18309197619](https://github.com/kirchherr/TUC/actions/runs/52914728973/artifacts/18309197619)
   is available and its ZIP has 288155 bytes and SHA-256
   `640e5e69c36abc0e60f60e6c1d7fd5092c3676bd9d0a90950fc56f035c8a3bb9`.
   The original three-day retention ends on 2027-01-03 at 06:18:33 UTC.
   After expiry stop here. Substitution, rebuilding or sharing another
   executable requires fresh review and authority.
3. Review the exact protected main commit containing the workflow and
   the two fixed commands `/worker --preflight` and `/worker --execute`.
   Obtain permission for the preflight and its public receipt before
   starting. Keep the operator ready to review it within 15 minutes.
   Check for a prior attempt before dispatch. Never retry a missing response
   without reconciling the recorded intent and actual job state.

## First dispatch

The owner selects `preflight`, the full reviewed main SHA as `reviewed_commit`
and the ZIP SHA-256 above as `proof`. Only first attempts by the owner on
protected main qualify. The [reader](../scripts/cpu_isa_arm_gate.py) has
read-only access to the build record and archive. It sends its token only
to the GitHub API. The signed storage request uses a fresh connection.

The [collector](../scripts/observe_cpu_isa_arm.py) checks the ZIP before
parsing, verifies the three original file hashes and regenerates the source
context. It repeats [static validation](CPU_ISA_COMPARISON.md) and creates a
fresh untagged Docker archive with the exact config and layer. It loads it
once into the VM's local Docker daemon and addresses it by immutable image
ID. No registry pull, raw archive extraction or guest compiler is needed.

Both processes have a 20 second deadline, a 512 byte stdout cap and zero
allowed stderr. Before and after each start, inspect the user, command,
network, mounts, capabilities, seccomp, private IPC, resource limits and
exit state. The [comparison procedure](CPU_ISA_COMPARISON.md) specifies
the requirements. Each process runs in its own disposable container.
The first container is removed before the workflow waits for a decision.

### Docker inspection on the hosted ARM VM

The [first attempt](https://github.com/kirchherr/TUC/actions/runs/53112941973/job/164470721551)
ended without a receipt. The log does not establish whether the preflight
process started. No confirmation or computation took place. Keep that
attempt separate from any later authorized observation.

A [text-only fixture](https://github.com/kirchherr/TUC/actions/runs/53113291733/job/164471813328)
checked creation. A [second fixture](https://github.com/kirchherr/TUC/actions/runs/53113630596/job/164472835489)
ran Ubuntu's `true` on the same runner image with the worker limits.
The only change to the inspected configuration was `HostConfig.OomKillDisable`
from `false` to `null`. The original exact comparison rejects this transition.
Neither fixture used the TUC worker.

Moby 28.0.4 [defaults the flag to false](https://github.com/moby/moby/blob/v28.0.4/daemon/daemon_unix.go#L349-L352).
It [rechecks the configuration at start](https://github.com/moby/moby/blob/v28.0.4/daemon/start.go#L56-L60)
and [clears the pointer](https://github.com/moby/moby/blob/v28.0.4/daemon/daemon_unix.go#L439-L446)
when the host cannot disable the OOM killer. Require explicit `false` before
start and either `false` or explicit `null` after exit. Preserve both values
in `oom_kill_disable`. Reject missing fields, numeric lookalikes, any other
configuration drift, a changed memory limit or an OOM kill.

The collector logs a fixed marker before requesting a start and another
after capture. A rejection includes its collector line number. No raw
exception, inspection output or rejected process data is logged. A start
request alone cannot establish successful execution.

## Separate confirmation on the same VM

Review the running job and download its one-day artifact
`arm64-preflight-<run_id>`. The public file `preflight.json` contains bounded
host signals, a run-specific hash of the boot ID, the source and image
bindings, effective controls and the exact preflight line. Workflow logs
also contain the observations. No worker files are uploaded by this workflow.

Verify the artifact digest, then the **unmodified file including its final
LF**. Compare its run, source, VM image, CPU, binary format handlers,
daemon, image, plan and controls to the approved values. Require zero
copies, zero calls, no result, a successful process guard, exit zero,
empty stderr and removal of the container. Stop on any discrepancy.

Only after successful review and authority for the computation, dispatch
the same workflow on the same revision with `authorize` and the SHA-256
of **preflight.json** as `proof`. This second dispatch records a decision
and runs no worker. The waiting ARM job checks the exact receipt hash,
later run, actor, revision, attempt and successful confirmation job. A
skipped confirmation job cannot qualify. Timeout ends the observation.

The original ARM job then checks the unchanged host and image, repeats
the preflight receipt validation and runs one computation. Preserve its
bounded result from the log with both run IDs and the preflight receipt.
Use [the transcript checker](../examples/cpu_isa_transcript.py) to compare
both platforms. Review the copy sites, byte counts and buffer residency.
The [RFC](../rfcs/0347-cpu-isa-comparison.md) requires a separate physical,
operator and compiler review. This workflow grants no general admission
or performance claim.

The [offline tests](../tests/test_cpu_isa_arm_observe.py) use inert fixtures.

```bash
python -m pytest -q tests/test_cpu_isa_*.py
```
