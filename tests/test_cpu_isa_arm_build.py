"""Synthetic ARM metadata only. Never invoke Docker or a native program."""

from __future__ import annotations

import io
import json
import tarfile
from hashlib import sha256
from pathlib import Path

import pytest
from test_cpu_isa_image import _header, _inputs

from scripts import prepare_cpu_isa_arm as arm

ROOT = Path(__file__).resolve().parents[1]
COMMIT = "a" * 40


def _json(obj):
    return json.dumps(obj, separators=(",", ":")).encode("ascii")


def _archive(files):
    out = io.BytesIO()
    with tarfile.open(fileobj=out, mode="w", format=tarfile.USTAR_FORMAT) as tar:
        for name, value in files.items():
            entry = tarfile.TarInfo(name)
            entry.size = len(value)
            tar.addfile(entry, io.BytesIO(value))
    return out.getvalue()


def _export(cpu="aarch64", *, marker=True):
    worker = bytearray(_header(183 if cpu == "aarch64" else 62))
    if marker:
        label = (
            '{"schema":"tuc.cpu_isa_worker.v0","cpu":"aarch64","plan":"'
            + arm.PLAN
            + '","process_guard":true,'
        ).encode()
        worker[320 : 320 + len(label)] = label
    fixture = _inputs(cpu=cpu, worker=bytes(worker))
    config = json.loads(fixture["config"])
    config["history"] = [
        {"created_by": line}
        for line in [
            "COPY --chmod=0555 /worker /worker # buildkit",
            "USER 10001:10001",
            'ENTRYPOINT ["/worker"]',
            'CMD ["--preflight"]',
        ]
    ]
    files = {"oci-layout": _json({"imageLayoutVersion": "1.0.0"})}

    def add(data, kind):
        files["blobs/sha256/" + sha256(data).hexdigest()] = data
        return {"digest": arm._digest(data), "size": len(data), "mediaType": arm.OCI + kind}

    cfg = add(_json(config), "config.v1+json")
    layer = add(fixture["layer"], "layer.v1.tar")
    manifest = add(
        _json(
            {
                "schemaVersion": 2,
                "mediaType": arm.OCI + "manifest.v1+json",
                "config": cfg,
                "layers": [layer],
            }
        ),
        "manifest.v1+json",
    )
    files["index.json"] = _json(
        {"schemaVersion": 2, "mediaType": arm.OCI + "index.v1+json", "manifests": [manifest]}
    )
    files["manifest.json"] = _json(
        [
            {
                "Config": "blobs/sha256/" + cfg["digest"][7:],
                "Layers": ["blobs/sha256/" + layer["digest"][7:]],
            }
        ]
    )
    return _archive(files), cfg["digest"], layer["digest"], fixture["worker_sha256"]


@pytest.fixture
def host(tmp_path, monkeypatch):
    for k, v in {
        "GITHUB_ACTOR_ID": "159765997",
        "GITHUB_TRIGGERING_ACTOR": "kirchherr",
        "GITHUB_RUN_ATTEMPT": "1",
        "TUC_REVIEWED": COMMIT,
        "GITHUB_SHA": COMMIT,
        "RUNNER_TEMP": str(tmp_path.resolve()),
    }.items():
        monkeypatch.setenv(k, v)
    signal = {"binfmt": "no_matching_handler", "cpu": "aarch64"}

    def survey(cpu, *, hosted):
        assert hosted and cpu == "aarch64"
        return signal.copy()

    monkeypatch.setattr(arm, "survey", survey)
    return tmp_path / "tuc-arm-build", signal


