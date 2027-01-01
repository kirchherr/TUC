"""Keep the offline comparison reference disjoint from hardware observations."""

from __future__ import annotations

import json
import struct
import subprocess
from fractions import Fraction
from hashlib import sha256

import pytest

from examples import bounded_compiler_emitted_c11_emission as emission
from examples import cpu_isa_reference as reference


def test_reference_round_trip_without_starting_a_worker(monkeypatch, capsys):
    def blocked(*args, **kwargs):
        pytest.fail("the reference must not build or run anything")

    monkeypatch.setattr(subprocess, "Popen", blocked)
    assert reference.main([]) == 0
    captured = capsys.readouterr()
    assert captured.err == ""
    assert captured.out.encode() == reference.REFERENCE.read_bytes()
    assert reference.main(["--check"]) == 0
    assert capsys.readouterr().out == "Reference matches. This check covers expected bytes only.\n"


def test_exact_projection_and_terminal_binary32_are_distinct():
    report = reference.build_reference()
    assert report["scope"] == "offline_reference_only"
    assert report["baseline"]["architecture"] == "x86_64"
    assert report["proposed_architecture"] == "aarch64"
    assert report["logical_bytes"] == {
        "inputs": 192,
        "intermediate": 32,
        "output": 32,
        "working_set": 256,
    }
    # Eight hand-checked dot products in units of 1/8. ReLU hides four negatives.
    eighths = [-42, -5, 100, -79, -54, 95, 10, 28]
    projection = struct.pack("<8f", *(n / 8 for n in eighths))
    activated = struct.pack("<8f", *(max(0, n) / 8 for n in eighths))
    assert report["expected"] == {
        "output_shape": [4, 2],
        "encoding": "row_major_little_endian_binary32",
        "projection_sha256": sha256(projection).hexdigest(),
        "activation_sha256": sha256(activated).hexdigest(),
    }
    for key in (
        "physical_target_observed",
        "transfer_observed",
        "execution_authorized",
        "cross_isa_portability_verified",
    ):
        assert report[key] is False


def test_inexact_step_cannot_pass_as_a_bitwise_reference():
    with pytest.raises(ValueError, match="inexact"):
        reference._exact_f32(Fraction(1, 10))


@pytest.mark.parametrize(
    ("field", "value"),
    [
        ("execution_authorized", True),
        ("physical_target_observed", True),
        ("cross_isa_portability_verified", True),
        ("transfer_observed", 0),
        ("proposed_architecture", "x86_64"),
        ("logical_bytes", {"working_set": 192}),
        ("unexpected", "private"),
    ],
)
def test_changed_expectation_never_becomes_evidence(field, value, tmp_path, monkeypatch, capsys):
    data = json.loads(reference.REFERENCE.read_bytes())
    data[field] = value
    path = tmp_path / "expectation.json"
    path.write_text(json.dumps(data, sort_keys=True, indent=2) + "\n", encoding="utf-8", newline="")
    monkeypatch.setattr(reference, "REFERENCE", path)
    assert reference.main(["--check"]) == 2
    assert capsys.readouterr() == ("", "CPU comparison reference rejected\n")


@pytest.mark.parametrize("change", ["input", "output", "duplicate", "oversize", "baseline", "c11"])
def test_changed_inputs_rejected_before_public_output(change, tmp_path, monkeypatch, capsys):
    path = tmp_path / "private"
    if change == "baseline":
        data = json.loads(reference.C11_GOLDEN_PATH.read_bytes())
        data["execution"]["architecture"] = "aarch64"
        path.write_text(json.dumps(data), encoding="utf-8")
        monkeypatch.setattr(reference, "C11_GOLDEN_PATH", path)
    elif change == "c11":
        path.write_bytes(emission.C11_GENERATED_SOURCE_PATH.read_bytes() + b"\n")
        monkeypatch.setattr(emission, "C11_GENERATED_SOURCE_PATH", path)
    else:
        raw = reference.C11_WORKLOAD_MANIFEST_PATH.read_bytes()
        if change == "duplicate":
            raw = b'{"dtype":"float32",' + raw[1:]
        elif change == "oversize":
            raw += b" " * 65536
        else:
            data = json.loads(raw)
            if change == "input":
                data["inputs"]["a"][0][0] += 0.125
            else:
                data["expected_output"][0][0] = 1.0
            raw = json.dumps(data).encode()
        path.write_bytes(raw)
        monkeypatch.setattr(reference, "C11_WORKLOAD_MANIFEST_PATH", path)
    assert reference.main([]) == 2
    assert capsys.readouterr() == ("", "CPU comparison reference rejected\n")


def test_no_execution_or_custom_file_argument(capsys):
    assert reference.main(["--execute", "private"]) == 2
    out = capsys.readouterr()
    assert not out.out and "private" not in out.err and "usage:" in out.err
