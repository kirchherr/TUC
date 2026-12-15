"""The offline distribution check pins original bytes and has no publishing path."""

from __future__ import annotations

import io
import json
import stat
import zipfile
from hashlib import sha256
from pathlib import Path

import pytest

from scripts import verify_candidate_delivery as delivery


def test_manifest_matches_the_supplied_wheel() -> None:
    checksums, evidence = delivery.evidence()
    assert len(checksums) == 9
    assert len(evidence) == 4
    assert checksums[delivery.WHEEL] == (
        "ee28960379611e1c20ccef9b08fbf298119accf388005c9045956e680a1ce2a6"
    )
    assert checksums[delivery.SDIST] == (
        "013c1ff8a86d8467af7735960e0144e33eeccba9953d3c72bdabdc699c9a0941"
    )


def test_review_and_example_preserve_canonical_bytes() -> None:
    index = (delivery.EVIDENCE / "SHA256SUMS").read_bytes()
    example = "integration/measurement_pilot/example/measurement_export.csv"
    csv = (Path(__file__).resolve().parents[1] / example).read_bytes()
    assert index.count(b"\n") == 35 and b"\r" not in index
    assert sha256(index).hexdigest() == delivery.INDEX_SHA
    assert sha256(csv).hexdigest() == (
        "8f466884ffc0f34be9c2dff1afe82eef7238b56acbc3d289a56cd6af9e101814"
    )


def test_reject_modified_index(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    (tmp_path / "SHA256SUMS").write_bytes(b"other review")
    monkeypatch.setattr(delivery, "EVIDENCE", tmp_path)
    with pytest.raises(delivery.Rejected, match="digest_mismatch"):
        delivery.evidence()


def test_reject_archive_before_parsing_or_execution(tmp_path: Path) -> None:
    bad = tmp_path / "candidate.zip"
    bad.write_bytes(b"untrusted zip")
    with pytest.raises(delivery.Rejected, match="digest_mismatch"):
        delivery.stage(bad, tmp_path / "unavailable", tmp_path / "out")
    assert not (tmp_path / "out").exists()


def test_existing_output_preserved(tmp_path: Path) -> None:
    keep = tmp_path / "keep"
    keep.write_bytes(b"prior result")
    with pytest.raises(delivery.Rejected, match="output_boundary"):
        delivery.stage(tmp_path / "missing", tmp_path / "missing", tmp_path)
    assert keep.read_bytes() == b"prior result"


def test_reject_different_verifier(tmp_path: Path) -> None:
    path = tmp_path / "gh"
    path.write_bytes(b"another program")
    for digest in delivery.CLI_SHA.values():
        with pytest.raises(delivery.Rejected, match="digest_mismatch"):
            delivery.pinned(path, 1024, digest)


@pytest.mark.parametrize("change", ["pass", "wrong", "extra", "rename", "link", "hash", "missing"])
def test_closed_members_and_file_digests(change: str) -> None:
    hashes, _ = delivery.evidence()
    data = {n: n.encode() for n in hashes}
    checksums = {n: sha256(blob).hexdigest() for n, blob in data.items()}
    manifest = "".join(f"{digest}  {n}\n" for n, digest in checksums.items()).encode()
    data["SHA256SUMS"] = manifest if change != "hash" else manifest + b"bad\n"
    if change == "wrong":
        data[delivery.WHEEL] = b"other wheel"
    if change == "extra":
        data["unexpected"] = b"extra"
    if change == "rename":
        data["../unexpected"] = data.pop(delivery.SDIST)
    if change == "missing":
        del data[delivery.SDIST]
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w") as archive:
        for name, blob in data.items():
            entry = zipfile.ZipInfo(name)
            mode = stat.S_IFLNK if change == "link" and name == delivery.OCI else stat.S_IFREG
            entry.external_attr = (mode | 0o600) << 16
            archive.writestr(entry, blob)
    if change == "pass":
        del data["SHA256SUMS"]
        assert delivery.unpack(buffer.getvalue(), checksums) == data
    else:
        with pytest.raises(delivery.Rejected):
            delivery.unpack(buffer.getvalue(), checksums)


@pytest.mark.parametrize("field", list(delivery.CERTIFICATE))
def test_reject_wrong_signer_or_run(field: str) -> None:
    hashes, _ = delivery.evidence()
    name = delivery.WHEEL
    proof = (delivery.EVIDENCE / f"{name}.provenance.local-verification.json").read_bytes()
    delivery.verify_statement(proof, name, hashes[name], delivery.PROVENANCE, None)
    entries = json.loads(proof)
    entries[0]["verificationResult"]["signature"]["certificate"][field] = "different"
    with pytest.raises(delivery.Rejected, match="attestation_binding"):
        delivery.verify_statement(
            delivery.encoded(entries), name, hashes[name], delivery.PROVENANCE, None
        )


@pytest.mark.parametrize("change", ["name", "digest", "predicate", "timestamps", "sbom", "empty"])
def test_require_subject_and_signed_sbom(change: str) -> None:
    hashes, _ = delivery.evidence()
    name = delivery.OCI
    proof = (delivery.EVIDENCE / f"{name}.sbom.local-verification.json").read_bytes()
    entries = json.loads(proof)
    verification = entries[0]["verificationResult"]
    statement = verification["statement"]
    sbom = delivery.encoded(statement["predicate"])
    delivery.verify_statement(proof, name, hashes[name], delivery.SBOM, sbom)
    if change == "name":
        statement["subject"][0]["name"] = "other"
    if change == "digest":
        statement["subject"][0]["digest"]["sha256"] = "0" * 64
    if change == "predicate":
        statement["predicateType"] = delivery.PROVENANCE
    if change == "timestamps":
        verification["verifiedTimestamps"] = []
    if change == "sbom":
        sbom = b"{}"
    if change == "empty":
        entries = []
    with pytest.raises(delivery.Rejected):
        delivery.verify_statement(
            delivery.encoded(entries), name, hashes[name], delivery.SBOM, sbom
        )
