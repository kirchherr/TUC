"""Run the real measurement-pilot entry point with an installed Linux wheel."""

from __future__ import annotations

import argparse
import json
import platform
import subprocess
import sys
from pathlib import Path

_PILOT = Path(__file__).resolve().parent
_EXPECTED = [("MS-001/2026", 1.0), ("10020", -0.5), ("Prüfstand 3", 1.75)]


def pilot(*args: str | Path, check: bool = True) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, "-I", str(_PILOT / "run_pilot.py"), *(str(arg) for arg in args)],
        check=check, capture_output=True, encoding="utf-8",
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output_directory", type=Path)
    args = parser.parse_args()
    if sys.platform != "linux" or platform.machine() != "x86_64":
        parser.error("The native smoke test requires Linux x86-64")
    output = args.output_directory.resolve()
    if not output.is_dir() or any(output.iterdir()):
        parser.error("Select an existing, empty output directory")

    source = _PILOT / "example" / "measurement_export.csv"
    settings = _PILOT / "example" / "settings.json"
    job = output / "job.json"
    result = output / "result.json"
    invalid = output / "incomplete.csv"
    invalid_result = output / "incomplete-result.json"

    try:
        pilot("setup", source, "--settings", settings, "--output", job)
        preview = pilot("check", source, "--job", job).stdout
        (output / "preflight.json").write_text(preview, encoding="utf-8")
        pilot("run", source, "--job", job, "--output", result)
    except subprocess.CalledProcessError as error:
        raise SystemExit(error.stderr.strip() or "TUC pilot command failed") from None

    actual = json.loads(result.read_bytes())
    expected_identity = json.loads(preview)
    keys = ("job_sha256", "csv_sha256", "model_digest", "program_digest", "batch_digest")
    if (
        actual["schema_version"] != "tuc.measurement_pilot_result.v0"
        or any(actual[key] != expected_identity[key] for key in keys)
        or [(row["measurement_id"], row["score"]) for row in actual["results"]] != _EXPECTED
    ):
        raise SystemExit("Native results did not match the preview or independent reference")

    header, first, *_ = source.read_text(encoding="utf-8").splitlines()
    invalid.write_text(f"{header}\n{first.rsplit(';', 1)[0]}\n", encoding="utf-8")
    rejected = pilot(
        "run", invalid, "--job", job, "--output", invalid_result, check=False,
    )
    if (
        rejected.returncode != 2 or "wrong number of columns" not in rejected.stderr
        or invalid_result.exists()
    ):
        raise SystemExit("Incomplete delivery was not rejected cleanly")
    print("Three native scores matched the reference. Incomplete delivery rejected.")


if __name__ == "__main__":
    main()