def _stage(host, *, cpu="aarch64", marker=True):
    path, _ = host
    assert arm.main(["--prepare"]) == 0
    data, iid, diff, worker = _export(cpu, marker=marker)
    source = {"uri": "http://buildkit-session/example", "digest": {"sha256": arm.CONTEXT_SHA}}
    builder = {
        "uri": "pkg:docker/gcc?digest=" + arm.BUILDER + "&platform=linux%2Farm64",
        "digest": {"sha256": arm.BUILDER[7:]},
    }
    provenance = {
        "buildType": "https://mobyproject.org/buildkit@v1",
        "materials": [builder, source],
        "invocation": {
            "configSource": {**source, "entryPoint": "Dockerfile"},
            "environment": {"platform": "linux/arm64"},
            "parameters": {
                "frontend": "dockerfile.v0",
                "args": {"force-network-mode": "none", "no-cache": ""},
            },
        },
    }
    (path / "aarch64.metadata.json").write_bytes(
        _json(
            {
                "containerimage.config.digest": iid,
                "containerimage.digest": iid,
                "buildx.build.provenance": provenance,
            }
        )
    )
    (path / "aarch64.iid").write_bytes(iid.encode())
    (path / "engine.txt").write_bytes(f"{iid} linux/arm64 {diff}\n".encode())
    line = f"#1 FROM gcc@{arm.BUILDER}\n#2 1.01 {worker}  /worker\n#3 writing image {iid} done\n"
    (path / "build.log").write_bytes(line.encode())
    (path / "image.tar").write_bytes(data)
    return path


def test_context_and_review(host, capsys):
    path = _stage(host)
    raw = (path / "aarch64.tar").read_bytes()
    assert len(raw) == 20480 and sha256(raw).hexdigest() == arm.CONTEXT_SHA
    with tarfile.open(fileobj=io.BytesIO(raw), mode="r:") as archive:
        assert len(archive.getnames()) == 8
        assert all(m.type == tarfile.REGTYPE and m.mode == 0o444 for m in archive)
    assert arm.main(["--review"]) == 0
    evidence = path / "review"
    assert {p.name for p in evidence.iterdir()} == {"config.json", "layer.tar", "review.json"}
    report = json.loads((evidence / "review.json").read_bytes())
    assert json.loads(capsys.readouterr().out.splitlines()[-1]) == report
    checked = report["static_review"]
    assert arm._digest((evidence / "config.json").read_bytes()) == checked["config_digest"]
    assert arm._digest((evidence / "layer.tar").read_bytes()) == checked["layer_diff_id"]
    assert checked["expected_plan"] == arm.PLAN
    assert not report["execution_authorized"] and not report["worker_started"]
    assert not checked["physical_target_verified"] and not checked["cross_isa_portability_verified"]
    assert arm.main(["--prepare"]) == arm.main(["--review"]) == 2


@pytest.mark.parametrize(
    "target,needle,change",
    [
        ("build.log", b"  /worker", b"  /other"),
        ("build.log", b"#2 1.01", b"#2 1.01 0"),
        ("build.log", b"writing image", b"wrong image"),
        ("aarch64.tar", b"worker.c", b"worker.x"),
        ("engine.txt", b"linux/arm64", b"linux/amd64"),
        ("aarch64.iid", b"sha256:", b"sha257:"),
        ("image.tar", b"\x7fELF", b"\x7fELX"),
        ("image.tar", b"index.json", b"wrong.json"),
        ("aarch64.metadata.json", b"dockerfile.v0", b"external"),
        ("aarch64.metadata.json", b"none", b"host"),
        ("aarch64.metadata.json", arm.BUILDER.encode(), b"other"),
        ("aarch64.metadata.json", arm.CONTEXT_SHA.encode(), b"e" * 64),
        ("aarch64.metadata.json", b"linux/arm64", b"linux/amd64"),
        (
            "aarch64.metadata.json",
            b'"containerimage.digest":',
            b'"containerimage.digest":"x","containerimage.digest":',
        ),
    ],
)
def test_review_rejects_mismatch(host, target, needle, change, capsys):
    path = _stage(host)
    f = path / target
    raw = f.read_bytes()
    assert needle in raw
    f.write_bytes(raw.replace(needle, change, 1))
    capsys.readouterr()
    assert arm.main(["--review"]) == 2 and not (path / "review").exists()
    assert capsys.readouterr().out == ""


