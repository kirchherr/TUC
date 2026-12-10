from __future__ import annotations

import json
from hashlib import sha256
from pathlib import Path

import pytest

from integration.measurement_pilot import run_pilot as pilot

_EXAMPLE = Path(__file__).resolve().parents[1] / "integration" / "measurement_pilot" / "example"
_CSV = _EXAMPLE / "measurement_export.csv"
_PROFILE = _EXAMPLE / "profile.json"
_MODEL = _EXAMPLE / "model.json"
_IDS = ["MS-001/2026", "10020", "Prüfstand 3"]
_SCORES = [1.0, -0.5, 1.75]


def arguments(
    source: Path, output: Path | None = None, profile: Path = _PROFILE, model: Path = _MODEL,
) -> list[str]:
    action = "run" if output is not None else "check"
    args = [action, str(source), "--profile", str(profile), "--model", str(model)]
    if output is not None:
        args.extend(("--output", str(output)))
    return args


def refuse_runtime(args: list[str] | None = None) -> int:
    pytest.fail("The pilot entered the native runtime")


def native_response(run: pilot.PreparedRun) -> dict[str, object]:
    return {
        "schema_version": "tuc.bounded_cpu_model_batch_cli.v0",
        "action": "run-model-batch",
        "model_digest": run.model_digest,
        "program_digest": run.batch.program_digest,
        "batch_digest": run.batch.batch_digest,
        "native_execution_observed": True,
        "results": [
            {
                "id": request.request_id,
                "request_digest": request.request_digest,
                "outputs": {"score": [score]},
            }
            for request, score in zip(run.batch.requests, _SCORES, strict=True)
        ],
    }


def test_check_reads_export_columns_in_model_order(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str], tmp_path: Path,
) -> None:
    monkeypatch.setattr(pilot, "cpu_app", refuse_runtime)
    source = tmp_path / "export.csv"
    # Common spreadsheet UTF-8 BOM and CRLF export.
    source.write_bytes(b"\xef\xbb\xbf" + _CSV.read_bytes().replace(b"\r\n", b"\n").replace(
        b"\n", b"\r\n",
    ))
    run = pilot.prepare(source, _PROFILE, _MODEL)
    assert list(run.measurements) == _IDS
    assert [request.values()["x"] for request in run.batch.requests] == [
        (0.25, 0.5, 0.0, 0.25), (0.0, 0.25, 0.5, 0.0), (1.0, 0.0, 0.0, 0.0),
    ]
    assert pilot.main(arguments(source)) == 0
    check = json.loads(capsys.readouterr().out)
    assert check["records"] == 3
    assert check["csv_sha256"] == sha256(source.read_bytes()).hexdigest()
    assert check["batch_digest"] == run.batch.batch_digest


@pytest.mark.parametrize(
    ("change", "reason"),
    [
        ("extra_record", "more than 16"),
        ("ragged", "wrong number of columns"),
        ("missing", "missing a column"),
        ("duplicate", "unique, printable"),
        ("wrong_decimal", "finite FP32"),
        ("nan", "finite FP32"),
        ("overflow", "finite FP32"),
        ("underflow", "finite FP32"),
        ("empty", "at least one"),
    ],
)
def test_invalid_delivery_stops_before_runtime(
    change: str,
    reason: str,
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
) -> None:
    monkeypatch.setattr(pilot, "cpu_app", refuse_runtime)
    header, first, second, third = _CSV.read_text(encoding="utf-8").splitlines()
    rows = {
        "extra_record": [header] + [f"id_{i};0;timestamp;1;0;0" for i in range(17)],
        "ragged": [header, first.rsplit(";", 1)[0]],
        "missing": [header.replace("temperature_delta_c", "temperature"), first],
        "duplicate": [header, first, second.replace("10020;", "MS-001/2026;"), third],
        "wrong_decimal": [header, first.replace("0,25", "0.25")],
        "nan": [header, first.replace("0,25", "nan")],
        "overflow": [header, first.replace("0,25", "1e39")],
        "underflow": [header, first.replace("0,25", "1e-99")],
        "empty": [header],
    }
    source = tmp_path / "invalid.csv"
    source.write_text("\n".join(rows[change]) + "\n", encoding="utf-8")
    output = tmp_path / "result.json"

    assert pilot.main(arguments(source, output)) == 2
    assert reason in capsys.readouterr().err
    assert not output.exists()


