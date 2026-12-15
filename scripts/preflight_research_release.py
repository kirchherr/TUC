"""Verify and stage a reviewed TUC research candidate for a publication rehearsal."""

import argparse
import json
import os
import re
import stat
import subprocess
import tempfile
import urllib.error
import urllib.request
import zipfile
from hashlib import sha256
from io import BytesIO
from pathlib import Path

REPO = "kirchherr/TUC"
REPOSITORY_ID = 1260144654
OWNER_ID = 159765997
WORKFLOW = f"{REPO}/.github/workflows/research-release-candidate.yml"
ISSUER = "https://token.actions.githubusercontent.com"
PROVENANCE = "https://slsa.dev/provenance/v1"
SBOM = "https://cyclonedx.org/bom"
WHEEL = "tuc-0.2.0-py3-none-any.whl"
SDIST = "tuc-0.2.0.tar.gz"
KIT = "tuc-objective-delta-reproduction-kit-v0.zip"
DELTA = "tuc-objective-delta-reproduction-receipt.v0.json"
OCI = "tuc-source-ingestion-worker.oci.tar"
PACKAGE_SBOM = "tuc.cdx.json"
WORKER_SBOM = "tuc-source-ingestion-worker.cdx.json"
FILES = frozenset(
    (
        WHEEL,
        SDIST,
        KIT,
        DELTA,
        OCI,
        PACKAGE_SBOM,
        WORKER_SBOM,
        "tuc-source-ingestion-worker.oci-verification.json",
        "tuc-source-ingestion-worker.research-attestation-verification.json",
    )
)
VERIFIER_VERSION = "2.106.1"
GH = {
    "nt": "2dba4233aa9e8ae3d4b779ea575d2fcc12641f6ef077fd4febe5e8fb1b895f62",
    "posix": "d7c84653fee9e492ca7da25ba8619635e9d7b6d6d7ce3f1f0e0dea67bb61675c",
}
HEX = re.compile(r"[a-f0-9]{64}")
COMMIT = re.compile(r"[a-f0-9]{40}")
MAX_ARCHIVE = 64 * 1024**2
MAX_JSON = 1024**2
SOURCE = "9fb35efc442d75cb0df73beb5025ee89258df978"
M0_HEAD = "dffcd7c6b7715bc01a07c49eaa4a96c5ae882823"
M0_MERGE = "d8f40b865ba1dc386351e1ef654741b08e349a2b"
M1_HEAD = "dcf0da10f3d31c765676a0adb5c80212f68145e0"
M1_TREE = "7e14734cc6d4a63fae800ea53218b06d149ba503"
M1_ARTIFACT = "8b00f74b0b627e9d25d45a774c3c3221b40e25ff811ffac3c0e6537bb9edd04a"
CANDIDATE_HASH = "fe0a0782b4683486a68a0b67636fd6bdfe89a87740fc24e508d0968ed6cda36f"


class Rejected(ValueError):
    """The selected candidate or policy did not pass preflight."""


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


def encoded(value):
    return (json.dumps(value, sort_keys=True, indent=2, ensure_ascii=True) + "\n").encode("ascii")


def read_regular(path, limit):
    resolved = path.resolve(strict=True)
    if path.absolute() != resolved:
        raise Rejected("input_path")
    info = path.lstat()
    if not stat.S_ISREG(info.st_mode) or not 0 < info.st_size <= limit:
        raise Rejected("input_file")
    flags = os.O_RDONLY | getattr(os, "O_NOFOLLOW", 0) | getattr(os, "O_NONBLOCK", 0)
    flags |= getattr(os, "O_BINARY", 0)
    with os.fdopen(os.open(path, flags), "rb") as stream:
        opened = os.fstat(stream.fileno())
        if not stat.S_ISREG(opened.st_mode) or (opened.st_dev, opened.st_ino, opened.st_size) != (
            info.st_dev,
            info.st_ino,
            info.st_size,
        ):
            raise Rejected("input_changed")
        data = stream.read(limit + 1)
    if len(data) != info.st_size:
        raise Rejected("input_changed")
    return data


