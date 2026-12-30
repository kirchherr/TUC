# Selecting hosts for the CPU comparison

Use the [host survey](../scripts/survey_cpu_isa.py) before selecting
hosts for [RFC 0347](../rfcs/0347-cpu-isa-comparison.md). It runs on
Linux with Python 3.11 or later and the standard library. It does not
build a container, start a worker or change the machine.

## Local check

From the reviewed checkout, choose the expected native architecture.

```bash
python3 -I -S -B scripts/survey_cpu_isa.py --local x86_64
```

On an AArch64 candidate use `aarch64` in the same command. A mismatch
returns exit code 2 with no standard output. A successful check returns
one JSON line describing the current Linux process. Local mode never
contacts Docker. Record the daemon, physical machine and any virtualization
boundary separately.

## Hosted check

The [optional manual workflow](../.github/workflows/cpu-isa-host-survey.yml)
is limited to the project owner on protected main. It requests two
[standard GitHub-hosted runners](https://docs.github.com/en/actions/reference/runners/github-hosted-runners).
The workflow pins checkout, reads the survey script from the selected
revision and checks the local Docker server through its Unix socket.
It uses read-only repository access. It cannot build an image or run
the workload. Its only output from the survey is the compact log record.

| Candidate | Runner label | Runner architecture | Linux kernel | ELF machine | Docker |
| --- | --- | --- | --- | --- | --- |
| Control | `ubuntu-24.04` | `X64` | `x86_64` | 62 | `linux/amd64` |
| Second ISA | `ubuntu-24.04-arm` | `ARM64` | `aarch64` | 183 | `linux/arm64` |

Retain the job URL, run ID and attempt for each report. Review the
provider's job metadata, actual source commit, owner and runner image.
Both hosted jobs must refer to the same workflow revision. Keep job
identity and provenance outside the self-reported JSON. Environment
variables can be imitated by a local process. A later hosted job may
use a different VM. Repeat these checks in the actual measurement job.

## Interpreting signals

The survey compares the kernel machine name, pointer size, byte order,
interpreter ELF header, a bounded CPU feature sample and process mappings.
It checks visible [Linux binary format registrations](https://docs.kernel.org/admin-guide/binfmt-misc.html)
against the proposed static program header. A registered interpreter for
the other architecture can coexist with a native control. A possible
interception of the requested target fails the check. If the registration
table is unavailable, the report records `not_visible`. Resolve that
evidence gap independently before selecting the host. A missing indicator
does not exclude translation by another layer.

The report omits CPU serials, filesystem paths, raw process mappings,
device IDs and the environment. The [tests](../tests/test_cpu_isa_host_survey.py)
use synthetic fixtures for both architectures. Neither those fixtures nor
a pair of positive reports can demonstrate physical execution. Check
the host operator, physical architecture and absence of emulation separately.
The build, static image review, preflight, exact execution request, two
observations and transfer review remain subject to the
[comparison procedure](CPU_ISA_COMPARISON.md).