def test_version_and_profile_are_bound(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str],
) -> None:
    monkeypatch.setattr(pilot, "cpu_app", refuse_runtime)
    model = json.loads(_MODEL.read_bytes())
    model["parameters"]["bias"] = [0.0]
    changed_model = tmp_path / "model.json"
    changed_model.write_text(json.dumps(model), encoding="utf-8")
    assert pilot.main(arguments(_CSV, model=changed_model)) == 2
    assert "model digest differs" in capsys.readouterr().err

    settings = _PROFILE.read_text(encoding="utf-8")
    invalid_profile = tmp_path / "profile.json"
    duplicated = settings.replace('"delimiter": ";"', '"delimiter": ";", "delimiter": ","')
    invalid_profile.write_text(duplicated, encoding="utf-8")
    assert pilot.main(arguments(_CSV, profile=invalid_profile)) == 2
    assert "unique fields" in capsys.readouterr().err


@pytest.mark.parametrize(
    "outcome", ["success", "wrong_batch", "wrong_order", "failure", "collision"],
)
def test_only_complete_execution_publishes_atomically(
    outcome: str, monkeypatch: pytest.MonkeyPatch, tmp_path: Path,
) -> None:
    run = pilot.prepare(_CSV, _PROFILE, _MODEL)
    result = tmp_path / "result.json"
    monkeypatch.setattr(pilot, "version", lambda _: "0.2.0")

    def runtime(args: list[str]) -> int:
        assert args[0] == "run-model-batch"
        assert Path(args[1]).read_bytes() == run.model_data
        assert args[2] == "--batch" and Path(args[3]).read_bytes() == run.batch_data
        assert args[4] == "--workspace" and Path(args[5]).is_absolute()
        assert Path(args[5]).is_dir()
        assert not result.exists()
        native = native_response(run)
        if outcome == "wrong_batch":
            native["batch_digest"] = "0" * 64
        if outcome == "wrong_order":
            rows = native["results"]
            assert isinstance(rows, list)
            rows.reverse()
        if outcome == "collision":
            result.write_bytes(b"other run\n")
        print(json.dumps(native))
        return 1 if outcome == "failure" else 0

    monkeypatch.setattr(pilot, "cpu_app", runtime)
    status = pilot.main(arguments(_CSV, result))
    if outcome == "success":
        assert status == 0
        data = json.loads(result.read_bytes())
        assert data["schema_version"] == "tuc.measurement_pilot_result.v0"
        assert data["tuc_version"] == "0.2.0"
        assert data["model_digest"] == run.model_digest
        assert data["batch_digest"] == run.batch.batch_digest
        assert data["csv_sha256"] == sha256(_CSV.read_bytes()).hexdigest()
        assert [row["measurement_id"] for row in data["results"]] == _IDS
        assert [row["score"] for row in data["results"]] == _SCORES
        assert [row["request_digest"] for row in data["results"]] == [
            request.request_digest for request in run.batch.requests
        ]
    else:
        assert status == 1
        if outcome == "collision":
            assert result.read_bytes() == b"other run\n"
        else:
            assert not result.exists()
    assert not list(tmp_path.glob(".tuc-result-*"))



def setup_arguments(
    output: Path, source: Path = _CSV, settings: Path = _EXAMPLE / "settings.json",
) -> list[str]:
    return ["setup", str(source), "--settings", str(settings), "--output", str(output)]