def unique_pairs(items):
    result = {}
    for key, value in items:
        if key in result:
            raise Rejected("duplicate_json_field")
        result[key] = value
    return result


def read_pin(path):
    pin = json.loads(read_regular(path, MAX_JSON), object_pairs_hook=unique_pairs)
    if type(pin) is not dict or set(pin) != {
        "schema",
        "source",
        "run",
        "artifact",
        "archive_bytes",
        "archive_sha256",
        "bundles_sha256",
        "checksums",
        "acceptance",
    }:
        raise Rejected("pin_fields")
    if (
        pin["schema"] != "tuc.research_release_pin.v0"
        or not COMMIT.fullmatch(pin["source"])
        or any(type(pin[k]) is not int or pin[k] < 1 for k in ("run", "artifact", "archive_bytes"))
        or pin["archive_bytes"] > MAX_ARCHIVE
        or not HEX.fullmatch(pin["archive_sha256"])
        or not HEX.fullmatch(pin["bundles_sha256"])
        or set(pin["checksums"]) != FILES
        or not all(HEX.fullmatch(v) for v in pin["checksums"].values())
    ):
        raise Rejected("pin_identity")
    if (
        pin["source"] != SOURCE
        or pin["run"] != 48736079581
        or pin["artifact"] != 16498177920
        or pin["archive_bytes"] != 56367126
        or pin["archive_sha256"] != CANDIDATE_HASH
    ):
        raise Rejected("wrong_frozen_candidate")
    return pin


def require_reviewed_acceptance(pin):
    # This branch runs only in the reviewed main-branch publish workflow. The pin
    # and underlying review evidence are inputs governed by CODEOWNERS.
    expected_context = {
        "GITHUB_REPOSITORY": REPO,
        "GITHUB_REPOSITORY_ID": str(REPOSITORY_ID),
        "GITHUB_REPOSITORY_OWNER_ID": str(OWNER_ID),
        "GITHUB_WORKFLOW_REF": (
            f"{REPO}/.github/workflows/publish-research-release.yml@refs/heads/main"
        ),
        "GITHUB_REF": "refs/heads/main",
        "GITHUB_REF_PROTECTED": "true",
        "GITHUB_EVENT_NAME": "workflow_dispatch",
    }
    if any(os.environ.get(k) != v for k, v in expected_context.items()):
        raise Rejected("publishing_context")
    acceptance = pin["acceptance"]
    if type(acceptance) is not dict or set(acceptance) != {
        "source",
        "wheel_sha256",
        "m0_review",
        "m1_review",
        "host_filter_review",
        "host_filter_review_head",
        "operator_scope",
        "project_run_artifact_sha256",
        "independent_operator_acceptance",
        "external_origin_verified",
    }:
        raise Rejected("reviewed_acceptance_missing")
    if (
        pin["source"] != SOURCE
        or acceptance["source"] != pin["source"]
        or acceptance["wheel_sha256"] != pin["checksums"][WHEEL]
        or acceptance["operator_scope"] != "project_controlled"
        or acceptance["project_run_artifact_sha256"] != M1_ARTIFACT
        or acceptance["external_origin_verified"] is not False
        or acceptance["independent_operator_acceptance"] is not False
        or acceptance["m0_review"] != f"https://github.com/{REPO}/pull/150"
        or acceptance["m1_review"] != f"https://github.com/{REPO}/pull/151"
        or not isinstance(acceptance["host_filter_review_head"], str)
        or not COMMIT.fullmatch(acceptance["host_filter_review_head"])
        # Both known reviews explicitly keep the host finding open.
        or acceptance["host_filter_review_head"] in {M0_HEAD, M1_HEAD}
        or any(
            type(acceptance[k]) is not str
            or not re.fullmatch(
                r"https://github\.com/kirchherr/TUC/pull/[1-9][0-9]*", acceptance[k]
            )
            for k in ("m0_review", "m1_review", "host_filter_review")
        )
    ):
        raise Rejected("reviewed_acceptance_binding")
    expected_heads = {
        "m0_review": M0_HEAD,
        "m1_review": M1_HEAD,
        "host_filter_review": acceptance["host_filter_review_head"],
    }
    for role, expected_head in expected_heads.items():
        url = acceptance[role]
        review = public_get("pulls/" + url.rsplit("/", 1)[1])
        if (
            review.get("html_url") != url
            or review.get("merged") is not True
            or review.get("base", {}).get("ref") != "main"
            or review.get("base", {}).get("repo", {}).get("id") != REPOSITORY_ID
            or review.get("head", {}).get("sha") != expected_head
        ):
            raise Rejected("review_not_merged_or_wrong_head")
        merge = review.get("merge_commit_sha")
        if type(merge) is not str or not COMMIT.fullmatch(merge):
            raise Rejected("missing_merge_identity")
        if role == "m0_review" and merge != M0_MERGE:
            raise Rejected("wrong_m0_merge")
        if role == "m1_review":
            merged = public_get("commits/" + merge)
            if (
                merged.get("sha") != merge
                or merged.get("commit", {}).get("tree", {}).get("sha") != M1_TREE
            ):
                raise Rejected("wrong_m1_tree")
    tag = public_get("git/ref/tags/v0.2.0")
    if (
        tag.get("ref") != "refs/tags/v0.2.0"
        or tag.get("object", {}).get("type") != "commit"
        or tag.get("object", {}).get("sha") != pin["source"]
    ):
        raise Rejected("release_tag_identity")


