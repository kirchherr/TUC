"""Import a bounded measurement CSV and run the installed TUC CPU batch CLI."""

from __future__ import annotations

import argparse
import csv
import io
import json
import math
import os
import re
import stat
import struct
import sys
import tempfile
from contextlib import redirect_stderr, redirect_stdout
from dataclasses import dataclass
from datetime import UTC, datetime
from decimal import Decimal, InvalidOperation
from hashlib import sha256
from importlib.metadata import PackageNotFoundError, version
from pathlib import Path
from typing import TypeGuard, cast

from tuc.bounded_cpu_application_cli import cpu_bindings
from tuc.bounded_cpu_application_cli import main as cpu_app
from tuc.compiler.bounded_c11_application import prepare_bounded_c11_application
from tuc.compiler.bounded_cpu_batch import (
    BATCH_SCHEMA_VERSION,
    MAX_BATCH_REQUESTS,
    BoundedCPUBatch,
    batch_from_json,
)
from tuc.compiler.bounded_cpu_json import source_intent_from_json
from tuc.compiler.bounded_cpu_model import (
    MAX_MODEL_JSON_BYTES,
    MODEL_SCHEMA_VERSION,
    expand_model_batch,
    model_from_json,
)

_PROFILE_SCHEMA = "tuc.measurement_pilot_profile.v0"
_SETTINGS_SCHEMA = "tuc.measurement_pilot_settings.v0"
_JOB_SCHEMA = "tuc.measurement_pilot_job.v0"
_FORMAT_FIELDS = ("id_column", "delimiter", "decimal_mark")
_PROFILE_FIELDS = {"schema_version", "model_digest", "feature_columns", *_FORMAT_FIELDS}
_SETTINGS_FIELDS = {"schema_version", "features", "bias", *_FORMAT_FIELDS}
_JOB_FIELDS = {"schema_version", "model", "profile"}
_MAX_PROFILE_BYTES = 4096
_MAX_JOB_BYTES = 64 * 1024
_MAX_CSV_BYTES = 256 * 1024
_MAX_COLUMNS = 64
_DIGEST = re.compile(r"[0-9a-f]{64}")
_NUMBER = re.compile(r"[+-]?(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)(?:[eE][+-]?[0-9]+)?")


class PilotError(ValueError):
    def __init__(self, message: str, *, exit_code: int = 2) -> None:
        super().__init__(message)
        self.exit_code = exit_code


@dataclass(frozen=True)
class Profile:
    model_digest: str
    id_column: str
    feature_columns: tuple[str, ...]
    delimiter: str
    decimal_mark: str


@dataclass(frozen=True)
class PreparedRun:
    model_data: bytes
    batch_data: bytes
    model_digest: str
    profile_sha256: str
    csv_sha256: str
    measurements: tuple[str, ...]
    batch: BoundedCPUBatch
    job_sha256: str | None = None

    def identities(self) -> dict[str, str]:
        identity = {
            "csv_sha256": self.csv_sha256,
            "profile_sha256": self.profile_sha256,
            "model_sha256": sha256(self.model_data).hexdigest(),
            "model_digest": self.model_digest,
            "program_digest": self.batch.program_digest,
            "batch_digest": self.batch.batch_digest,
        }
        if self.job_sha256 is not None:
            identity["job_sha256"] = self.job_sha256
        return identity


def read_file(path: Path, limit: int, label: str) -> bytes:
    flags = os.O_RDONLY | getattr(os, "O_NONBLOCK", 0) | getattr(os, "O_NOFOLLOW", 0)
    flags |= getattr(os, "O_BINARY", 0)
    try:
        with os.fdopen(os.open(path, flags), "rb") as source:
            if not stat.S_ISREG(os.fstat(source.fileno()).st_mode):
                raise PilotError(f"{label} must be a regular file")
            data = source.read(limit + 1)
    except OSError:
        raise PilotError(f"Cannot read {label}") from None
    if not data or len(data) > limit:
        raise PilotError(f"{label} is empty or exceeds {limit} bytes")
    return data


def unique_fields(pairs: list[tuple[str, object]]) -> dict[str, object]:
    result: dict[str, object] = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("Duplicate JSON field")
        result[key] = value
    return result


def json_bytes(data: object) -> bytes:
    return (json.dumps(data, ensure_ascii=True, allow_nan=False, indent=2) + "\n").encode("ascii")


def valid_label(value: object) -> TypeGuard[str]:
    return (
        isinstance(value, str) and 1 <= len(value) <= 128 and value.isprintable()
        and value == value.strip()
    )


