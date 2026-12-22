"""Exercise the author kit against the same public v0 API used by installed packages."""

from __future__ import annotations

import json
import os
import subprocess
import sys
from collections import Counter
from hashlib import sha256
from itertools import product
from pathlib import Path

import pytest

from integration.backend_author import verify
from tuc.integration import dump_verified_backend_package, main

KIT = Path("integration/backend_author")
PACKAGE = KIT / "row_statistics.json"
GOLDEN = KIT / "expected_receipt.json"
CLI = Path("tuc-backend-verify")


@pytest.fixture
def public_contract(monkeypatch, capsys):
    """Call the actual public console entry point without requiring a network install."""

    def console(cli, path, expected):
        assert cli == CLI
        code = main([str(path)])
        output = capsys.readouterr()
        if expected is None:
            assert (code, output.out, output.err) == (
                2,
                "",
                "tuc-backend-verify: package rejected\n",
            )
        else:
            assert (code, output.out.encode(), output.err) == (0, expected, "")

    monkeypatch.setattr(verify, "check_console", console)
    monkeypatch.setattr(verify, "installed_contract", lambda: (dump_verified_backend_package, CLI))


def test_author_example_matches_released_wheel_receipt(public_contract, tmp_path):
    raw = PACKAGE.read_bytes()
    receipt = verify.reproduce(raw, tmp_path, dump_verified_backend_package, CLI)
    assert receipt == GOLDEN.read_bytes()
    data = json.loads(receipt)
    api = dump_verified_backend_package(PACKAGE).encode()
    assert data["api_and_cli_sha256"] == sha256(api).hexdigest()
    assert data["package_file_sha256"] == sha256(raw).hexdigest()
    assert data["original_report"] == json.loads(api)
    assert data["independent_authorship_verified"] is False
    assert data["original_report"]["execution_permission"] is False
    assert data["original_report"]["case_count"] == 8
    rows = data["support_diagnostics"]
    assert {(r["operation_kind"], r["layout"]) for r in rows} == set(
        product(verify.OPERATIONS, verify.LAYOUTS)
    )
    assert Counter(row["reason"] for row in rows) == {
        "accepted": 4,
        "unsupported_layout": 6,
        "unsupported_operation_kind": 10,
    }
    assert {p["operation_kind"] for p in data["planning_probes"]} == {"elementwise", "reduction"}
    for probe in data["planning_probes"]:
        assert probe["assigned_backend"] == "row-statistics"
        assert probe["layout"] == "row_major"
        assert probe["assignment_matched"] is True
        assert probe["operation_name"] == "probe_" + probe["operation_kind"] + "_row_major"
    assert set(data["rejected_controls"]) == {
        "execution_permission",
        "backend_code",
        "plugin_field",
        "unknown_schema",
        "wrong_diagnostic",
        "duplicate_key",
    }


def test_project_package_reproduces_the_installed_receipt(public_contract, tmp_path):
    # A source regression only. The two clean installations are recorded separately.
    directory = Path("docs/evidence/project-backend-020")
    raw = (directory / "backend.json").read_bytes()
    receipt = verify.reproduce(raw, tmp_path, dump_verified_backend_package, CLI)
    assert receipt == (directory / "receipt.json").read_bytes()


def test_new_package_with_only_two_cases_still_probes_every_family(public_contract, tmp_path):
    package = json.loads(PACKAGE.read_bytes())
    package.update(package_id="paper", package_version="1.2")
    manifest = package["capability_manifest"]
    manifest.update(name="beam", supported_ops=["matmul", "reduction"], preferred_for=[])
    del manifest["supported_layouts"]
    package["conformance_cases"] = [package["conformance_cases"][i] for i in (0, 7)]
    data = json.loads(
        verify.reproduce(verify.encode(package), tmp_path, dump_verified_backend_package, CLI)
    )
    assert data["original_report"]["package_id"] == "paper"
    assert data["original_report"]["case_count"] == 2
    assert {r["operation_kind"]: r["assigned_backend"] for r in data["planning_probes"]} == {
        "matmul": "beam",
        "reduction": "beam",
    }


def test_unsupported_second_plan_blocks_receipt_even_if_first_probe_passes(
    public_contract, tmp_path
):
    package = json.loads(PACKAGE.read_bytes())
    package["capability_manifest"]["supported_ops"] = ["reduction", "softmax"]
    package["conformance_cases"] = [package["conformance_cases"][i] for i in (0, 4)]
    raw = verify.encode(package)
    path = tmp_path / "package.json"
    path.write_bytes(raw)
    assert json.loads(dump_verified_backend_package(path))["integration_status"] == "PASS"
    with pytest.raises(verify.Rejection, match="cannot plan softmax"):
        verify.reproduce(raw, tmp_path, dump_verified_backend_package, CLI)


def test_declared_support_does_not_override_actual_assignment(public_contract, tmp_path):
    package = json.loads(PACKAGE.read_bytes())
    package["capability_manifest"]["supported_layouts"] = ["vector"]
    package["conformance_cases"] = [package["conformance_cases"][i] for i in (1, 5)]
    with pytest.raises(verify.Rejection, match="planning assignment failed"):
        verify.reproduce(verify.encode(package), tmp_path, dump_verified_backend_package, CLI)


def test_default_fallback_name_cannot_count_as_assignment(public_contract, tmp_path):
    package = json.loads(PACKAGE.read_bytes())
    package["capability_manifest"]["name"] = "reference-cpu"
    with pytest.raises(verify.Rejection, match="fallback"):
        verify.reproduce(verify.encode(package), tmp_path, dump_verified_backend_package, CLI)