def public_get(path):
    """Fetch only the public metadata used in this review, without following redirects."""
    if path and not re.fullmatch(
        r"pulls/[1-9][0-9]*|commits/[0-9a-f]{40}|git/ref/tags/v0\.2\.0", path
    ):
        raise Rejected("repository_endpoint")
    request = urllib.request.Request(
        f"https://api.github.com/repos/{REPO}/{path}".rstrip("/"),
        headers={"Accept": "application/vnd.github+json", "User-Agent": "TUC-release-preflight"},
    )
    if os.environ.get("GITHUB_ACTIONS") == "true":
        token = os.environ.get("TUC_RELEASE_READ_TOKEN")
        if (
            os.environ.get("GITHUB_REPOSITORY") != REPO
            or os.environ.get("GITHUB_REPOSITORY_ID") != str(REPOSITORY_ID)
            or os.environ.get("GITHUB_REPOSITORY_OWNER_ID") != str(OWNER_ID)
            or not token
            or not token.isascii()
            or not token.isprintable()
        ):
            raise Rejected("repository_read_context")
        request.add_unredirected_header("Authorization", "Bearer " + token)
    try:
        with urllib.request.build_opener(NoRedirect()).open(request, timeout=25) as response:
            raw = response.read(MAX_JSON + 1)
    except urllib.error.HTTPError as error:
        # Report only the status and the documented exhaustion signal. Never log the body.
        exhausted = (error.headers or {}).get("X-RateLimit-Remaining") == "0"
        error.close()
        reason = f"github_http_{error.code}" + ("_quota_exhausted" if exhausted else "")
        raise Rejected(reason) from None
    if not 0 < len(raw) <= MAX_JSON:
        raise Rejected("repository_response")
    result = json.loads(raw, object_pairs_hook=unique_pairs)
    if not isinstance(result, dict):
        raise Rejected("repository_response")
    return result


