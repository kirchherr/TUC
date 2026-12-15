"""Verify the original 0.2.0 candidate offline and stage its wheel and sdist.

Run from a trusted copy of the review. The only external executable is a
digest-pinned GitHub CLI. No login, installation, upload or publishing step.
"""

from __future__ import annotations

import argparse
import io
import json
import os
import stat
import subprocess
import sys
import tempfile
import zipfile
from hashlib import sha256
from pathlib import Path
from typing import Any

SOURCE = "9fb35efc442d75cb0df73beb5025ee89258df978"
RUN = 48736079581
ARTIFACT = 16498177920
ZIP_BYTES = 56367126
ZIP_SHA = "fe0a0782b4683486a68a0b67636fd6bdfe89a87740fc24e508d0968ed6cda36f"
EVIDENCE = Path(__file__).resolve().parents[1] / "docs/evidence/research-candidate-9fb35ef"
INDEX_SHA = "34ce8f2426d41a4e798e5bd256b5db3c8e881b4cddebfaee200f48821f658f47"
CLI_SHA = {
    "nt": "2dba4233aa9e8ae3d4b779ea575d2fcc12641f6ef077fd4febe5e8fb1b895f62",
    "posix": "d7c84653fee9e492ca7da25ba8619635e9d7b6d6d7ce3f1f0e0dea67bb61675c",
}
WHEEL = "tuc-0.2.0-py3-none-any.whl"
SDIST = "tuc-0.2.0.tar.gz"
PACKAGE = "tuc.cdx.json"
OCI = "tuc-source-ingestion-worker.oci.tar"
WORKER = "tuc-source-ingestion-worker.cdx.json"
PROVENANCE = "https://slsa.dev/provenance/v1"
SBOM = "https://cyclonedx.org/bom"
POLICY = {
    WHEEL: ("provenance-bundles.jsonl", PACKAGE),
    SDIST: ("provenance-bundles.jsonl", PACKAGE),
    "tuc-objective-delta-reproduction-kit-v0.zip": ("delta.bundles.jsonl", None),
    "tuc-objective-delta-reproduction-receipt.v0.json": ("delta.bundles.jsonl", None),
    OCI: ("worker.bundles.jsonl", WORKER),
}
CERTIFICATE = {
    "sourceRepositoryIdentifier": "1260144654",
    "sourceRepositoryOwnerIdentifier": "159765997",
    "sourceRepositoryDigest": SOURCE,
    "buildSignerDigest": SOURCE,
    "buildConfigDigest": SOURCE,
    "sourceRepositoryRef": "refs/heads/main",
    "runnerEnvironment": "github-hosted",
    "buildTrigger": "workflow_dispatch",
    "runInvocationURI": f"https://github.com/kirchherr/TUC/actions/runs/{RUN}/attempts/1",
}
MIB = 1024**2


class Rejected(ValueError):
    """Verification did not complete."""


def encoded(value: object) -> bytes:
    return (
        json.dumps(value, sort_keys=True, allow_nan=False, separators=(",", ":")).encode() + b"\n"
    )


def pinned(path: Path, limit: int, digest: str) -> bytes:
    """Read each input once and use exactly those authenticated bytes."""
    path = path.absolute()
    if path.resolve(strict=True) != path:
        raise Rejected("redirected_path")
    info = path.lstat()
    if not stat.S_ISREG(info.st_mode) or not 0 < info.st_size <= limit:
        raise Rejected("file_boundary")
    flags = os.O_RDONLY | getattr(os, "O_NOFOLLOW", 0) | getattr(os, "O_NONBLOCK", 0)
    with os.fdopen(os.open(path, flags | getattr(os, "O_BINARY", 0)), "rb") as stream:
        opened = os.fstat(stream.fileno())
        if not stat.S_ISREG(opened.st_mode) or not os.path.samestat(info, opened):
            raise Rejected("changed_file")
        data = stream.read(limit + 1)
    if len(data) != info.st_size or sha256(data).hexdigest() != digest:
        raise Rejected("evidence_digest_mismatch" if path.parent == EVIDENCE else "digest_mismatch")
    return data


