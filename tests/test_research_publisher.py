"""Check the real publisher offline. No credentials, native execution or deployment."""

import base64
import json
import re
import subprocess
import sys
import textwrap
from hashlib import sha256
from pathlib import Path

import pytest

from scripts import preflight_research_release as gate

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs/release"
NAME = "publish-research-release.yml"
FLOW = (ROOT / ".github/workflows" / NAME).read_text(encoding="utf-8")
TRANSFER = (ROOT / ".github/workflows/verify-research-release.yml").read_text(encoding="utf-8")
ORIGINAL = (DOCS / NAME).read_text(encoding="utf-8")
PIN = gate.read_pin(DOCS / "tuc-0.2.0-pin.json")
ACCEPTED = DOCS / "tuc-0.2.0-accepted.json"
RELEASE = DOCS / "0.2.0"
PUBLICATION = json.loads((RELEASE / "publication.json").read_bytes())
REHEARSAL = json.loads((DOCS / "review-rehearsal-153.json").read_bytes())["release_input"]
HEADER, JOBS = FLOW.split("\njobs:\n")
VERIFY, PUBLISH = JOBS.split("\n  publish:\n")
CHECK = "Check the complete receipt and both package hashes"
IMAGE = "Check the image selected by the pinned PyPA action"
PYPA = "7245906fb61fa33a13554f9d5fb856fe61758086"
MANIFEST = "sha256:411241df99067c98b6d08fd8e26d14e86740a22460599c2af571e6dc26e27ffc"
LINUX = pytest.mark.skipif(sys.platform != "linux", reason="Ubuntu workflow shell")


def step(title: str, workflow: str = FLOW) -> str:
    mark = f"      - name: {title}\n"
    assert workflow.count(mark) == 1
    return workflow.split(mark)[1].split("\n      - ", 1)[0].split("\n\n  ", 1)[0].strip()


def shell(title: str) -> str:
    body = step(title).split("|\n", 1)[1]
    return textwrap.dedent(body)


def test_publisher_is_manual_and_confined_to_its_reviewed_main_context():
    assert HEADER.split("\non:\n")[1].split("\npermissions:")[0].strip() == (
        "workflow_dispatch:\n    inputs:\n      publish:\n"
        "        description: Publish to PyPI after release acceptance and environment approval "
        "(leave unchecked for a dry run)\n"
        "        type: boolean\n        required: true\n        default: false"
    )
    assert "\npermissions: {}\n" in HEADER
    assert "group: tuc-research-release-0.2.0\n  cancel-in-progress: false" in HEADER
    assert re.findall(r"^  (\w+):", JOBS, re.M) == ["verify", "publish"]
    guard = " ".join(VERIFY.split("if: >-", 1)[1].split("runs-on:", 1)[0].split())
    assert guard == (
        f"github.repository == '{gate.REPO}' && github.repository_id == '{gate.REPOSITORY_ID}' && "
        f"github.repository_owner_id == '{gate.OWNER_ID}' && github.ref == 'refs/heads/main' && "
        "github.ref_protected && github.workflow_sha == github.sha && "
        f"github.workflow_ref == '{gate.REPO}/.github/workflows/{NAME}@refs/heads/main'"
    )
    assert re.findall(r"^      ([\w-]+): read$", VERIFY, re.M) == [
        "contents",
        "actions",
        "pull-requests",
    ]
    assert FLOW.count(": write") == FLOW.count("environment:") == 1
    assert "environment: pypi\n    permissions:\n      id-token: write\n    steps:" in PUBLISH
    assert "persist-credentials: false" in VERIFY and "checkout" not in PUBLISH
    assert "github.token" not in PUBLISH and "secrets." not in FLOW
    assert re.findall(r"uses: ([^\s]+)", FLOW) == re.findall(r"uses: ([^\s]+)", ORIGINAL)
    assert PIN["acceptance"] is None
    assert f"run-id: '{PIN['run']}'" in VERIFY and f"artifact-ids: '{PIN['artifact']}'" in VERIFY