@pytest.mark.parametrize(
    "key,value",
    [
        ("GITHUB_ACTOR_ID", "1"),
        ("GITHUB_TRIGGERING_ACTOR", "other"),
        ("GITHUB_RUN_ATTEMPT", "2"),
        ("TUC_REVIEWED", "x" * 40),
        ("binfmt", "not_visible"),
        ("binfmt", "unknown"),
    ],
)
def test_no_source_output_on_host_mismatch(host, monkeypatch, key, value):
    path, signal = host
    if key == "binfmt":
        signal[key] = value
    else:
        monkeypatch.setenv(key, value)
    assert arm.main(["--prepare"]) == 2 and not path.exists()


@pytest.mark.parametrize(
    "args", [[], ["--run"], ["--execute"], ["--prepare", "extra"], ["--review", "--prepare"]]
)
def test_no_launch_interface(host, args):
    assert arm.main(args) == 2


@pytest.mark.parametrize("kwargs", [{"cpu": "x86_64"}, {"marker": False}])
def test_wrong_program(host, kwargs):
    path = _stage(host, **kwargs)
    assert arm.main(["--review"]) == 2 and not (path / "review").exists()


@pytest.mark.parametrize(
    "kind", [tarfile.SYMTYPE, tarfile.LNKTYPE, tarfile.FIFOTYPE, tarfile.CHRTYPE]
)
def test_reject_special_entries(kind):
    info = tarfile.TarInfo("index.json")
    info.type = kind
    with pytest.raises(ValueError):
        arm._records(info.tobuf() + bytes(1536))


def test_reject_archive_tricks():
    header = tarfile.TarInfo("manifest.json")
    header.size = 1
    entry = header.tobuf() + b"x" + bytes(511)
    for data in (
        entry + entry + bytes(1024),
        entry + bytes(1024) + b"x" * 512,
        _archive({"../outside": b"bad"}),
        bytes(2 * arm.LAYER + 512),
    ):
        with pytest.raises(ValueError):
            arm._records(data)


def test_manually_approved_build_only():
    workflow = (ROOT / ".github/workflows/cpu-isa-arm-build.yml").read_text()
    assert "on:\n  workflow_dispatch:" in workflow and "contents: read" in workflow
    assert "github.ref == 'refs/heads/main' && github.ref_protected" in workflow
    assert (
        "github.actor_id == '159765997'" in workflow
        and "github.triggering_actor == 'kirchherr'" in workflow
    )
    assert "inputs.reviewed_commit == github.sha" in workflow
    assert "runs-on: ubuntu-24.04-arm" in workflow
    assert "persist-credentials: false" in workflow
    assert "--network=none --no-cache --pull --load" in workflow
    assert "--only-binary=:all:" in workflow and "--require-hashes" in workflow
    assert "default: false" in workflow and "if: inputs.retain_image" in workflow
    assert "retention-days: 3" in workflow and "if-no-files-found: error" in workflow
    assert (
        workflow.index("--hosted aarch64")
        < workflow.index("--prepare")
        < workflow.index("buildx build")
        < workflow.index("--review")
        < workflow.index("uses: actions/upload-artifact")
    )
    assert workflow.count("uses:") == 2
    assert "actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1" in workflow
    assert "actions/upload-artifact@cf430e030ddbb5b0abf93d22962f4752f3646cd9" in workflow
    assert arm.CONTEXT_SHA in workflow
    for extra in (
        "--push",
        "--execute",
        "--preflight",
        "docker run",
        "docker start",
        "container run",
        "pull_request",
        "push:",
        ": write",
        "secrets.",
        "sudo ",
        "self-hosted",
    ):
        assert extra not in workflow
    lock = (ROOT / "requirements/cpu-isa-arm.txt").read_text()
    wheel = "f9e75681b59ddaa5e659898085ae0eaea229d054f2ac0c7e563a62205a700121"
    assert lock.strip() == "numpy==2.4.4 --hash=sha256:" + wheel
