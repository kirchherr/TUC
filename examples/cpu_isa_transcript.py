"""Check the exact two-process wire contract. Matching bytes carry no host authority."""

from __future__ import annotations

import json
from dataclasses import dataclass
from typing import cast

from examples.cpu_isa_plans import reviewed_plans


@dataclass(frozen=True, slots=True)
class Capture:
    """One bounded process result. The operator must limit output during collection."""

    exit_code: int
    stdout: bytes
    stderr: bytes


def _check(capture: Capture, cpu: str, plan: str, *, executed: bool) -> None:
    if (
        type(capture) is not Capture
        or type(capture.exit_code) is not int
        or capture.exit_code != 0
        or type(capture.stderr) is not bytes
        or capture.stderr
        or type(capture.stdout) is not bytes
        or not 0 < len(capture.stdout) <= 512
        or not capture.stdout.isascii()
    ):
        raise ValueError("invalid CPU worker capture")
    # Only one representation is valid. Do not parse or echo arbitrary worker JSON.
    expected = {
        "schema": "tuc.cpu_isa_worker.v0",
        "cpu": cpu,
        "plan": plan,
        "process_guard": True,
        "input_copy_bytes": [128, 64] if executed else [0, 0],
        "mode": "execute" if executed else "preflight",
        "calls": [1, 1] if executed else [0, 0],
        "exact": [executed, executed],
    }
    encoded = json.dumps(expected, separators=(",", ":"), allow_nan=False).encode("ascii")
    if capture.stdout != encoded + b"\n":
        raise ValueError("CPU worker transcript mismatch")


def check_transcripts(
    *,
    x86_64: tuple[Capture, Capture],
    aarch64: tuple[Capture, Capture],
) -> dict[str, object]:
    """Require one preflight and one result in each slot, anchored to local plans."""
    plans = reviewed_plans()
    targets = cast(list[dict[str, str]], plans["targets"])
    for cpu, pair, target in zip(("x86_64", "aarch64"), (x86_64, aarch64), targets, strict=True):
        if type(pair) is not tuple or len(pair) != 2 or target["cpu"] != cpu:
            raise ValueError("missing CPU comparison slot")
        _check(pair[0], cpu, target["plan"], executed=False)
        _check(pair[1], cpu, target["plan"], executed=True)
    return {
        "scope": "transcript_consistency_only",
        "plan_ids": [t["plan"] for t in targets],
        "reference": plans["expected"],
        "physical_target_verified": False,
        "transfers_verified": False,
        "cross_isa_portability_verified": False,
        "execution_authorized": False,
    }