def test_transfer_and_publisher_require_the_checked_decision():
    assert VERIFY.count("PUBLISH_REQUESTED: ${{ inputs.publish }}") == 2
    assert "publish_ready: ${{ steps.decision.outputs.publish_ready }}" in VERIFY
    assert "distribution_artifact: ${{ steps.transfer.outputs.artifact-id }}" in VERIFY
    assert step("Transfer the two verified distributions").startswith(
        "id: transfer\n"
        "        if: inputs.publish && steps.decision.outputs.publish_ready == 'true'\n"
        "        uses: actions/upload-artifact@"
    )
    assert step("Record a successful dry run").startswith(
        "if: ${{ !inputs.publish && steps.decision.outputs.publish_ready == 'false' }}\n"
    )
    assert " ".join(PUBLISH.split("runs-on:", 1)[0].split()) == (
        "needs: verify if: >- inputs.publish && needs.verify.result == 'success' && "
        "needs.verify.outputs.publish_ready == 'true' && "
        "needs.verify.outputs.distribution_artifact != ''"
    )
    for name in (
        "Download the exact candidate archive",
        "Prepare the reviewed verifier",
        "Require the artifact ID from this attempt",
        "Receive the verified distributions from this run",
        "Recheck the two package digests after transfer",
    ):
        assert step(name) == step(name, TRANSFER)
    assert (
        VERIFY.split("          path: |\n")[1].split("          if-no-files-found:")[0]
        == (TRANSFER.split("          path: |\n")[1].split("          if-no-files-found:")[0])
    )
    assert PUBLISH.index("Require the artifact ID") < PUBLISH.index("actions/download-artifact@")
    image_check = PUBLISH.index("run: *check_publisher_image")
    assert PUBLISH.index("sha256sum --strict --check") < image_check
    assert image_check < PUBLISH.index("pypa/gh-action-pypi-publish")
    assert step("Publish to PyPI with the protected environment") == step(
        "Publish to PyPI with the protected environment", ORIGINAL
    )
    assert f"pypa/gh-action-pypi-publish@{PYPA}" in PUBLISH
    assert f'ref="$image:{PYPA}"' in step(IMAGE)
    assert f"digest={MANIFEST}" in step(IMAGE)
    assert "run: &check_publisher_image |" in step(IMAGE)


def test_publisher_changes_only_the_decision_on_the_reviewed_build():
    pin = gate.read_pin(ACCEPTED)
    assert {**pin, "acceptance": None} == PIN
    assert pin["acceptance"]["operator_scope"] == "project_controlled"
    assert pin["acceptance"]["external_origin_verified"] is False
    assert pin["acceptance"]["independent_operator_acceptance"] is False
    assert VERIFY.count("--pin ") == 1
    assert f"--pin docs/release/{ACCEPTED.name} --archive " in VERIFY
    assert "--pin docs/release/tuc-0.2.0-pin.json --archive " in TRANSFER


def test_release_material_matches_the_original_archive_checksums():
    for name in (gate.PACKAGE_SBOM, gate.KIT, gate.DELTA):
        assert sha256((RELEASE / name).read_bytes()).hexdigest() == PIN["checksums"][name]
    assert (RELEASE / "distributions.sha256").read_text(encoding="ascii").splitlines() == [
        f"{PIN['checksums'][name]}  {name}" for name in (gate.WHEEL, gate.SDIST)
    ]