def test_setup_binds_columns_and_weights_into_a_reusable_job(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str],
) -> None:
    monkeypatch.setattr(pilot, "cpu_app", refuse_runtime)
    job = tmp_path / "scoring-v1.json"
    assert pilot.main(setup_arguments(job)) == 0
    data = job.read_bytes()
    checked = pilot.prepare_job(_CSV, data)
    legacy = pilot.prepare(_CSV, _PROFILE, _MODEL)
    assert checked.batch == legacy.batch
    assert checked.model_digest == legacy.model_digest
    assert checked.measurements == legacy.measurements
    assert checked.job_sha256 == sha256(data).hexdigest()

    assert pilot.main(["check", str(_CSV), "--job", str(job)]) == 0
    preview = json.loads(capsys.readouterr().out)
    assert preview["job_sha256"] == checked.job_sha256
    assert preview["batch_digest"] == legacy.batch.batch_digest
    assert preview["records"] == 3

    assert pilot.main(setup_arguments(job)) == 2
    assert "already exists" in capsys.readouterr().err
    assert job.read_bytes() == data

    monkeypatch.setattr(pilot, "version", lambda _: "0.2.0")

    def runtime(args: list[str]) -> int:
        assert Path(args[1]).read_bytes() == checked.model_data
        print(json.dumps(native_response(checked)))
        return 0

    monkeypatch.setattr(pilot, "cpu_app", runtime)
    result = tmp_path / "result.json"
    assert pilot.main(["run", str(_CSV), "--job", str(job), "--output", str(result)]) == 0
    report = json.loads(result.read_bytes())
    assert report["job_sha256"] == checked.job_sha256
    assert [row["score"] for row in report["results"]] == _SCORES


@pytest.mark.parametrize("change", ["weight_underflow", "duplicate_column", "unmapped_csv"])
def test_setup_rejects_bad_settings_or_export_without_leaving_a_job(
    change: str,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    monkeypatch.setattr(pilot, "cpu_app", refuse_runtime)
    settings = tmp_path / "settings.json"
    source = tmp_path / "measurements.csv"
    text = (_EXAMPLE / "settings.json").read_text(encoding="utf-8")
    if change == "weight_underflow":
        text = text.replace('"weight": 2', '"weight": 1e-100')
    if change == "duplicate_column":
        text = text.replace('"pressure_delta_kpa"', '"temperature_delta_c"')
    settings.write_text(text, encoding="utf-8")
    csv_text = _CSV.read_text(encoding="utf-8")
    if change == "unmapped_csv":
        csv_text = csv_text.replace("temperature_delta_c", "temperature")
    source.write_text(csv_text, encoding="utf-8")
    job = tmp_path / "job.json"

    assert pilot.main(setup_arguments(job, source, settings)) == 2
    expected = {
        "weight_underflow": "weight 1 exceeds FP32",
        "duplicate_column": "four unique features",
        "unmapped_csv": "missing a column",
    }
    assert expected[change] in capsys.readouterr().err
    assert not job.exists()


def test_job_rejects_a_model_version_with_the_old_profile(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str],
) -> None:
    monkeypatch.setattr(pilot, "cpu_app", refuse_runtime)
    raw = json.loads(pilot.setup_job((_EXAMPLE / "settings.json").read_bytes()))
    raw["model"]["parameters"]["bias"] = [0.0]
    job = tmp_path / "changed-job.json"
    job.write_bytes(pilot.json_bytes(raw))
    result = tmp_path / "result.json"

    assert pilot.main(["run", str(_CSV), "--job", str(job), "--output", str(result)]) == 2
    assert "model digest differs" in capsys.readouterr().err
    assert not result.exists()



def test_revised_settings_create_a_distinct_job_and_keep_rollback_reproducible() -> None:
    data = (_EXAMPLE / "settings.json").read_bytes()
    original_job = pilot.setup_job(data)
    original_run = pilot.prepare_job(_CSV, original_job)

    revised_settings = json.loads(data)
    revised_settings["bias"] = 0.125
    revised_job = pilot.setup_job(pilot.json_bytes(revised_settings))
    revised_run = pilot.prepare_job(_CSV, revised_job)

    assert revised_run.model_digest != original_run.model_digest
    assert revised_run.batch.batch_digest != original_run.batch.batch_digest
    assert revised_run.job_sha256 != original_run.job_sha256
    assert pilot.prepare_job(_CSV, original_job).identities() == original_run.identities()
