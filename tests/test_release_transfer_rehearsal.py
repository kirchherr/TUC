"""Exercise the protected rehearsal without contacting GitHub or publishing anything."""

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
FLOW = (ROOT / ".github/workflows/verify-research-release.yml").read_text(encoding="utf-8")
PROPOSAL = (DOCS / "publish-research-release.yml").read_text(encoding="utf-8")
PIN = gate.read_pin(DOCS / "tuc-0.2.0-pin.json")
REHEARSAL = json.loads((DOCS / "review-rehearsal-153.json").read_bytes())
RECEIPT = gate.encoded(REHEARSAL["release_input"])


def block(title: str, workflow: str = FLOW) -> str:
    step = workflow.split(f"      - name: {title}\n", 1)[1].split("\n      - ", 1)[0]
    return textwrap.dedent(step.split("        run: |\n", 1)[1]).rstrip()


def test_manual_protected_main_only_and_no_publisher_privileges() -> None:
    header, jobs = FLOW.split("\njobs:\n")
    assert header.split("\non:\n")[1].split("\npermissions:")[0].strip() == "workflow_dispatch:"
    assert "\npermissions: {}\n" in header
    assert re.findall(r"^  (\w+):", jobs, re.M) == ["verify", "receive"]
    verify, receive = jobs.split("\n  receive:\n")
    for guard in (
        f"github.repository == '{gate.REPO}'",
        f"github.repository_id == '{gate.REPOSITORY_ID}'",
        f"github.repository_owner_id == '{gate.OWNER_ID}'",
        "github.ref == 'refs/heads/main'",
        "github.ref_protected",
        "github.workflow_sha == github.sha",
    ):
        assert guard in verify.split("runs-on:", 1)[0]
    assert "persist-credentials: false" in verify
    assert "needs: verify" in receive and "actions/checkout" not in receive
    assert "github.token" not in receive and "TUC_RELEASE_READ_TOKEN" not in receive
    assert re.findall(r"^      ([\w-]+): read$", jobs, re.M) == [
        "contents",
        "actions",
        "pull-requests",
        "actions",
    ]
    for forbidden in (
        "inputs:",
        "secrets.",
        "environment:",
        "id-token:",
        ": write",
        "pypi-publish",
        "--publish-preflight",
        "pull_request_target",
        "workflow_call",
    ):
        assert forbidden not in FLOW
    uses = r"uses: ([^\s]+)"
    reviewed = re.findall(uses, PROPOSAL)
    assert reviewed[-1].startswith("pypa/gh-action-pypi-publish@")
    assert re.findall(uses, FLOW) == reviewed[:-1]


def test_transfer_matches_frozen_run_and_uses_only_two_files() -> None:
    assert PIN["acceptance"] is None
    assert f"run-id: '{PIN['run']}'" in FLOW and f"artifact-ids: '{PIN['artifact']}'" in FLOW
    assert FLOW.count("digest-mismatch: error") == 2 and "skip-decompress: true" in FLOW
    assert f"{sha256(RECEIPT).hexdigest()}  preflight.json" in FLOW
    assert FLOW.index("sha256sum --strict --check") < FLOW.index("actions/upload-artifact@")
    assert "artifact-ids: ${{ needs.verify.outputs.distribution_artifact }}" in FLOW
    paths = FLOW.split("          path: |\n")[1].split("          if-no-files-found:")[0]
    assert textwrap.dedent(paths).splitlines() == [
        "${{ runner.temp }}/tuc-staged/distributions/" + name for name in (gate.WHEEL, gate.SDIST)
    ]
    assert "if-no-files-found: error" in FLOW and "retention-days: 1" in FLOW
    for kind, name in (("WHEEL", gate.WHEEL), ("SDIST", gate.SDIST)):
        assert f"TUC_{kind}_SHA256: {PIN['checksums'][name]}" in FLOW
    prepare = "Prepare the reviewed verifier"
    assert block(prepare) == block(prepare, PROPOSAL)
    receive = "Recheck the two package digests after transfer"
    assert block(receive) == block(receive, PROPOSAL) + f"\nsha256sum {gate.WHEEL} {gate.SDIST}"


def run_step(directory: Path, title: str, **values: str) -> bool:
    # Only the local receipt/ID/digest checks. No checkout, network, CLI or Actions token.
    result = subprocess.run(
        ["/bin/bash", "--noprofile", "--norc", "-c", block(title)],
        cwd=directory,
        env={
            "PATH": "/usr/bin:/bin",
            "RUNNER_TEMP": str(directory),
            "GITHUB_WORKSPACE": str(directory),
            **values,
        },
        capture_output=True,
        timeout=10,
    )
    return result.returncode == 0


@pytest.mark.skipif(sys.platform != "linux", reason="Ubuntu workflow shell")
def test_only_the_reviewed_receipt_can_reach_transfer(tmp_path: Path) -> None:
    step = "Check the entire receipt against the reviewed Linux run"
    stage = tmp_path / "tuc-staged"
    for folder in ("distributions", "verified-attestations"):
        (stage / folder).mkdir(parents=True)
        (stage / folder / "fixture").write_bytes(b"fixture")
    path = stage / "preflight.json"
    assert not run_step(tmp_path, step)
    path.write_bytes(RECEIPT)
    assert run_step(tmp_path, step)
    for field, change in (
        ("reviewed_merges", {}),
        ("signature_checks", 7),
        ("publication_preflight", True),
        ("acceptance_record_checked", True),
        ("wheel_sha256", "0" * 64),
    ):
        path.write_bytes(gate.encoded({**REHEARSAL["release_input"], field: change}))
        assert not run_step(tmp_path, step), field


@pytest.mark.skipif(sys.platform != "linux", reason="Ubuntu workflow shell")
def test_no_fallback_to_all_artifacts_or_extra_files(tmp_path: Path) -> None:
    identity = "Require the artifact ID from this attempt"
    assert run_step(tmp_path, identity, ARTIFACT_ID="12345")
    for value in ("", "0", "1,2", "-1", "12\n34", "other"):
        assert not run_step(tmp_path, identity, ARTIFACT_ID=value)
    packages = tmp_path / "tuc-distributions"
    packages.mkdir()
    wheel = packages / gate.WHEEL
    wheel.write_bytes(b"wheel")
    (packages / gate.SDIST).write_bytes(b"source")
    digests = {
        "TUC_WHEEL_SHA256": sha256(b"wheel").hexdigest(),
        "TUC_SDIST_SHA256": sha256(b"source").hexdigest(),
    }
    step = "Recheck the two package digests after transfer"
    assert run_step(tmp_path, step, **digests)
    extra = packages / ".hidden"
    extra.write_bytes(b"extra")
    assert not run_step(tmp_path, step, **digests)
    extra.rename(tmp_path / "extra")
    wheel.write_bytes(b"changed")
    assert not run_step(tmp_path, step, **digests)
    original = wheel.rename(tmp_path / "original")
    original.write_bytes(b"wheel")
    wheel.symlink_to(original)
    assert not run_step(tmp_path, step, **digests)