def test_publication_matches_the_accepted_build_and_project_validation():
    record = PUBLICATION
    assert (record["project"], record["version"]) == ("tuc", "0.2.0")
    assert record["release_tag"] == "v0.2.0" and record["environment"] == "pypi"
    assert record["source"] == PIN["source"]
    assert record["original_build"] == PIN["run"]
    assert record["original_artifact"] == PIN["artifact"]
    assert record["acceptance_sha256"] == sha256(ACCEPTED.read_bytes()).hexdigest()
    assert record["publisher_main"] == "2d75ca0eb0bd56ebea3fbe834fd6a8bc23bb3484"
    assert record["publisher_workflow"] == f".github/workflows/{NAME}"
    assert (record["publication_run"], record["attempt"]) == (50807286787, 1)
    assert record["separate_account_approval"] is True
    assert record["build_attestation_checks"] == REHEARSAL["signature_checks"] == 8
    live = dict(REHEARSAL, publication_preflight=True, acceptance_record_checked=True)
    assert record["preflight_sha256"] == sha256(gate.encoded(live)).hexdigest()
    assert record["operator_scope"] == "project_controlled"
    assert record["external_origin_verified"] is record["independent_operator_acceptance"] is False
    consumer = record["linux_consumer"]
    assert consumer["status"] == "PASS" and consumer["original_distributions_byte_equal"] is True
    assert consumer["delta_replay_sha256"] == PIN["checksums"][gate.DELTA]
    assert set(consumer["model_cli_sha256"]) == {"plan", "inspect", "request"}
    assert consumer["native_docker_execution"] is False


def test_retained_pypi_statements_bind_the_publisher_and_both_distributions():
    # Check the retained data offline. The release procedure verifies the signatures.
    files = PUBLICATION["distributions"]
    assert set(files) == {gate.WHEEL, gate.SDIST}
    for name, file in files.items():
        assert file["sha256"] == PIN["checksums"][name]
        assert file["integrity_url"] == f"https://pypi.org/integrity/tuc/0.2.0/{name}/provenance"
        data = (RELEASE / f"{name}.provenance.json").read_bytes()
        assert sha256(data).hexdigest() == file["provenance_sha256"]
        (bundle,) = json.loads(data)["attestation_bundles"]
        assert bundle["publisher"] == {
            "kind": "GitHub",
            "repository": gate.REPO,
            "workflow": NAME,
            "environment": PUBLICATION["environment"],
        }
        (attestation,) = bundle["attestations"]
        (check,) = file["verified_attestations"]
        material = attestation["verification_material"]
        cert = base64.b64decode(material["certificate"], validate=True)
        assert sha256(cert).hexdigest() == check["certificate_sha256"]
        assert len(material["transparency_entries"]) == check["transparency_entries"] > 0
        payload = attestation["envelope"]["statement"]
        statement = json.loads(base64.b64decode(payload, validate=True))
        assert statement["predicateType"] == check["type"] == (
            "https://docs.pypi.org/attestations/publish/v1"
        )
        assert statement["subject"] == [{"name": name, "digest": {"sha256": file["sha256"]}}]


def test_complete_receipts_are_bound_to_the_mode_and_original_distributions():
    for publish in (False, True):
        # The second value models a successful preflight, never a release authorization.
        expected = dict(REHEARSAL, publication_preflight=publish, acceptance_record_checked=publish)
        digest = sha256(gate.encoded(expected)).hexdigest()
        assert f"{str(publish).lower()}) expected={digest} ;;" in shell(CHECK)
    for name in (gate.WHEEL, gate.SDIST):
        assert f"{PIN['checksums'][name]}  distributions/{name}" in shell(CHECK)
    assert "--publish-preflight" in shell("Verify the frozen archive and three merged reviews")


def run(folder, script, mode, **env):
    return subprocess.run(
        ["/bin/bash", "--noprofile", "--norc", "-c", script],
        cwd=folder,
        capture_output=True,
        env={
            "PATH": "/usr/bin:/bin",
            "RUNNER_TEMP": str(folder),
            "GITHUB_OUTPUT": str(folder / "output"),
            "PUBLISH_REQUESTED": mode,
            **env,
        },
        timeout=15,
    )


