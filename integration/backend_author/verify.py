"""Reproduce an author's JSON package with the installed TUC 0.2.0 public contract."""

from __future__ import annotations

import json
import os
import stat
import subprocess
import sys
import sysconfig
from hashlib import sha256
from importlib.metadata import version
from itertools import product
from pathlib import Path
from tempfile import TemporaryDirectory

LIMIT = 64 * 1024
API = "tuc.backend_integration_public_api.v0"
MODULES_SHA256 = "7ce7896ea37aa8e501e11881122e8c70bbb311111eeca2a1636bd3957da9bfb9"
OPERATIONS = ("elementwise", "matmul", "reduction", "softmax")
LAYOUTS = ("blocked", "column_major", "row_major", "unknown", "vector")
USAGE = "usage: python -I verify.py PACKAGE.json [--check RECEIPT.json]"


class Rejection(Exception):
    """Only fixed messages may cross the command boundary."""


def snapshot(path: Path) -> bytes:
    """Read a single bounded regular file once, including for CLI and API comparison."""
    if path.suffix != ".json" or ".." in path.parts or any(p.is_symlink() for p in path.parents):
        raise Rejection("expected a regular JSON file")
    if not stat.S_ISREG(path.lstat().st_mode):
        raise Rejection("expected a regular JSON file")
    flags = os.O_RDONLY | os.O_NONBLOCK | os.O_NOFOLLOW
    with os.fdopen(os.open(path, flags), "rb") as stream:
        info = os.fstat(stream.fileno())
        if not stat.S_ISREG(info.st_mode) or not 0 < info.st_size <= LIMIT:
            raise Rejection("invalid JSON file size")
        data = stream.read(LIMIT + 1)
        if len(data) != info.st_size:
            raise Rejection("file changed while reading")
        return data


def modules_digest(site: Path) -> str:
    """Hash the installed Python sources using the wheel's relative names and LF lines."""
    digest = sha256()
    for path in sorted((site / "tuc").rglob("*.py"), key=lambda p: p.as_posix()):
        if path.is_symlink() or not path.is_file():
            raise Rejection("unexpected TUC installation")
        name = path.relative_to(site).as_posix()
        digest.update(f"{sha256(path.read_bytes()).hexdigest()}  {name}\n".encode())
    return digest.hexdigest()


def installed_contract():
    if sys.platform != "linux" or not sys.flags.isolated or sys.prefix == sys.base_prefix:
        raise Rejection("use python -I in a clean Linux virtual environment")
    site = Path(sysconfig.get_path("purelib")).resolve()
    cli = Path(sysconfig.get_path("scripts")) / "tuc-backend-verify"
    if (
        not site.is_relative_to(Path(sys.prefix).resolve())
        or version("tuc") != "0.2.0"
        or modules_digest(site) != MODULES_SHA256
        or cli.is_symlink()
        or not cli.is_file()
    ):
        raise Rejection("expected the TUC 0.2.0 wheel and console script")

    from tuc import integration

    if (
        Path(integration.__file__).resolve() != site / "tuc/integration.py"
        or integration.BACKEND_INTEGRATION_PUBLIC_API_VERSION != API
    ):
        raise Rejection("unexpected TUC public API")
    return integration.dump_verified_backend_package, cli


def check_console(cli: Path, package: Path, expected: bytes | None) -> None:
    result = subprocess.run(
        [sys.executable, "-I", "-B", str(cli), package.name],
        cwd=package.parent,
        env={"PATH": "/usr/bin:/bin", "LC_ALL": "C.UTF-8", "OPENBLAS_NUM_THREADS": "1"},
        stdin=subprocess.DEVNULL,
        capture_output=True,
        timeout=30,
        check=False,
    )
    wanted = (
        (0, expected, b"")
        if expected is not None
        else (2, b"", b"tuc-backend-verify: package rejected\n")
    )
    if (result.returncode, result.stdout, result.stderr) != wanted:
        raise Rejection("installed CLI and API disagree")


def grid(manifest: dict) -> list[dict]:
    """Independently predict the v0 registry's operation-first diagnostic order."""
    cases = []
    for op, layout in product(OPERATIONS, LAYOUTS):
        if op not in manifest["supported_ops"]:
            reason = "unsupported_operation_kind"
        elif layout not in manifest.get("supported_layouts", ["row_major"]):
            reason = "unsupported_layout"
        else:
            reason = "accepted"
        cases.append(
            {
                "case_id": f"probe_{op}_{layout}",
                "operation_kind": op,
                "layout": layout,
                "expected_supported": reason == "accepted",
                "expected_reason": reason,
            }
        )
    return cases


def encode(value: dict) -> bytes:
    return (json.dumps(value, sort_keys=True, indent=2, allow_nan=False) + "\n").encode()


def verified_report(dump, path: Path) -> str:
    try:
        return dump(path)
    except TypeError as error:
        # A v0 case has no axis. A later positive softmax case can pass
        # the initial support check and fail only when moved to the front.
        if str(error).endswith("softmax axis must be an integer"):
            raise Rejection("TUC 0.2.0 cannot plan softmax through the v0 package") from error
        raise
    except ValueError as error:
        if str(error).endswith("planning_assignment_mismatch"):
            raise Rejection("planning assignment failed, check row_major support") from error
        raise