def validate_archive(path, pin):
    data = read_regular(path, MAX_ARCHIVE)
    if len(data) != pin["archive_bytes"] or sha256(data).hexdigest() != pin["archive_sha256"]:
        raise Rejected("candidate_archive_digest")
    expected = pin["checksums"]
    with zipfile.ZipFile(BytesIO(data)) as archive:
        infos = archive.infolist()
        if (
            len(infos) != 10
            or {item.filename for item in infos} != FILES | {"SHA256SUMS"}
            or sum(item.file_size for item in infos) > MAX_ARCHIVE
        ):
            raise Rejected("archive_members")
        result = {}
        for item in infos:
            if (
                not stat.S_ISREG(item.external_attr >> 16)
                or item.flag_bits & 1
                or not 0 < item.file_size <= MAX_ARCHIVE
            ):
                raise Rejected("archive_member")
            with archive.open(item) as stream:
                blob = stream.read(item.file_size + 1)
            if len(blob) != item.file_size:
                raise Rejected("archive_member_size")
            if (
                item.filename != "SHA256SUMS"
                and sha256(blob).hexdigest() != expected[item.filename]
            ):
                raise Rejected("candidate_file_digest")
            result[item.filename] = blob
    manifest = result.pop("SHA256SUMS").decode("ascii").splitlines()
    if sorted(manifest) != sorted(f"{digest}  {name}" for name, digest in expected.items()):
        raise Rejected("checksum_manifest")
    return result


def verified_cli(executable):
    binary = read_regular(executable, 128 * 1024**2)
    if sha256(binary).hexdigest() != GH[os.name]:
        raise Rejected("verifier_digest")
    return binary