def document(
    data: bytes, schema: str, fields: set[str], label: str, *, decimals: bool = False,
) -> dict[str, object]:
    try:
        raw = json.loads(
            data.decode("utf-8-sig"), object_pairs_hook=unique_fields,
            parse_float=Decimal if decimals else float,
            parse_int=Decimal if decimals else int,
        )
    except (ValueError, InvalidOperation, RecursionError):
        raise PilotError(f"{label} must be UTF-8 JSON with unique fields") from None
    if type(raw) is not dict or set(raw) != fields or raw["schema_version"] != schema:
        raise PilotError(f"{label} does not match {schema}")
    return cast(dict[str, object], raw)


def parse_profile(data: bytes) -> Profile:
    raw = document(data, _PROFILE_SCHEMA, _PROFILE_FIELDS, "Profile")
    columns = raw["feature_columns"]
    identifier = raw["id_column"]
    delimiter = raw["delimiter"]
    decimal_mark = raw["decimal_mark"]
    digest = raw["model_digest"]
    if (
        not isinstance(digest, str) or _DIGEST.fullmatch(digest) is None
        or not valid_label(identifier)
        or type(columns) is not list or len(columns) != 4
        or not all(valid_label(column) for column in columns)
        or len(set(columns)) != 4 or identifier in columns
        or not isinstance(delimiter, str) or delimiter not in (",", ";", "\t")
        or not isinstance(decimal_mark, str) or decimal_mark not in (".", ",")
    ):
        raise PilotError("Profile needs a model digest, an ID column and four unique features")
    return Profile(digest, identifier, tuple(columns), delimiter, decimal_mark)


def fp32_number(text: str, reason: str) -> float:
    if len(text) > 64 or _NUMBER.fullmatch(text) is None:
        raise PilotError(reason)
    try:
        value = struct.unpack("<f", struct.pack("<f", float(text)))[0]
        if math.isfinite(value) and (value != 0.0 or Decimal(text).is_zero()):
            return float(value)
    except (OverflowError, InvalidOperation):
        pass
    raise PilotError(reason)


def number_from_cell(cell: str, decimal_mark: str, record: int, index: int) -> float:
    text = cell.strip(" \t")
    reason = f"CSV record {record}, feature {index} needs a finite FP32 number"
    if decimal_mark == "," and "." in text:
        raise PilotError(reason)
    return fp32_number(text.replace(decimal_mark, "."), reason)


def setup_job(settings_data: bytes) -> bytes:
    settings = document(
        settings_data, _SETTINGS_SCHEMA, _SETTINGS_FIELDS, "Settings", decimals=True,
    )
    features, bias = settings["features"], settings["bias"]
    if type(features) is not list or len(features) != 4 or not isinstance(bias, Decimal):
        raise PilotError("Settings need four features and a numeric bias")
    columns = []
    weights = []
    for index, feature in enumerate(features, 1):
        if (
            type(feature) is not dict or set(feature) != {"column", "weight"}
            or not isinstance(feature["weight"], Decimal)
        ):
            raise PilotError(f"Settings feature {index} needs a column and a numeric weight")
        columns.append(feature["column"])
        weights.append(fp32_number(str(feature["weight"]), f"Settings weight {index} exceeds FP32"))
    graph = {
        "schema_version": "source_intent.v0",
        "name": "measurement_score",
        "tensors": [
            {"name": "x", "shape": [1, 4]}, {"name": "weight", "shape": [4, 1]},
            {"name": "bias", "shape": [1]}, {"name": "projection", "shape": [1, 1]},
            {"name": "y", "shape": [1, 1]},
        ],
        "operations": [
            {"name": "project", "family": "matmul", "inputs": ["x", "weight"],
             "outputs": ["projection"]},
            {"name": "add_bias", "family": "elementwise", "inputs": ["projection", "bias"],
             "outputs": ["y"], "attributes": {"elementwise_kind": "add"}},
        ],
        "returns": [{"public_name": "score", "tensor_name": "y", "required": True}],
    }
    model = model_from_json(json_bytes({
        "schema_version": MODEL_SCHEMA_VERSION, "graph": graph,
        "parameters": {"weight": weights, "bias": [fp32_number(str(bias), "Bias exceeds FP32")]},
    }))
    profile = {
        "schema_version": _PROFILE_SCHEMA, "model_digest": model.model_digest,
        "feature_columns": columns, **{field: settings[field] for field in _FORMAT_FIELDS},
    }
    return json_bytes({
        "schema_version": _JOB_SCHEMA, "model": json.loads(model.model_json), "profile": profile,
    })