def inspect_plans(package: dict, original: dict, path: Path, dump) -> tuple[list, list]:
    """Separate support diagnostics from the layouts that v0 can actually plan."""
    cases = grid(package["capability_manifest"])
    if original["backend_name"] == "reference-cpu":
        raise Rejection("backend name collides with the TUC fallback")
    plans = []
    diagnostics = []
    for case in cases:
        # The v0 movement estimator sets row_major before partitioning. Other
        # layouts can have support diagnostics but no layout-specific plan proof.
        if not case["expected_supported"] or case["layout"] != "row_major":
            continue
        ordered = [case, *(other for other in cases if other is not case)]
        path.write_bytes(encode({**package, "conformance_cases": ordered}))
        report = json.loads(verified_report(dump, path))
        probe = report["planning_probe"]
        if (
            report["capability_manifest_digest"] != original["capability_manifest_digest"]
            or probe["operation_name"] != case["case_id"]
            or probe["operation_kind"] != case["operation_kind"]
            or probe["assigned_backend"] != original["backend_name"]
            or probe["assignment_matched"] is not True
        ):
            raise Rejection("compiler assignment mismatch")
        plans.append(
            {
                **probe,
                "layout": case["layout"],
                "probe_package_digest": report["package_digest"],
            }
        )
        for result, wanted in zip(report["case_results"], ordered, strict=True):
            if (
                result["case_id"] != wanted["case_id"]
                or result["operation_kind"] != wanted["operation_kind"]
                or result["layout"] != wanted["layout"]
                or result["observed_reason"] != wanted["expected_reason"]
                or result["observed_supported"] is not wanted["expected_supported"]
            ):
                raise Rejection("capability diagnostics mismatch")
            if len(plans) == 1:
                diagnostics.append(
                    {
                        "operation_kind": result["operation_kind"],
                        "layout": result["layout"],
                        "reason": result["observed_reason"],
                    }
                )
    if not plans:
        raise Rejection("no supported row_major planning case")
    return diagnostics, plans


def negative_checks(package: dict, path: Path, dump, cli: Path) -> list[str]:
    """Require the installed verifier to reject single changes to valid input."""
    manifest = package["capability_manifest"]
    cases = package["conformance_cases"]
    negative = next(case for case in cases if not case["expected_supported"])
    wrong = (
        "unsupported_layout"
        if negative["expected_reason"] == "unsupported_operation_kind"
        else "unsupported_operation_kind"
    )
    changed = [{**case, "expected_reason": wrong} if case is negative else case for case in cases]
    controls = {
        "execution_permission": {**package, "execution_permission": True},
        "backend_code": {**package, "backend_code_included": True},
        "plugin_field": {**package, "capability_manifest": {**manifest, "entry_point": "blocked"}},
        "unknown_schema": {**package, "schema_version": "unsupported"},
        "wrong_diagnostic": {**package, "conformance_cases": changed},
    }
    mutations = {
        key: json.dumps(value, separators=(",", ":")).encode() for key, value in controls.items()
    }
    mutations["duplicate_key"] = (
        b'{"execution_permission":false,' + json.dumps(package)[1:].encode()
    )
    for label, raw in mutations.items():
        if len(raw) > LIMIT:
            raise Rejection("control exceeds package limit")
        path.write_bytes(raw)
        try:
            dump(path)
        except ValueError:
            if label == "execution_permission":
                check_console(cli, path, None)
        else:
            raise Rejection("negative control unexpectedly passed")
    return list(mutations)


def reproduce(raw: bytes, root: Path, dump, cli: Path) -> bytes:
    # Feed the exact bytes to TUC before decoding. Pre-parsing could hide duplicate keys.
    path = root / "package.json"
    path.write_bytes(raw)
    try:
        api = verified_report(dump, path).encode()
    except (ValueError, RecursionError, OverflowError) as error:
        raise Rejection("package rejected by TUC") from error
    check_console(cli, path, api)
    report = json.loads(api)
    package = json.loads(raw)
    diagnostics, plans = inspect_plans(package, report, root / "probe.json", dump)
    receipt = encode(
        {
            "schema_version": "tuc.backend_author_receipt.v0",
            "tuc_version": "0.2.0",
            "public_api": API,
            "installed_modules_sha256": MODULES_SHA256,
            "package_file_sha256": sha256(raw).hexdigest(),
            "api_and_cli_sha256": sha256(api).hexdigest(),
            "original_report": report,
            "support_diagnostics": diagnostics,
            "planning_probes": plans,
            "rejected_controls": negative_checks(package, root / "control.json", dump, cli),
            "independent_authorship_verified": False,
        }
    )
    if len(receipt) > LIMIT:
        raise Rejection("receipt too large")
    return receipt


def main(args: list[str]) -> int:
    if args == ["--help"]:
        print(USAGE)
        return 0
    replay = len(args) == 3 and args[1] == "--check"
    if len(args) != 1 and not replay:
        print(USAGE, file=sys.stderr)
        return 2
    try:
        dump, cli = installed_contract()
        raw = snapshot(Path(args[0]))
        expected = snapshot(Path(args[2])) if replay else None
        with TemporaryDirectory(prefix="tuc-author-") as directory:
            result = reproduce(raw, Path(directory), dump, cli)
        if replay:
            if expected != result:
                raise Rejection("receipt mismatch")
            print("PASS - receipt reproduced")
        else:
            sys.stdout.buffer.write(result)
        return 0
    except Rejection as error:
        print(error, file=sys.stderr)
    except (
        OSError,
        ImportError,
        ValueError,
        TypeError,
        KeyError,
        RuntimeError,
        OverflowError,
        subprocess.SubprocessError,
    ):
        print("backend verification failed", file=sys.stderr)
    return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
