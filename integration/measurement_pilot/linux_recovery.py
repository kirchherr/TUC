"""Exercise an installed pilot with an alternate calibration and a return to the original."""

from __future__ import annotations

import argparse
import json
import platform
import subprocess
import sys
from hashlib import sha256
from pathlib import Path
from typing import Any

PILOT = Path(__file__).resolve().parent
EXAMPLE = PILOT / "example"
SOURCE = EXAMPLE / "measurement_export.csv"
IDS = ["MS-001/2026", "10020", "Prüfstand 3"]
ORIGINAL = [1.0, -0.5, 1.75]
ALTERNATE = [1.5, 0.0, 2.25]


def call(script: str, *args: str | Path, reject: bool = False) -> str:
    result = subprocess.run(
        [sys.executable, "-I", str(PILOT / script), *map(str, args)],
        stdin=subprocess.DEVNULL,
        capture_output=True,
        encoding="utf-8",
        timeout=420,
    )
    if reject:
        if result.returncode != 2 or "output file already exists" not in result.stderr:
            raise SystemExit("Unexpected overwrite response")
    elif result.returncode:
        raise SystemExit(result.stderr.strip() or "Pilot command failed")
    return result.stdout


def digest(path: Path) -> str:
    return sha256(path.read_bytes()).hexdigest()


def validate(
    job: Path,
    preview: Path,
    result: Path,
    scores: list[float],
) -> dict[str, Any]:
    check = json.loads(preview.read_bytes())
    observed: dict[str, Any] = json.loads(result.read_bytes())
    if (
        check.pop("schema_version") != "tuc.measurement_pilot_check.v0"
        or check.pop("records") != len(IDS)
        or check["job_sha256"] != digest(job)
        or check["csv_sha256"] != digest(SOURCE)
        or observed["schema_version"] != "tuc.measurement_pilot_result.v0"
        or observed["tuc_version"] != "0.2.0"
        or any(observed[key] != value for key, value in check.items())
    ):
        raise SystemExit("Delivery identity mismatch")
    rows = observed["results"]
    if (
        [row["measurement_id"] for row in rows] != IDS
        or [row["score"] for row in rows] != scores
        or any(type(row["score"]) is not float for row in rows)
        or len({row["request_digest"] for row in rows}) != len(IDS)
    ):
        raise SystemExit("Unexpected pilot measurements")
    observed.pop("completed_at")
    return observed


def exercise(root: Path) -> dict[str, object]:
    first = root / "initial"
    first.mkdir(mode=0o700)
    call("linux_smoke.py", first)
    job = first / "job.json"
    old = first / "result.json"
    old_digest = digest(old)
    original = validate(job, first / "preflight.json", old, ORIGINAL)
    if (first / "incomplete-result.json").exists():
        raise SystemExit("Incomplete delivery produced a result")

    settings = json.loads((EXAMPLE / "settings.json").read_bytes())
    settings["bias"] = 0.25
    config = root / "alternate-settings.json"
    config.write_text(json.dumps(settings) + "\n", encoding="utf-8")
    new_job = root / "alternate-job.json"
    call("run_pilot.py", "setup", SOURCE, "--settings", config, "--output", new_job)
    preview = root / "alternate-check.json"
    preview.write_text(call("run_pilot.py", "check", SOURCE, "--job", new_job), encoding="utf-8")
    alternate = root / "alternate.json"
    call("run_pilot.py", "run", SOURCE, "--job", new_job, "--output", alternate)
    changed = validate(new_job, preview, alternate, ALTERNATE)
    if (
        changed["model_digest"] == original["model_digest"]
        or changed["job_sha256"] == original["job_sha256"]
    ):
        raise SystemExit("New calibration did not change model and job identity")
    call("run_pilot.py", "run", SOURCE, "--job", new_job, "--output", old, reject=True)
    if digest(old) != old_digest:
        raise SystemExit("The previous result was overwritten")

    rollback = root / "rollback.json"
    call("run_pilot.py", "run", SOURCE, "--job", job, "--output", rollback)
    recovered = validate(job, first / "preflight.json", rollback, ORIGINAL)
    if recovered != original:
        raise SystemExit("Rollback changed identities or outputs")
    return {
        "status": "PASS",
        "synthetic_measurements": True,
        "python": platform.python_version(),
        "csv_sha256": digest(SOURCE),
        "measurement_ids": IDS,
        "original_scores": ORIGINAL,
        "alternate_scores": ALTERNATE,
        "rollback_scores": ORIGINAL,
        "original_model": original["model_digest"],
        "alternate_model": changed["model_digest"],
        "incomplete_rejected": True,
        "overwrite_rejected": True,
        "rollback_matches": True,
        "result_sha256": [old_digest, digest(alternate), digest(rollback)],
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    root = args.output.resolve()
    root.mkdir(mode=0o700)
    receipt = json.dumps(exercise(root), sort_keys=True, ensure_ascii=True)
    (root / "pilot-summary.json").write_text(receipt + "\n", encoding="ascii")
    print(receipt)


if __name__ == "__main__":
    main()