def evidence() -> tuple[dict[str, str], dict[str, bytes]]:
    index = pinned(EVIDENCE / "SHA256SUMS", 8192, INDEX_SHA).decode("ascii").splitlines()
    hashes = {line[66:]: line[:64] for line in index}
    names = {"candidate-artifacts.json", "trusted_root.jsonl"} | {v[0] for v in POLICY.values()}
    data = {n: pinned(EVIDENCE / n, MIB, hashes[n]) for n in names}
    manifest = json.loads(data.pop("candidate-artifacts.json"))
    if (
        manifest["source"],
        manifest["workflow_run"],
        manifest["artifact_id"],
        manifest["transport_sha256"],
    ) != (SOURCE, RUN, ARTIFACT, ZIP_SHA):
        raise Rejected("manifest_identity")
    checksums: dict[str, str] = manifest["checksums"]
    if len(checksums) != 9 or not POLICY.keys() <= checksums.keys():
        raise Rejected("manifest_members")
    return checksums, data


def unpack(raw: bytes, checksums: dict[str, str]) -> dict[str, bytes]:
    """The authenticated ZIP is data only. Never extract archive-specified paths."""
    with zipfile.ZipFile(io.BytesIO(raw)) as archive:
        members = archive.infolist()
        if (
            len(members) != 10
            or set(archive.namelist()) != {*checksums, "SHA256SUMS"}
            or sum(m.file_size for m in members) > 64 * MIB
        ):
            raise Rejected("archive_members")
        files = {}
        for m in members:
            if (
                not stat.S_ISREG(m.external_attr >> 16)
                or m.flag_bits & 1
                or m.orig_filename != m.filename
                or m.file_size <= 0
            ):
                raise Rejected("archive_file")
            blob = archive.read(m)
            if len(blob) != m.file_size:
                raise Rejected("archive_size")
            files[m.filename] = blob
    lines = files.pop("SHA256SUMS").decode("ascii").splitlines()
    if sorted(lines) != sorted(f"{v}  {k}" for k, v in checksums.items()):
        raise Rejected("archive_manifest")
    if any(sha256(files[k]).hexdigest() != v for k, v in checksums.items()):
        raise Rejected("member_digest")
    return files


def verify_statement(
    result: bytes,
    name: str,
    digest: str,
    predicate: str,
    sbom: bytes | None,
) -> None:
    entries = json.loads(result)
    if not isinstance(entries, list) or not 1 <= len(entries) <= 8:
        raise Rejected("attestation_count")
    for entry in entries:
        verification = entry["verificationResult"]
        cert = verification["signature"]["certificate"]
        statement = verification["statement"]
        if (
            any(cert.get(k) != v for k, v in CERTIFICATE.items())
            or not verification["verifiedTimestamps"]
            or statement["predicateType"] != predicate
            or {"name": name, "digest": {"sha256": digest}} not in statement["subject"]
        ):
            raise Rejected("attestation_binding")
        if predicate == SBOM and (
            sbom is None or encoded(statement["predicate"]) != encoded(json.loads(sbom))
        ):
            raise Rejected("signed_sbom")


