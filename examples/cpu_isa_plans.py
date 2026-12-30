"""Derive two reviewable C11 source bundles offline. Nothing here invokes a toolchain."""

from __future__ import annotations

import json
import sys
from dataclasses import dataclass
from hashlib import sha256
from pathlib import Path
from typing import cast

from examples import cpu_isa_reference as reference
from examples.bounded_compiler_emission import _digest_payload, _load_json, _read_text
from examples.bounded_compiler_emitted_c11_emission import (
    C11_WORKLOAD_MANIFEST_PATH,
    validate_checked_in_c11_compiler_emission,
)
from tuc.report_output import emit_public_json_report, emit_public_text_report

ROOT = Path(__file__).resolve().parents[1]
WORKER = ROOT / "docker/cpu-isa/worker.c"
WORKER_SHA = "e9b987143c044ae44a2965ff62e2d135d5105be67f61390144b0667d8cacbb31"
GOLDEN = ROOT / "tests/golden/proofs/cpu_isa_plans.json"
LIMIT = 16 * 1024
INDEX = "sha256:5e927c284bf55a7dc796262e311a0703344f62f41f5621eb56843111b1d37e15"


@dataclass(frozen=True)
class _Target:
    cpu: str
    platform: str
    manifest: str
    elf_machine: str
    macro: str
    flags: str


_TARGETS = (
    _Target(
        "x86_64",
        "linux/amd64",
        "sha256:a689e29bc3adf4663ef9a141d23081252764d1319c63f591a027bd6fd676f4c1",
        "Advanced Micro Devices X86-64",
        "TUC_EXPECT_X64",
        "-march=x86-64 -fcf-protection=full",
    ),
    _Target(
        "aarch64",
        "linux/arm64",
        "sha256:66035d353338cb93b64f621393dc6fecde85258651ca454f0cf36ff2639b1352",
        "AArch64",
        "TUC_EXPECT_ARM64",
        "-march=armv8-a -mbranch-protection=standard",
    ),
)


def _recipe(target: _Target) -> bytes:
    # Only the two constant descriptors above contribute text to this recipe.
    if not any(target is allowed for allowed in _TARGETS):
        raise ValueError("unreviewed target")
    return f"""FROM --platform={target.platform} gcc@{target.manifest} AS build
ENV LANG=C LC_ALL=C SOURCE_DATE_EPOCH=0
WORKDIR /src
COPY generated_compiler_emitted_c11_functions.c generated_compiler_emitted_c11_functions.h \\
     compiler_emitted_c11_workload.h worker.c review.h binding.h SHA256SUMS ./
RUN --network=none set -eu; \\
    sha256sum --strict --check SHA256SUMS; \\
    test "$(gcc -dumpfullversion)" = 14.3.0; \\
    gcc -std=c11 -O2 -Wall -Wextra -Werror -Wconversion -Wshadow -Wstrict-prototypes \\
        -Wformat=2 -Wformat-security -D_FORTIFY_SOURCE=3 -fstack-protector-strong \\
        -fstack-clash-protection -fPIE -fno-ident -ffp-contract=off -fno-builtin-memcpy \\
        -frandom-seed=tuc-isa-v0 {target.flags} \\
        generated_compiler_emitted_c11_functions.c worker.c -static \\
        -Wl,--build-id=none,-z,noexecstack,-z,relro,-z,now -o /worker; \\
    nm --defined-only /worker > symbols; \\
    test "$(grep -c ' T tuc_projection_matmul_4x8x2_f32$' symbols)" = 1; \\
    test "$(grep -c ' T tuc_activated_relu_4x2_f32$' symbols)" = 1; \\
    test "$(grep -c ' T tuc_' symbols)" = 2; \\
    strip --strip-unneeded /worker; \\
    readelf -h /worker > header; \\
    grep -q 'Class:.*ELF64' header; \\
    grep -q 'Data:.*little endian' header; \\
    grep -q 'Machine:.*{target.elf_machine}$' header; \\
    readelf -lW /worker > segments; \\
    grep -Eq 'GNU_STACK.* RW ' segments; \\
    if grep -Eq 'INTERP|DYNAMIC' segments; then exit 1; fi; \\
    sha256sum /worker
FROM scratch
COPY --from=build --chmod=0555 /worker /worker
USER 10001:10001
ENTRYPOINT ["/worker"]
CMD ["--preflight"]
""".encode("ascii")