def parse_csv(data: bytes, profile: Profile) -> tuple[tuple[str, ...], bytes]:
    try:
        decoded = data.decode("utf-8-sig")
        reader = csv.reader(
            io.StringIO(decoded, newline=""), delimiter=profile.delimiter, strict=True,
        )
        header = next(reader, [])
        if (
            not 1 <= len(header) <= _MAX_COLUMNS
            or not all(valid_label(column) for column in header) or len(set(header)) != len(header)
        ):
            raise PilotError("CSV needs a header with distinct column names")
        required = (profile.id_column, *profile.feature_columns)
        if any(column not in header for column in required):
            raise PilotError("CSV is missing a column listed in the profile")
        id_column = header.index(profile.id_column)
        indices = tuple(header.index(column) for column in profile.feature_columns)
        identifiers: list[str] = []
        requests: list[dict[str, object]] = []
        for record, row in enumerate(reader, 1):
            if record > MAX_BATCH_REQUESTS:
                raise PilotError(f"CSV has more than {MAX_BATCH_REQUESTS} records")
            if len(row) != len(header):
                raise PilotError(f"CSV record {record} has the wrong number of columns")
            identifier = row[id_column]
            if not valid_label(identifier) or identifier in identifiers:
                raise PilotError(f"CSV record {record} needs a unique, printable measurement ID")
            identifiers.append(identifier)
            values = [
                number_from_cell(row[column], profile.decimal_mark, record, feature)
                for feature, column in enumerate(indices, 1)
            ]
            requests.append({"id": f"row_{record:02d}", "inputs": {"x": values}})
    except (UnicodeError, csv.Error):
        raise PilotError("Cannot parse the CSV as UTF-8 with the selected delimiter") from None
    if not requests:
        raise PilotError("CSV needs at least one measurement record")
    batch = {"schema_version": BATCH_SCHEMA_VERSION, "requests": requests}
    return tuple(identifiers), json_bytes(batch)


def prepare_data(
    csv_data: bytes, profile_data: bytes, model_data: bytes, *, job_sha256: str | None = None,
) -> PreparedRun:
    profile = parse_profile(profile_data)
    model = model_from_json(model_data)
    if model.model_digest != profile.model_digest:
        raise PilotError("The model digest differs from the profile")
    module = source_intent_from_json(model.graph_json)
    bindings = cpu_bindings(softmax=any(op.family == "softmax" for op in module.operations))
    application = prepare_bounded_c11_application(module, bindings)
    manifest = json.loads(application.application_json)
    shapes = {port["public_name"]: port["shape"] for port in manifest["inputs"]}
    outputs = {port["public_name"]: port["shape"] for port in manifest["outputs"]}
    if model.variable_inputs != ("x",) or shapes.get("x") != [1, 4] or outputs != {"score": [1, 1]}:
        raise PilotError("Model needs input x with shape 1x4 and one score with shape 1x1")
    measurements, batch_data = parse_csv(csv_data, profile)
    expanded = expand_model_batch(model_data, batch_data)
    batch = batch_from_json(module, bindings, application, expanded)
    return PreparedRun(
        model_data, batch_data, model.model_digest, sha256(profile_data).hexdigest(),
        sha256(csv_data).hexdigest(), measurements, batch, job_sha256,
    )


def prepare(source: Path, profile_path: Path, model_path: Path) -> PreparedRun:
    return prepare_data(
        read_file(source, _MAX_CSV_BYTES, "measurement CSV"),
        read_file(profile_path, _MAX_PROFILE_BYTES, "profile"),
        read_file(model_path, MAX_MODEL_JSON_BYTES, "model"),
    )


def prepare_job(source: Path, job_data: bytes) -> PreparedRun:
    job = document(job_data, _JOB_SCHEMA, _JOB_FIELDS, "Job")
    return prepare_data(
        read_file(source, _MAX_CSV_BYTES, "measurement CSV"),
        json_bytes(job["profile"]),
        json_bytes(job["model"]),
        job_sha256=sha256(job_data).hexdigest(),
    )


def checked_results(stdout: str, run: PreparedRun) -> list[dict[str, object]]:
    try:
        payload = json.loads(stdout, object_pairs_hook=unique_fields)
        expected = {
            "schema_version": "tuc.bounded_cpu_model_batch_cli.v0",
            "action": "run-model-batch",
            "model_digest": run.model_digest,
            "program_digest": run.batch.program_digest,
            "batch_digest": run.batch.batch_digest,
        }
        fields = {*expected, "results", "native_execution_observed"}
        if (
            type(payload) is not dict or set(payload) != fields
            or any(payload[key] != value for key, value in expected.items())
            or payload["native_execution_observed"] is not True
            or type(payload["results"]) is not list
            or len(payload["results"]) != len(run.measurements)
        ):
            raise ValueError
        results = []
        for item, request, measurement in zip(
            payload["results"], run.batch.requests, run.measurements, strict=True,
        ):
            if (
                type(item) is not dict or set(item) != {"id", "request_digest", "outputs"}
                or item["id"] != request.request_id
                or item["request_digest"] != request.request_digest
                or type(item["outputs"]) is not dict or set(item["outputs"]) != {"score"}
            ):
                raise ValueError
            values = item["outputs"]["score"]
            if type(values) is not list or len(values) != 1 or type(values[0]) is not float:
                raise ValueError
            if not math.isfinite(values[0]):
                raise ValueError
            results.append({
                "measurement_id": measurement, "request_id": request.request_id,
                "request_digest": request.request_digest, "score": values[0],
            })
        return results
    except (ValueError, RecursionError):
        raise PilotError("TUC returned a mismatched batch result", exit_code=1) from None


