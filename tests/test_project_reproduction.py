"""Offline checks for the project-run evidence retained after PR #150."""

from __future__ import annotations

import json
from datetime import datetime
from hashlib import sha256
from pathlib import Path

from integration.measurement_pilot import run_pilot as pilot
from scripts import audit_supplied_model_candidate as audit

ROOT = Path(__file__).resolve().parents[1]
CANDIDATE = ROOT / "docs/evidence/research-candidate-9fb35ef"
PROJECT = ROOT / "docs/evidence/project-reproduction-9fb35ef"
NATIVE = CANDIDATE / "supplied-wheel"
OFFLINE = CANDIDATE / "rehearsal-ci/supplied-model-offline-audit.json"
SAMPLE = ROOT / "integration/measurement_pilot/example"
RESULTS = ("initial/result.json", "alternate.json", "rollback.json")


def test_exact_job_inventory() -> None:
    # Only use known repository paths. A checksum line cannot select a file.
    paths = {f"native/{name}": NATIVE / name for name in audit.FILES}
    paths["project-audit.json"] = OFFLINE
    for name in ("project-host.json", "staged/delivery.json"):
        paths[name] = PROJECT / name
    for name in (*RESULTS, "pilot-summary.json"):
        paths[f"observations/{name}"] = PROJECT / "observations" / name
    manifest = (PROJECT / "SHA256SUMS").read_bytes()
    assert sha256(manifest).hexdigest() == (
        "ca4adf07c5074246d1b64d235db5dd36e0d8e594abee28aedd7e0d81d909d7d5"
    )
    lines = manifest.decode("ascii").splitlines()
    assert len(lines) == len(paths) == 19
    assert set(lines) == {
        f"{sha256(path.read_bytes()).hexdigest()}  {name}" for name, path in paths.items()
    }


def test_post_review_origin_and_scope() -> None:
    job = json.loads((PROJECT / "job.json").read_bytes())
    host = json.loads((PROJECT / "project-host.json").read_bytes())
    assert job["repository"] == "kirchherr/TUC"
    assert job["repository_id"] == 1260144654 and job["owner_id"] == 159765997
    assert job["merge"] == host["review"] == "d8f40b865ba1dc386351e1ef654741b08e349a2b"
    assert job["commit"] == host["commit"] == "c319bc2fc8a36090ea1b4cdf8a1a50673424ceb9"
    assert job["source"] == host["source"] == audit.SOURCE
    assert job["run"] == host["run"] == 49521686768
    assert job["attempt"] == host["attempt"] == 1
    assert job["job"] == 152462577244 and job["artifact"] == 16869457823
    assert (
        job["url"] == f"https://github.com/kirchherr/TUC/actions/runs/{job['run']}/job/{job['job']}"
    )
    assert job["artifact_sha256"] == (
        "8b00f74b0b627e9d25d45a774c3c3221b40e25ff811ffac3c0e6537bb9edd04a"
    )
    assert job["conclusion"] == "success" and len(job["steps"]) == 17
    assert all(result == "success" for _, result in job["steps"])
    for record in (job, host):
        assert record["scope"] == "project_controlled"
        assert record["independent_operator_acceptance"] is False
        assert record["publication_authorized"] is False
    assert job["external_origin_verified"] is False
    assert host["host_filter_patch_accepted"] is False
    assert host["runner"] == "github-hosted" and host["runtime"] == "runc"
    assert "name=seccomp,profile=builtin" in host["security"]
    env = json.loads((NATIVE / "rehearsal.json").read_bytes())["environment"]
    assert host["cgroup"] == env["docker_cgroup_version"] == "2"
    assert host["docker"] == env["docker_version"]
    assert host["kernel"] == env["docker_kernel"]
    assert host["python"] == env["python"]


def test_protected_package_and_replayed_client_audits() -> None:
    build = json.loads((CANDIDATE / "candidate-artifacts.json").read_bytes())
    delivery = json.loads((PROJECT / "staged/delivery.json").read_bytes())
    assert delivery["source"] == build["source"] == audit.SOURCE
    assert delivery["run"] == build["workflow_run"] == 48736079581
    assert delivery["artifact"] == build["artifact_id"] == 16498177920
    assert delivery["archive_sha256"] == build["transport_sha256"]
    assert (
        delivery["wheel_sha256"] == build["checksums"]["tuc-0.2.0-py3-none-any.whl"] == audit.WHEEL
    )
    assert delivery["sdist_sha256"] == build["checksums"]["tuc-0.2.0.tar.gz"]
    assert delivery["artifact_checksums"] == 9 and delivery["signature_checks"] == 8
    assert delivery["independent_operator_acceptance"] is False
    assert delivery["package_publication_performed"] is False
    report = audit.audit(NATIVE)
    assert audit.encoded(report) == OFFLINE.read_bytes()
    assert report["external_origin_verified"] is False
    assert report["independent_operator_acceptance"] is False


def test_synthetic_pilot_matches_inputs_and_recovers_identity() -> None:
    observations = PROJECT / "observations"
    summary = json.loads((observations / "pilot-summary.json").read_bytes())
    job = json.loads((PROJECT / "job.json").read_bytes())
    settings = json.loads((SAMPLE / "settings.json").read_bytes())
    source = SAMPLE / "measurement_export.csv"
    assert summary["status"] == "PASS"
    for flag in (
        "synthetic_measurements",
        "overwrite_rejected",
        "incomplete_rejected",
        "rollback_matches",
    ):
        assert summary[flag] is True
    runs = []
    times = []
    scores = ([1.0, -0.5, 1.75], [1.5, 0.0, 2.25], [1.0, -0.5, 1.75])
    for index, name in enumerate(RESULTS):
        raw = (observations / name).read_bytes()
        assert sha256(raw).hexdigest() == summary["result_sha256"][index]
        observed = json.loads(raw)
        times.append(datetime.fromisoformat(observed.pop("completed_at")))
        config = dict(settings, bias=0.25) if index == 1 else settings
        prepared = pilot.prepare_job(source, pilot.setup_job(pilot.json_bytes(config)))
        for key, value in prepared.identities().items():
            assert observed[key] == value
        assert observed["csv_sha256"] == summary["csv_sha256"]
        rows = observed["results"]
        assert [row["measurement_id"] for row in rows] == list(prepared.measurements)
        assert [row["score"] for row in rows] == scores[index]
        for row, request in zip(rows, prepared.batch.requests, strict=True):
            assert row["request_id"] == request.request_id
            assert row["request_digest"] == request.request_digest
        runs.append(observed)
    assert datetime.fromisoformat(job["started"]) <= times[0] < times[1] < times[2]
    assert times[2] <= datetime.fromisoformat(job["completed"])
    assert runs[0] == runs[2]
    assert runs[0]["model_digest"] != runs[1]["model_digest"]
