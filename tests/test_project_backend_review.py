"""Cross-check the retained M3 observations and the workload's declared expectations."""

from __future__ import annotations

import json
from hashlib import sha256
from itertools import product
from pathlib import Path

from tuc.integration import dump_verified_backend_package

ROOT = Path(__file__).resolve().parents[1]
KIT = ROOT / "integration/backend_author"
MODEL = ROOT / "integration/measurement_pilot/example/model.json"
DATA = ROOT / "docs/evidence/project-backend-020"
PACKAGE = DATA / "backend.json"
RECEIPT = DATA / "receipt.json"
RUNS = DATA / "observations.json"


def digest(path: Path) -> str:
    return sha256(path.read_bytes()).hexdigest()


def test_both_observations_bind_the_same_release_and_exact_files() -> None:
    assert digest(RUNS) == "87a46b8b2a0b9de697561c41e0aebb1a438e1947cf39575ed5d34c9516b6c757"
    observed = json.loads(RUNS.read_bytes())
    release = json.loads((ROOT / "docs/release/0.2.0/publication.json").read_bytes())
    wheel = release["distributions"]["tuc-0.2.0-py3-none-any.whl"]
    assert observed["scope"] == "tuc_project_controlled"
    assert observed["core_changes_required"] is False
    assert observed["independent_authorship_verified"] is False
    assert observed["release_source"] == release["source"]
    assert observed["kit_source"] == "5c6d5176d880fd0e2e8acf1ee53b46097f339f17"
    assert observed["model_sha256"] == digest(MODEL)
    assert observed["design_sha256"] == digest(DATA / "AUTHOR.md")
    receipt = json.loads(RECEIPT.read_bytes())
    assert receipt["independent_authorship_verified"] is False
    assert receipt["tuc_version"] == "0.2.0"
    author, review = observed["runs"]
    assert (author["role"], review["role"]) == ("author", "review")
    assert author["environment"] != review["environment"]
    assert review["extra_rejections"] == [
        "package_bytes",
        "independent_authorship_verified",
        "assigned_backend",
        "operation_kind",
        "execution_permission",
        "unsupported_operation_kind",
        "softmax",
        "missing_row_major",
    ]
    pins = (KIT / "requirements.txt").read_text(encoding="utf-8").splitlines()
    for run in (author, review):
        assert run["project_controlled"] is True
        assert run["system"] == "Linux x86_64"
        assert run["wheel_sha256"] == wheel["sha256"]
        assert "tuc==0.2.0 --hash=sha256:" + run["wheel_sha256"] in pins
        assert "numpy==2.4.4 --hash=sha256:" + run["numpy_sha256"] in pins
        assert run["requirements_sha256"] == digest(KIT / "requirements.txt")
        assert run["verifier_sha256"] == digest(KIT / "verify.py")
        assert run["python_modules_compared"] == 169
        assert run["installed_modules_sha256"] == receipt["installed_modules_sha256"]
        assert run["package_sha256"] == receipt["package_file_sha256"] == digest(PACKAGE)
        assert run["api_and_cli_sha256"] == receipt["api_and_cli_sha256"]
        assert run["receipt_sha256"] == digest(RECEIPT)
        assert run["receipt_reproduced"] is True


def test_package_predicts_the_two_pilot_families_and_rejections() -> None:
    graph = json.loads(MODEL.read_bytes())["graph"]
    assert graph["name"] == json.loads(RUNS.read_bytes())["workload"]
    expected = [(op["name"], op["family"]) for op in graph["operations"]]
    assert expected == [("project", "matmul"), ("add_bias", "elementwise")]
    package = json.loads(PACKAGE.read_bytes())
    manifest = package["capability_manifest"]
    assert manifest["supported_ops"] == [family for _, family in expected]
    assert manifest["supported_layouts"] == manifest["produced_layouts"] == ["row_major"]
    assert manifest["memory_domain"] == "host_ram"
    api = dump_verified_backend_package(PACKAGE)
    receipt = json.loads(RECEIPT.read_bytes())
    assert sha256(api.encode()).hexdigest() == receipt["api_and_cli_sha256"]
    report = json.loads(api)
    assert report == receipt["original_report"]
    assert report["integration_status"] == "PASS"
    assert report["case_count"] == 8
    results = report["case_results"]
    assert all(r["matched"] is True for r in results)
    assert [(r["case_id"], r["operation_kind"]) for r in results if r["observed_supported"]] == (
        expected
    )
    assert [r["observed_reason"] for r in results if not r["observed_supported"]] == (
        ["unsupported_layout"] * 4 + ["unsupported_operation_kind"] * 2
    )
    for flag in (
        "execution_permission",
        "backend_code_included",
        "backend_code_executed",
        "runtime_execution",
        "device_access",
        "network_access",
        "artifact_execution",
        "plugin_discovery",
        "subprocess_execution",
    ):
        assert report[flag] is False


def test_all_diagnostics_and_real_row_major_assignments() -> None:
    receipt = json.loads(RECEIPT.read_bytes())
    rows = receipt["support_diagnostics"]
    assert len(rows) == 20
    diagnostics = {(r["operation_kind"], r["layout"]): r["reason"] for r in rows}
    families = ("matmul", "elementwise", "reduction", "softmax")
    layouts = ("row_major", "column_major", "vector", "blocked", "unknown")
    for op, layout in product(families, layouts):
        if op in ("reduction", "softmax"):
            assert diagnostics[op, layout] == "unsupported_operation_kind"
        elif layout == "row_major":
            assert diagnostics[op, layout] == "accepted"
        else:
            assert diagnostics[op, layout] == "unsupported_layout"
    plans = receipt["planning_probes"]
    assert len(plans) == 2
    assert {p["operation_kind"] for p in plans} == {"elementwise", "matmul"}
    original = receipt["original_report"]["planning_probe"]
    assert original["operation_name"] == "project"
    for plan in [original, *plans]:
        assert plan["assigned_backend"] == "measurement-affine"
        assert plan["assignment_matched"] is True
    assert all(p["layout"] == "row_major" for p in plans)
    assert receipt["rejected_controls"] == [
        "execution_permission",
        "backend_code",
        "plugin_field",
        "unknown_schema",
        "wrong_diagnostic",
        "duplicate_key",
    ]