def verify_signatures(executable, inputs, bundle_data, pin, scratch):
    work = scratch / "verify"
    work.mkdir(mode=0o700)
    gh = work / ("gh.exe" if os.name == "nt" else "gh")
    gh.write_bytes(executable)
    gh.chmod(0o700)
    bundles = work / "bundles.jsonl"
    bundles.write_bytes(bundle_data)
    for name in FILES:
        (work / name).write_bytes(inputs[name])
    environment = {
        "PATH": os.defpath,
        "GH_CONFIG_DIR": str(work / "gh-config"),
        "GH_HOST": "github.com",
        "GH_PROMPT_DISABLED": "1",
        "GH_NO_UPDATE_NOTIFIER": "1",
        "GH_NO_EXTENSION_UPDATE_NOTIFIER": "1",
        "XDG_CACHE_HOME": str(work / "cache"),
    }
    if os.name == "nt" and "SYSTEMROOT" in os.environ:
        environment["SYSTEMROOT"] = os.environ["SYSTEMROOT"]
        environment["LOCALAPPDATA"] = str(work / "cache")

    def cli(*arguments):
        result = subprocess.run(
            [str(gh), *arguments],
            cwd=work,
            env=environment,
            stdin=subprocess.DEVNULL,
            capture_output=True,
            timeout=90,
        )
        if result.returncode or not 0 < len(result.stdout) <= MAX_JSON:
            raise Rejected("github_attestation_cli")
        return result.stdout

    roots = work / "trusted-root.jsonl"
    roots.write_bytes(cli("attestation", "trusted-root"))
    source = pin["source"]
    invocation = f"https://github.com/{REPO}/actions/runs/{pin['run']}/attempts/1"
    fields = {
        "sourceRepositoryIdentifier": str(REPOSITORY_ID),
        "sourceRepositoryOwnerIdentifier": str(OWNER_ID),
        "sourceRepositoryDigest": source,
        "buildSignerDigest": source,
        "buildConfigDigest": source,
        "sourceRepositoryRef": "refs/heads/main",
        "runnerEnvironment": "github-hosted",
        "buildTrigger": "workflow_dispatch",
        "runInvocationURI": invocation,
    }
    checks = {}
    for name, sbom in (
        (WHEEL, PACKAGE_SBOM),
        (SDIST, PACKAGE_SBOM),
        (KIT, None),
        (DELTA, None),
        (OCI, WORKER_SBOM),
    ):
        for predicate in (PROVENANCE, SBOM) if sbom else (PROVENANCE,):
            output = cli(
                "attestation",
                "verify",
                str(work / name),
                "--bundle",
                str(bundles),
                "--custom-trusted-root",
                str(roots),
                "--repo",
                REPO,
                "--signer-workflow",
                WORKFLOW,
                "--signer-digest",
                source,
                "--source-digest",
                source,
                "--source-ref",
                "refs/heads/main",
                "--cert-oidc-issuer",
                ISSUER,
                "--predicate-type",
                predicate,
                "--deny-self-hosted-runners",
                "--format",
                "json",
            )
            entries = json.loads(output, object_pairs_hook=unique_pairs)
            if not isinstance(entries, list) or not 1 <= len(entries) <= 8:
                raise Rejected("attestation_entries")
            for entry in entries:
                result = entry["verificationResult"]
                cert = result["signature"]["certificate"]
                stmt = result["statement"]
                if (
                    any(cert.get(k) != v for k, v in fields.items())
                    or not result["verifiedTimestamps"]
                    or stmt["predicateType"] != predicate
                    or not any(
                        s["digest"].get("sha256") == pin["checksums"][name] for s in stmt["subject"]
                    )
                ):
                    raise Rejected("certificate_policy")
                if sbom and predicate == SBOM and stmt["predicate"] != json.loads(inputs[sbom]):
                    raise Rejected("signed_sbom_mismatch")
            kind = "sbom" if predicate == SBOM else "provenance"
            checks[f"{name}.{kind}.json"] = output
    if len(checks) != 8:
        raise Rejected("incomplete_attestations")
    return checks


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pin", required=True, type=Path)
    parser.add_argument("--archive", required=True, type=Path)
    parser.add_argument("--bundles", required=True, type=Path)
    parser.add_argument("--gh", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--publish-preflight", action="store_true")
    options = parser.parse_args()
    try:
        pin = read_pin(options.pin)
        if options.publish_preflight:
            require_reviewed_acceptance(pin)
        inputs = validate_archive(options.archive, pin)
        bundles = read_regular(options.bundles, MAX_JSON)
        verifier = verified_cli(options.gh)
        if sha256(bundles).hexdigest() != pin["bundles_sha256"]:
            raise Rejected("signed_bundle_digest")
        identity = public_get("")
        if (identity["id"], identity["owner"]["id"], identity["full_name"]) != (
            REPOSITORY_ID,
            OWNER_ID,
            REPO,
        ):
            raise Rejected("current_repository_identity")
        with tempfile.TemporaryDirectory(prefix="tuc-release-preflight-") as temp:
            checks = verify_signatures(verifier, inputs, bundles, pin, Path(temp))
        target = options.output
        if (
            not target.is_absolute()
            or target.parent.resolve(strict=True) != target.parent
            or target.exists()
            or target.is_symlink()
        ):
            raise Rejected("output_path")
        target.mkdir(mode=0o700)
        attestations = target / "verified-attestations"
        attestations.mkdir()
        distributions = target / "distributions"
        distributions.mkdir()
        for name in (WHEEL, SDIST):
            (distributions / name).write_bytes(inputs[name])
        for name, data in checks.items():
            (attestations / name).write_bytes(data)
        report = {
            "status": "PASS",
            "source": pin["source"],
            "run": pin["run"],
            "artifact": pin["artifact"],
            "archive_sha256": pin["archive_sha256"],
            "wheel_sha256": pin["checksums"][WHEEL],
            "sdist_sha256": pin["checksums"][SDIST],
            "signature_checks": 8,
            "verifier_version": VERIFIER_VERSION,
            "verifier_sha256": GH[os.name],
            "repository_id": REPOSITORY_ID,
            "publication_preflight": options.publish_preflight,
            "operator_scope": "project_controlled",
            "external_origin_verified": False,
            "independent_operator_acceptance": False,
            "acceptance_record_checked": options.publish_preflight,
            "package_publication_performed": False,
        }
        (target / "preflight.json").write_bytes(encoded(report))
        print(json.dumps(report, sort_keys=True))
        return 0
    except (
        OSError,
        ValueError,
        UnicodeError,
        TypeError,
        KeyError,
        zipfile.BadZipFile,
        subprocess.SubprocessError,
    ) as error:
        reason = str(error) if isinstance(error, Rejected) else type(error).__name__
        print(json.dumps({"status": "REJECTED", "reason": reason}))
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