def verify_all(
    scratch: Path,
    binary: bytes,
    bundles: dict[str, bytes],
    inputs: dict[str, bytes],
) -> dict[str, bytes]:
    gh = scratch / ("gh.exe" if os.name == "nt" else "gh")
    gh.write_bytes(binary)
    gh.chmod(0o700)
    for name, blob in bundles.items():
        (scratch / name).write_bytes(blob)
    env = {
        "PATH": os.defpath,
        "HOME": str(scratch),
        "GH_CONFIG_DIR": str(scratch / "config"),
        "GH_HOST": "github.com",
        "GH_PROMPT_DISABLED": "1",
        "GH_NO_UPDATE_NOTIFIER": "1",
        "GH_NO_EXTENSION_UPDATE_NOTIFIER": "1",
        "XDG_CACHE_HOME": str(scratch / "cache"),
    }
    if os.name == "nt":
        env.update(SYSTEMROOT=os.environ["SYSTEMROOT"], LOCALAPPDATA=str(scratch / "cache"))
    checks = {}
    for name, (bundle, sbom) in POLICY.items():
        (scratch / name).write_bytes(inputs[name])
        for predicate in (PROVENANCE, SBOM) if sbom else (PROVENANCE,):
            result = subprocess.run(
                [
                    str(gh),
                    "attestation",
                    "verify",
                    name,
                    "--bundle",
                    bundle,
                    "--custom-trusted-root",
                    "trusted_root.jsonl",
                    "--repo",
                    "kirchherr/TUC",
                    "--signer-workflow",
                    "kirchherr/TUC/.github/workflows/research-release-candidate.yml",
                    "--signer-digest",
                    SOURCE,
                    "--source-digest",
                    SOURCE,
                    "--source-ref",
                    "refs/heads/main",
                    "--predicate-type",
                    predicate,
                    "--cert-oidc-issuer",
                    "https://token.actions.githubusercontent.com",
                    "--deny-self-hosted-runners",
                    "--format",
                    "json",
                ],
                cwd=scratch,
                env=env,
                stdin=subprocess.DEVNULL,
                capture_output=True,
                timeout=90,
            )
            if result.returncode or not 0 < len(result.stdout) <= MIB:
                raise Rejected("attestation_verification")
            verify_statement(
                result.stdout,
                name,
                sha256(inputs[name]).hexdigest(),
                predicate,
                inputs[sbom] if sbom else None,
            )
            kind = "sbom" if predicate == SBOM else "provenance"
            checks[f"{name}.{kind}.json"] = result.stdout
    if len(checks) != 8:
        raise Rejected("missing_attestations")
    return checks


def stage(archive: Path, verifier: Path, output: Path) -> dict[str, Any]:
    if (
        not output.is_absolute()
        or output.parent.resolve(strict=True) != output.parent
        or output.exists()
        or output.is_symlink()
    ):
        raise Rejected("output_boundary")
    checksums, bundles = evidence()
    inputs = unpack(pinned(archive, ZIP_BYTES, ZIP_SHA), checksums)
    binary = pinned(verifier, 128 * MIB, CLI_SHA[os.name])
    with tempfile.TemporaryDirectory(prefix="tuc-signatures-") as work:
        checks = verify_all(Path(work), binary, bundles, inputs)
    receipt = {
        "schema_version": "tuc.candidate_delivery.v0",
        "status": "PASS",
        "source": SOURCE,
        "run": RUN,
        "artifact": ARTIFACT,
        "archive_sha256": ZIP_SHA,
        "wheel_sha256": checksums[WHEEL],
        "sdist_sha256": checksums[SDIST],
        "evidence_index_sha256": INDEX_SHA,
        "verifier_sha256": CLI_SHA[os.name],
        "artifact_checksums": len(inputs),
        "signature_checks": len(checks),
        "independent_operator_acceptance": False,
        "package_publication_performed": False,
    }
    output.mkdir(mode=0o700)
    attestations = output / "verified-attestations"
    attestations.mkdir()
    for name, data in checks.items():
        with (attestations / name).open("xb") as target:
            target.write(data)
    dist = output / "distributions"
    dist.mkdir()
    for name in (WHEEL, SDIST):
        with (dist / name).open("xb") as target:
            target.write(inputs[name])
    with (output / "delivery.json").open("xb") as target:
        target.write(encoded(receipt))
    return receipt


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--archive", required=True, type=Path)
    parser.add_argument("--gh", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    try:
        receipt = stage(args.archive, args.gh, args.output)
    except (
        OSError,
        ValueError,
        TypeError,
        KeyError,
        AttributeError,
        subprocess.SubprocessError,
        zipfile.BadZipFile,
    ) as exc:
        reason = str(exc) if isinstance(exc, Rejected) else type(exc).__name__
        sys.stdout.buffer.write(encoded({"status": "REJECTED", "reason": reason}))
        return 1
    sys.stdout.buffer.write(encoded(receipt))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