def _hashes(files: dict[str, bytes]) -> dict[str, str]:
    return {name: sha256(data).hexdigest() for name, data in sorted(files.items())}


def _serialize(report: dict[str, object]) -> str:
    return json.dumps(report, indent=2, sort_keys=True, allow_nan=False) + "\n"


def _derive() -> tuple[dict[str, object], dict[str, dict[str, bytes]]]:
    ref = reference.build_reference()
    if _read_text(reference.REFERENCE, reference.LIMIT) != _serialize(ref):
        raise ValueError("reference drift")
    expected = cast(dict[str, object], ref["expected"])
    projection, activation = reference._reference(_load_json(C11_WORKLOAD_MANIFEST_PATH))
    if (sha256(projection).hexdigest(), sha256(activation).hexdigest()) != (
        expected["projection_sha256"],
        expected["activation_sha256"],
    ):
        raise ValueError("fixed output drift")
    artifacts = validate_checked_in_c11_compiler_emission()
    worker = _read_text(WORKER, 8192).encode("ascii")
    if sha256(worker).hexdigest() != WORKER_SHA:
        raise ValueError("worker drift")
    common = {
        "worker.c": worker,
        "generated_compiler_emitted_c11_functions.c": artifacts.generated_source.encode("ascii"),
        "generated_compiler_emitted_c11_functions.h": artifacts.generated_header.encode("ascii"),
        "compiler_emitted_c11_workload.h": artifacts.workload_header.encode("ascii"),
    }
    contexts = {}
    targets = []
    for target in _TARGETS:
        files = common.copy()
        files["review.h"] = (
            '#include "binding.h"\n'
            f"#define {target.macro} 1\n"
            "static const unsigned char expected_projection[32] = {"
            + ",".join(map(str, projection))
            + "};\n"
        ).encode("ascii")
        files["Dockerfile"] = _recipe(target)
        plan = {
            "cpu": target.cpu,
            "platform": target.platform,
            "elf_machine": target.elf_machine,
            "builder_manifest": target.manifest,
            "reference_digest": _digest_payload(ref),
            "source_sha256": _hashes(files),
        }
        # Bind the fixed recipe and sources before deriving the ID-bearing header.
        identity = _digest_payload(plan)
        files["binding.h"] = f'#define TUC_PLAN "{identity}"\n'.encode("ascii")
        files["SHA256SUMS"] = "".join(
            f"{digest}  {name}\n" for name, digest in _hashes(files).items() if name != "Dockerfile"
        ).encode("ascii")
        targets.append(
            {
                **plan,
                "plan": identity,
                "binding_sha256": sha256(files["binding.h"]).hexdigest(),
                "checksums_sha256": sha256(files["SHA256SUMS"]).hexdigest(),
            }
        )
        contexts[target.cpu] = files
    report: dict[str, object] = {
        "schema": "tuc.cpu_isa_plans.v0",
        "builder": "gcc:14.3.0-bookworm",
        "builder_index": INDEX,
        "baseline": ref["baseline"],
        "expected": expected,
        "targets": targets,
        "build_authorized": False,
        "execution_authorized": False,
        "physical_target_observed": False,
        "cross_isa_portability_verified": False,
    }
    return report, contexts


def _reviewed() -> tuple[dict[str, object], dict[str, dict[str, bytes]]]:
    report, files = _derive()
    if _serialize(report) != _read_text(GOLDEN, LIMIT):
        raise ValueError("plan drift")
    return report, files


def reviewed_contexts() -> dict[str, dict[str, bytes]]:
    """Return fresh copies for offline review only. No path, flags or target overrides."""
    return _reviewed()[1]


def reviewed_plans() -> dict[str, object]:
    """Never use a supplied report to define the expected worker output."""
    return _reviewed()[0]


def main(args: list[str] | None = None) -> int:
    if args is None:
        args = sys.argv[1:]
    if args not in ([], ["--check"]):
        print("usage: python -m examples.cpu_isa_plans [--check]", file=sys.stderr)
        return 2
    try:
        if args:
            reviewed_contexts()
            emit_public_text_report("Both plans match. No build or execution.\n")
        else:
            report = _serialize(_derive()[0])
            if len(report) > LIMIT:
                raise ValueError("oversized plans")
            emit_public_json_report(report)
        return 0
    except (ValueError, KeyError, TypeError, OSError, ArithmeticError, RecursionError):
        print("CPU comparison plans rejected", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