@pytest.mark.parametrize("drift", ["assignment", "reason", "manifest", "control"])
def test_failed_cross_checks_do_not_emit_evidence(public_contract, tmp_path, drift):
    def altered(path):
        if drift == "control" and path.name == "control.json":
            return "{}"
        report = json.loads(dump_verified_backend_package(path))
        if path.name == "probe.json":
            if drift == "assignment":
                report["planning_probe"]["assigned_backend"] = "unrelated"
            elif drift == "manifest":
                report["capability_manifest_digest"] = "different"
            elif drift == "reason":
                report["case_results"][-1]["observed_reason"] = "unexpected"
        return verify.encode(report).decode()

    with pytest.raises(verify.Rejection):
        verify.reproduce(PACKAGE.read_bytes(), tmp_path, altered, CLI)


@pytest.mark.parametrize(
    "raw",
    [
        b'{"a": 1, "a": 2}',
        b'{"execution_permission":false,' + PACKAGE.read_bytes()[1:],
        b"[" * 1500 + b"]" * 1500,
        b"\xff",
        b'{"entry_point": "private"}',
        PACKAGE.read_bytes().replace(
            b'"execution_permission": false', b'"execution_permission": true'
        ),
        PACKAGE.read_bytes().replace(b'"row_sum"', b'"invalid-id"'),
        PACKAGE.read_bytes().replace(
            b'"preferred_for": [\n      "reduction"', b'"preferred_for": ["matmul"'
        ),
    ],
    ids=[
        "duplicate",
        "duplicate_valid",
        "depth",
        "encoding",
        "plugin",
        "permission",
        "id",
        "preference",
    ],
)
def test_bad_original_stops_before_cli_or_probe(tmp_path, raw):
    with pytest.raises(verify.Rejection):
        verify.reproduce(raw, tmp_path, dump_verified_backend_package, CLI)
    assert not (tmp_path / "probe.json").exists()


@pytest.mark.parametrize("positive", [True, False])
def test_console_agreement_requires_exact_bytes(monkeypatch, tmp_path, positive):
    def altered(*args, **kwargs):
        return subprocess.CompletedProcess(args, 0 if positive else 2, b"extra", b"private")

    monkeypatch.setattr(verify.subprocess, "run", altered)
    with pytest.raises(verify.Rejection, match="disagree"):
        verify.check_console(CLI, tmp_path / "input.json", b"{}" if positive else None)


def test_cli_requires_isolation_before_reading_package(capsys, monkeypatch):
    monkeypatch.setattr(sys, "prefix", sys.base_prefix)
    assert verify.main(["private.json"]) == 2
    captured = capsys.readouterr()
    assert captured.out == ""
    assert "virtual environment" in captured.err
    assert "private" not in captured.err


@pytest.mark.skipif(sys.platform != "linux", reason="Linux regular-file policy")
def test_reviewer_recomputes_bytes_before_comparison(public_contract, tmp_path, capsys):
    package = tmp_path / "package.json"
    receipt = tmp_path / "receipt.json"
    package.write_bytes(PACKAGE.read_bytes())
    receipt.write_bytes(GOLDEN.read_bytes())
    command = [str(package), "--check", str(receipt)]
    assert verify.main(command) == 0
    assert capsys.readouterr().out == "PASS - receipt reproduced\n"
    package.write_bytes(PACKAGE.read_bytes() + b" ")
    assert verify.main(command) == 2
    assert capsys.readouterr().err == "receipt mismatch\n"
    package.write_bytes(PACKAGE.read_bytes())
    changed = json.loads(GOLDEN.read_bytes())
    changed["independent_authorship_verified"] = True
    receipt.write_bytes(verify.encode(changed))
    assert verify.main(command) == 2
    assert capsys.readouterr().err == "receipt mismatch\n"


@pytest.mark.skipif(sys.platform != "linux", reason="Linux regular-file policy")
def test_reject_unsafe_paths_and_oversize_without_output(public_contract, tmp_path, capsys):
    original = tmp_path / "private.json"
    original.write_bytes(b"X" * (verify.LIMIT + 1))
    symlink = tmp_path / "private_link.json"
    symlink.symlink_to(PACKAGE.resolve())
    fifo = tmp_path / "private_fifo.json"
    os.mkfifo(fifo)
    directory = tmp_path / "dir.json"
    directory.mkdir()
    indirect = tmp_path / "indirect"
    indirect.symlink_to(KIT.resolve(), target_is_directory=True)
    for path in (
        original,
        symlink,
        fifo,
        directory,
        indirect / PACKAGE.name,
        tmp_path / "private.py",
    ):
        assert verify.main([str(path)]) == 2
        output = capsys.readouterr()
        assert output.out == ""
        assert "private" not in output.err
        assert str(tmp_path) not in output.err


def test_installed_module_digest_binds_names_and_source_bytes(tmp_path):
    root = tmp_path / "tuc"
    root.mkdir()
    path = root / "original.py"
    path.write_bytes(b"pass\n")
    expected = verify.modules_digest(tmp_path)
    path.write_bytes(b"pass")
    assert verify.modules_digest(tmp_path) != expected
    path.write_bytes(b"pass\n")
    path.rename(root / "other.py")
    assert verify.modules_digest(tmp_path) != expected


def test_reference_pins_are_the_reviewed_release_and_numpy():
    release = json.loads(Path("docs/release/0.2.0/publication.json").read_bytes())
    wheel = release["distributions"]["tuc-0.2.0-py3-none-any.whl"]
    pins = (KIT / "requirements.txt").read_text().splitlines()
    assert "tuc==0.2.0 --hash=sha256:" + wheel["sha256"] in pins
    (numpy,) = (line for line in pins if line.startswith("numpy=="))
    assert numpy in Path("requirements/research-release.txt").read_text().splitlines()
