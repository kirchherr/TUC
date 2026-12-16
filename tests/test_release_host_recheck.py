"""Reconcile the December 16 host and image records against the supplied 0.2.0 build."""

from __future__ import annotations

import json
from collections import Counter
from datetime import datetime
from hashlib import sha256
from pathlib import Path

from scripts import audit_supplied_model_candidate as audit

ROOT = Path(__file__).resolve().parents[1]
RELEASE = ROOT / "docs/release"
M0 = ROOT / "docs/evidence/research-candidate-9fb35ef"
M1 = ROOT / "docs/evidence/project-reproduction-9fb35ef"
CHECK = ROOT / "docs/evidence/host-recheck-9fb35ef"
RESULTS = ("initial/result.json", "alternate.json", "rollback.json")


def test_checked_library_and_project_run():
    raw = (CHECK / "host-log.json").read_bytes()
    assert sha256(raw).hexdigest() == (
        "e98a2850322166e78d9bc0af207e1dc8c98c20731385ba75eb3868edd8dd4593"
    )
    job = json.loads(raw)
    host = job["host"]
    assert job["repository"] == "kirchherr/TUC" and job["repository_id"] == 1260144654
    assert job["run"] == host["run"] == 49741476923 and job["attempt"] == host["attempt"] == 1
    assert job["commit"] == host["commit"] == "a572316b19ce4ec0ad2e5d89981eec847321257e"
    assert job["job"] == 153230946359 and job["artifact"] == 16972915751
    assert job["conclusion"] == "success" and job["identical_host_observations"] == 2
    assert host["source"] == audit.SOURCE and host["scope"] == "project_controlled"
    assert host["m2_merge"] == "6ddcbcad6b5fe7f98a372d78a220155f64cd43a5"
    assert host["runtime"] == "runc" and host["cgroup"] == "2"
    assert host["seccomp_enabled"] and "name=seccomp,profile=builtin" in host["security"]
    previous = json.loads((RELEASE / "hosted-rehearsal.json").read_bytes())["verified_sha256"]
    assert host["runc_sha256"] == previous["/usr/bin/runc"]
    assert host["daemon_seccomp"] == "2.5.5"
    assert host["library_version"] == "2.6.2"
    assert host["libseccomp_path"] == host["runc_initialized"]
    assert host["libseccomp_sha256"] == (
        "cf17e66930f8476180d87bb3fbe9d1e7b701c95b92846c799476850973c0f3f8"
    )
    for flag in ("effective_filter_audited", "host_filter_patch_accepted", "publication_authorized",
                 "external_origin_verified", "independent_operator_acceptance"):
        assert host[flag] is False


def test_recheck_matches_native_records_and_pilot_except_for_new_timestamps():
    job = json.loads((CHECK / "host-log.json").read_bytes())
    # Read only fixed paths. The job log supplies digests, never path authority.
    inputs = {f"native/{name}": M0 / "supplied-wheel" / name for name in audit.FILES}
    inputs["project-audit.json"] = M0 / "rehearsal-ci/supplied-model-offline-audit.json"
    inputs["staged/delivery.json"] = M1 / "staged/delivery.json"
    for name in (*RESULTS, "pilot-summary.json"):
        inputs[f"observations/{name}"] = CHECK / "observations" / name
    hashes = {k: sha256(path.read_bytes()).hexdigest() for k, path in inputs.items()}
    encoded_host = (json.dumps(job["host"], sort_keys=True) + "\n").encode("ascii")
    hashes["project-host.json"] = sha256(encoded_host).hexdigest()
    assert len(hashes) == 19 and hashes == job["sha256"]
    times = [datetime.fromisoformat(job["started"])]
    for name in RESULTS:
        before = json.loads((M1 / "observations" / name).read_bytes())
        result = json.loads((CHECK / "observations" / name).read_bytes())
        times.append(datetime.fromisoformat(result.pop("completed_at")))
        assert datetime.fromisoformat(before.pop("completed_at")) < times[-1]
        assert result == before
    assert times == sorted(set(times)) and times[-1] <= datetime.fromisoformat(job["completed"])
    current = json.loads((CHECK / "observations/pilot-summary.json").read_bytes())
    previous = json.loads((M1 / "observations/pilot-summary.json").read_bytes())
    previous["result_sha256"] = [hashes[f"observations/{k}"] for k in RESULTS]
    assert current == previous and current["synthetic_measurements"] and current["rollback_matches"]


def _reconcile(rows, delta, report):
    updated = list(rows)
    for row in delta["removed"]:
        updated.remove(row)
    for before, after in delta["changed"]:
        updated.remove(before)
        updated.append(after)
    updated.extend(delta["added"])
    updated.sort(key=lambda row: (row["VulnerabilityID"], row["PkgName"]))
    assert len(updated) == report["advisory_package_matches"]
    assert Counter(row["Severity"] for row in updated) == report["matches_by_severity"]
    assert [row for row in updated if row["FixedVersion"]] == report["matches_with_available_fix"]
    assert sha256(json.dumps(updated, sort_keys=True).encode()).hexdigest() == report["rows_sha256"]
    return updated


def test_updated_worker_cannot_replace_the_protected_build():
    data = (CHECK / "images.json").read_bytes()
    assert sha256(data).hexdigest() == (
        "278a1cc5ec9af273ff141a4d3fec759196ddae4a94c6d26dc5880fdc9d43eac0"
    )
    report = json.loads(data)
    original, updated = report["original_worker"], report["updated_worker"]
    pin = json.loads((RELEASE / "tuc-0.2.0-pin.json").read_bytes())
    assert original["source"] == pin["source"] == audit.SOURCE
    assert original["artifact_id"] == pin["artifact"]
    assert original["oci_sha256"] == pin["checksums"]["tuc-source-ingestion-worker.oci.tar"]
    assert updated["source"] == "32732b5043db7fb86731da14f70f0746f284e254"
    assert updated["oci_sha256"] != original["oci_sha256"]
    packages = report["original_distributions"]
    assert set(packages) == {"tuc-0.2.0-py3-none-any.whl", "tuc-0.2.0.tar.gz"}
    for name, inventory in packages.items():
        assert inventory["sha256"] == pin["checksums"][name]
        assert inventory["embedded_worker_archives"] == []
        assert not inventory["worker_lock_present"] and not inventory["worker_recipe_present"]
    old = json.loads((RELEASE / "security-review.json").read_bytes())
    current = _reconcile(old["worker_rows"], report["original_change_since_dec15"], original)
    assert len(current) == 380
    assert report["update_effect"]["removed"] == original["matches_with_available_fix"]
    assert {row["PkgName"] for row in report["update_effect"]["removed"]} == {"login", "passwd"}
    assert len(_reconcile(current, report["update_effect"], updated)) == 378
    assert updated["matches_with_available_fix"] == []
    for key in ("pinned", "current_tag"):
        base = report["converter"][key]
        assert sum(base["fixable_matches_by_package"].values()) == 59
