"""Compute a fixed CPU comparison reference offline. No build or native invocation."""

from __future__ import annotations

import json
import struct
import sys
from fractions import Fraction
from hashlib import sha256
from pathlib import Path
from typing import cast

from examples.bounded_compiler_emission import (
    _load_json,
    _matrix,
    _read_text,
    assert_compiler_emission_workload,
)
from examples.bounded_compiler_emitted_c11_emission import C11_WORKLOAD_MANIFEST_PATH
from examples.bounded_compiler_emitted_c11_proof import (
    C11_GOLDEN_PATH,
    assert_compiler_emitted_c11_observation_report,
)
from tuc.report_output import emit_public_json_report, emit_public_text_report

REFERENCE = Path(__file__).resolve().parents[1] / "tests/golden/proofs/cpu_isa_reference.json"
BASELINE = "sha256:aa2088500581e38bbb5e5b9c60246110e49ae919fc049932a2e682fc2d066fbf"
LIMIT = 4096


def _exact_f32(value: Fraction) -> bytes:
    """This single vector permits an exact comparison at every arithmetic step."""
    raw = struct.pack("<f", float(value))
    if Fraction(struct.unpack("<f", raw)[0]) != value:
        raise ValueError("inexact reference step")
    return raw


def _reference(workload: object) -> tuple[bytes, bytes]:
    fixed = assert_compiler_emission_workload(workload)
    inputs = cast(dict[str, object], fixed["inputs"])
    left = _matrix(inputs["a"], 4, 8)
    right = _matrix(inputs["b"], 8, 2)
    expected = _matrix(fixed["expected_output"], 4, 2)
    projection = bytearray()
    activation = bytearray()
    for row in range(4):
        for column in range(2):
            value = Fraction(0)
            for k in range(8):
                a, b = Fraction(left[row][k]), Fraction(right[k][column])
                _exact_f32(a)
                _exact_f32(b)
                term = a * b
                _exact_f32(term)
                value += term
                _exact_f32(value)
            projection.extend(_exact_f32(value))
            output = _exact_f32(max(value, Fraction(0)))
            if output != struct.pack("<f", expected[row][column]):
                raise ValueError("terminal reference mismatch")
            activation.extend(output)
    return bytes(projection), bytes(activation)


def build_reference() -> dict[str, object]:
    """Bind the public vector to the reviewed x86-64 observation and regenerated C11."""
    baseline = assert_compiler_emitted_c11_observation_report(_load_json(C11_GOLDEN_PATH))
    if baseline["report_digest"] != BASELINE:
        raise ValueError("unreviewed baseline")
    provenance = cast(dict[str, object], baseline["provenance"])
    execution = cast(dict[str, object], baseline["execution"])
    projection, activation = _reference(_load_json(C11_WORKLOAD_MANIFEST_PATH))
    inputs = (4 * 8 + 8 * 2) * 4
    total = inputs + len(projection) + len(activation)
    if total != execution["workload_working_set_bytes"]:
        raise ValueError("buffer accounting mismatch")
    return {
        "schema_version": "tuc.cpu_isa_reference.v0",
        "scope": "offline_reference_only",
        "baseline": {
            "architecture": execution["architecture"],
            "report_digest": BASELINE,
            "source_intent_digest": provenance["source_intent_payload_digest"],
            "workload_digest": provenance["workload_payload_digest"],
            "generated_c11_digest": provenance["generated_source_digest"],
        },
        "expected": {
            "encoding": "row_major_little_endian_binary32",
            "output_shape": [4, 2],
            "projection_sha256": sha256(projection).hexdigest(),
            "activation_sha256": sha256(activation).hexdigest(),
        },
        "logical_bytes": {
            "inputs": inputs,
            "intermediate": len(projection),
            "output": len(activation),
            "working_set": total,
        },
        "proposed_architecture": "aarch64",
        "physical_target_observed": False,
        "transfer_observed": False,
        "execution_authorized": False,
        "cross_isa_portability_verified": False,
    }


def main(args: list[str] | None = None) -> int:
    if args is None:
        args = sys.argv[1:]
    if args not in ([], ["--check"]):
        print("usage: python -m examples.cpu_isa_reference [--check]", file=sys.stderr)
        return 2
    try:
        text = json.dumps(build_reference(), indent=2, sort_keys=True, allow_nan=False) + "\n"
        if len(text.encode("ascii")) > LIMIT:
            raise ValueError("reference too large")
        if args:
            if _read_text(REFERENCE, LIMIT) != text:
                raise ValueError("changed reference")
            emit_public_text_report("Reference matches. This check covers expected bytes only.\n")
        else:
            emit_public_json_report(text)
        return 0
    except (
        ValueError,
        KeyError,
        TypeError,
        OSError,
        ArithmeticError,
        RecursionError,
        struct.error,
    ):
        print("CPU comparison reference rejected", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