def execute(run: PreparedRun) -> list[dict[str, object]]:
    with tempfile.TemporaryDirectory(prefix="tuc-measurements-") as directory:
        root = Path(directory).resolve()
        model = root / "model.json"
        batch = root / "batch.json"
        workspace = root / "workspace"
        model.write_bytes(run.model_data)
        batch.write_bytes(run.batch_data)
        workspace.mkdir(mode=0o700)
        stdout, stderr = io.StringIO(), io.StringIO()
        with redirect_stdout(stdout), redirect_stderr(stderr):
            status = cpu_app([
                "run-model-batch", str(model), "--batch", str(batch), "--workspace", str(workspace),
            ])
        if status != 0:
            diagnostic = stderr.getvalue().strip()
            if re.fullmatch(r"tuc-cpu-app: [a-z0-9_]+", diagnostic) is None:
                diagnostic = "TUC batch execution failed"
            raise PilotError(diagnostic, exit_code=1 if status != 2 else 2)
        return checked_results(stdout.getvalue(), run)


def publish(path: Path, result: bytes) -> None:
    temporary: Path | None = None
    try:
        with tempfile.NamedTemporaryFile(
            dir=path.parent, prefix=".tuc-result-", delete=False,
        ) as file:
            temporary = Path(file.name)
            file.write(result)
            file.flush()
            os.fsync(file.fileno())
        # Publish a completed file without replacing another run's result.
        if os.name == "nt":
            os.rename(temporary, path)
        else:
            os.link(temporary, path)
    except FileExistsError:
        raise PilotError("The output file already exists", exit_code=1) from None
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)


def destination(path: Path) -> Path:
    if not path.parent.is_dir():
        raise PilotError("The output directory must already exist")
    if os.path.lexists(path):
        raise PilotError("The output file already exists")
    return path


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    setup = commands.add_parser("setup", help="Create a validated linear scoring job")
    setup.add_argument("measurements", type=Path)
    setup.add_argument("--settings", required=True, type=Path)
    setup.add_argument("--output", required=True, type=Path)
    for action in ("check", "run"):
        command = commands.add_parser(action)
        command.add_argument("measurements", type=Path)
        source = command.add_mutually_exclusive_group(required=True)
        source.add_argument("--job", type=Path)
        source.add_argument("--model", type=Path)
        command.add_argument("--profile", type=Path)
        if action == "run":
            command.add_argument("--output", required=True, type=Path)
    args = parser.parse_args(argv)
    if args.action != "setup" and (args.profile is None) != (args.model is None):
        parser.error("--model and --profile must be used together")
    try:
        if args.action == "setup":
            output = destination(args.output)
            job = setup_job(read_file(args.settings, _MAX_PROFILE_BYTES, "settings"))
            prepare_job(args.measurements, job)
            publish(output, job)
            return 0
        if args.job is None:
            run = prepare(args.measurements, args.profile, args.model)
        else:
            run = prepare_job(args.measurements, read_file(args.job, _MAX_JOB_BYTES, "job"))
        identity = run.identities()
        if args.action == "check":
            sys.stdout.write(json_bytes({
                "schema_version": "tuc.measurement_pilot_check.v0",
                "records": len(run.measurements),
                **identity,
            }).decode("ascii"))
            return 0
        output = destination(args.output)
        tuc_version = version("tuc")
        results = execute(run)
        publish(output, json_bytes({
            "schema_version": "tuc.measurement_pilot_result.v0", "tuc_version": tuc_version,
            "completed_at": datetime.now(UTC).isoformat(), **identity, "results": results,
        }))
        return 0
    except PilotError as error:
        print(f"measurement-pilot: {error}", file=sys.stderr)
        return error.exit_code
    except PackageNotFoundError:
        print("measurement-pilot: native execution needs the installed TUC wheel", file=sys.stderr)
        return 2
    except OSError:
        print("measurement-pilot: result or workspace unavailable", file=sys.stderr)
        return 1
    except (ValueError, TypeError, RecursionError):
        print("measurement-pilot: TUC rejected the model or input", file=sys.stderr)
        return 2
    except KeyboardInterrupt:
        print("measurement-pilot: interrupted", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
