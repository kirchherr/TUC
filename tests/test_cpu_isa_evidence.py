"""Replay the four preserved RFC 0347 lines without running a native worker."""

from __future__ import annotations

from hashlib import sha256
from pathlib import Path

from examples.cpu_isa_transcript import Capture, check_transcripts

EVIDENCE = Path(__file__).resolve().parents[1] / "docs" / "evidence"
CAPTURES = EVIDENCE / "cpu-isa-0347.jsonl"
REPORT = EVIDENCE / "CPU_ISA_0347.md"


def test_observed_transcripts_match_the_reviewed_plans_and_reference():
    # The operator recorded status 0 and empty stderr for all four processes.
    # Preserve the original stdout, including its LF, instead of serializing it again.
    with CAPTURES.open("rb") as stream:
        raw = stream.read(4 * 512 + 1)
    assert len(raw) == 928
    assert (
        sha256(raw).hexdigest()
        == "cd54b142220f22ed59db215b627dc013adf01e9ef14f486d9d2ec30db5284fbf"
    )
    lines = raw.splitlines(keepends=True)
    x86_pre, x86_run, arm_pre, arm_run = (Capture(0, line, b"") for line in lines)
    result = check_transcripts(
        x86_64=(x86_pre, x86_run),
        aarch64=(arm_pre, arm_run),
    )

    report = REPORT.read_text(encoding="utf-8")
    assert sha256(raw).hexdigest() in report
    for line in lines:
        assert sha256(line).hexdigest() in report
    plans, reference = result["plan_ids"], result["reference"]
    assert isinstance(plans, list) and isinstance(reference, dict)
    for target in plans:
        assert target in report
    for key in ("projection_sha256", "activation_sha256"):
        assert reference[key] in report

    # Physical attribution and transfer review remain explicit human-readable decisions.
    assert result["scope"] == "transcript_consistency_only"
    assert result["physical_target_verified"] is False
    assert result["transfers_verified"] is False
    assert result["cross_isa_portability_verified"] is False
    assert result["execution_authorized"] is False