@LINUX
def test_unaccepted_pin_refuses_publication_before_archive_or_network_access(tmp_path):
    (tmp_path / "candidate-archive").mkdir()
    (tmp_path / "candidate-archive/unused.zip").touch()
    (tmp_path / "bin").mkdir()
    (tmp_path / "bin/python").symlink_to(sys.executable)
    (tmp_path / "scripts").mkdir()
    (tmp_path / "docs/release").mkdir(parents=True)
    script_path = Path("scripts/preflight_research_release.py")
    (tmp_path / script_path).write_bytes((ROOT / script_path).read_bytes())
    (tmp_path / ACCEPTED.relative_to(ROOT)).write_bytes((DOCS / "tuc-0.2.0-pin.json").read_bytes())
    context = {
        "GITHUB_REPOSITORY": gate.REPO,
        "GITHUB_REPOSITORY_ID": str(gate.REPOSITORY_ID),
        "GITHUB_REPOSITORY_OWNER_ID": str(gate.OWNER_ID),
        "GITHUB_REF": "refs/heads/main",
        "GITHUB_REF_PROTECTED": "true",
        "GITHUB_EVENT_NAME": "workflow_dispatch",
        "GITHUB_WORKFLOW_REF": f"{gate.REPO}/.github/workflows/{NAME}@refs/heads/main",
        "PATH": f"{tmp_path}/bin:/usr/bin:/bin",
    }
    script = shell("Verify the frozen archive and three merged reviews")
    result = run(tmp_path, script, "true", **context)
    assert result.returncode == 1
    assert json.loads(result.stdout) == {
        "status": "REJECTED",
        "reason": "reviewed_acceptance_missing",
    }
    assert not (tmp_path / "tuc-staged").exists()


@LINUX
@pytest.mark.parametrize("requested", ["false", "true", "", "yes", "TRUE"])
def test_dry_receipt_never_grants_publication(tmp_path, requested):
    stage = tmp_path / "tuc-staged"
    packages = stage / "distributions"
    packages.mkdir(parents=True)
    (stage / "verified-attestations").mkdir()
    (stage / "verified-attestations/test").write_bytes(b"fixture")
    receipt = stage / "preflight.json"
    receipt.write_bytes(gate.encoded(REHEARSAL))
    # Substitute only the two fixture package digests in the local shell test.
    script = shell(CHECK)
    for name in (gate.WHEEL, gate.SDIST):
        (packages / name).write_bytes(name.encode())
        script = script.replace(PIN["checksums"][name], sha256(name.encode()).hexdigest())
    out = tmp_path / "output"
    result = run(tmp_path, script, requested)
    if requested == "false":
        assert result.returncode == 0 and out.read_text() == "publish_ready=false\n"
    else:
        assert result.returncode and not out.exists()
    previous = out.read_bytes() if out.exists() else b""
    (packages / gate.WHEEL).write_bytes(b"substitution")
    assert run(tmp_path, script, requested).returncode
    assert (out.read_bytes() if out.exists() else b"") == previous


@LINUX
def test_image_digest_change_or_pull_failure_stops_the_workflow(tmp_path):
    docker = tmp_path / "docker"
    docker.write_text(
        '#!/bin/bash\ncase "$1" in\n'
        '  pull) exit "$PULL_STATUS" ;;\n'
        '  image) echo "ghcr.io/pypa/gh-action-pypi-publish@$OBSERVED" ;;\n'
        "  *) exit 2 ;;\nesac\n"
    )
    docker.chmod(0o700)
    env = {"PATH": f"{tmp_path}:/usr/bin:/bin", "PULL_STATUS": "0", "OBSERVED": MANIFEST}
    assert run(tmp_path, shell(IMAGE), "false", **env).returncode == 0
    env["OBSERVED"] = "sha256:" + "0" * 64
    assert run(tmp_path, shell(IMAGE), "false", **env).returncode
    env.update(PULL_STATUS="1", OBSERVED=MANIFEST)
    assert run(tmp_path, shell(IMAGE), "false", **env).returncode
