"""Data-only fixtures for the host survey. No workers or remote connections."""

from __future__ import annotations

import json
from pathlib import Path
from types import SimpleNamespace

import pytest

from scripts import survey_cpu_isa as survey


@pytest.fixture
def host(monkeypatch, tmp_path):
    proc = tmp_path / "proc"
    handlers = proc / "sys/fs/binfmt_misc"
    handlers.mkdir(parents=True)
    (handlers / "status").write_bytes(b"enabled\n")
    (proc / "self").mkdir()
    (proc / "self/maps").write_bytes(b"fake python test mapping\n")
    monkeypatch.setattr(survey, "_PROC", proc)
    monkeypatch.setattr(survey, "_HANDLERS", handlers)
    monkeypatch.setattr(survey.sys, "platform", "linux")
    monkeypatch.setenv("GITHUB_ACTIONS", "true")
    monkeypatch.setenv("GITHUB_REPOSITORY_ID", "1260144654")
    monkeypatch.setenv("GITHUB_REF", "refs/heads/main")
    monkeypatch.setenv("GITHUB_REF_PROTECTED", "true")
    monkeypatch.setenv("GITHUB_EVENT_NAME", "workflow_dispatch")
    monkeypatch.setenv("GITHUB_SHA", "a" * 40)
    monkeypatch.setenv("GITHUB_WORKFLOW_SHA", "a" * 40)
    monkeypatch.setenv("TUC_CHECKOUT", "a" * 40)
    monkeypatch.setenv("GITHUB_RUN_ID", "123")
    monkeypatch.setenv("GITHUB_RUN_ATTEMPT", "1")
    monkeypatch.setenv("RUNNER_OS", "Linux")
    monkeypatch.setenv("RUNNER_ENVIRONMENT", "github-hosted")

    def select(cpu="x86_64"):
        arm = cpu == "aarch64"
        monkeypatch.setattr(survey.os, "uname", lambda: SimpleNamespace(machine=cpu), raising=False)
        monkeypatch.setenv("RUNNER_ARCH", "ARM64" if arm else "X64")
        monkeypatch.setenv("TUC_SERVER", "linux/arm64" if arm else "linux/amd64")
        (proc / "cpuinfo").write_bytes(
            b"CPU implementer : 0x41\nFeatures : fp asimd aes\n"
            if arm
            else b"vendor_id : GenuineIntel\nflags : fpu lm sse\n"
        )
        header = b"\x7fELF\x02\x01\x01" + bytes(9) + b"\x03\0"
        (proc / "self/exe").write_bytes(header + (b"\xb7\0" if arm else b"\x3e\0"))
        return proc, handlers

    return select


@pytest.mark.parametrize("cpu", ["x86_64", "aarch64"])
def test_linux_and_hosted_scope(host, capsys, cpu):
    host(cpu)
    for mode in ("--local", "--hosted"):
        assert survey.main([mode, cpu]) == 0
        captured = capsys.readouterr()
        assert len(captured.out.encode()) <= 512 and not captured.err
        result = json.loads(captured.out)
        assert result["cpu"] == cpu
        assert result["scope"] == "linux_signals_only"
        assert result["binfmt"] == "no_matching_handler"
        assert result["interpreter_machine"] == (62 if cpu == "x86_64" else 183)
        for claim in (
            "physical_target_verified",
            "cross_isa_portability_verified",
            "build_authorized",
            "execution_authorized",
        ):
            assert result[claim] is False
        if mode == "--hosted":
            assert result["github"]["source"] == "a" * 40
            assert result["github"]["run"] == "123"
        else:
            assert result["github"] is None


@pytest.mark.parametrize(
    ("key", "value"),
    [
        ("GITHUB_ACTIONS", "false"),
        ("GITHUB_REPOSITORY_ID", "123"),
        ("GITHUB_REF", "refs/pull/12/merge"),
        ("GITHUB_REF_PROTECTED", "false"),
        ("GITHUB_EVENT_NAME", "push"),
        ("GITHUB_SHA", "a" * 39),
        ("GITHUB_WORKFLOW_SHA", "b" * 40),
        ("TUC_CHECKOUT", "b" * 40),
        ("GITHUB_RUN_ID", "bad\nname"),
        ("GITHUB_RUN_ATTEMPT", "0"),
        ("RUNNER_OS", "Windows"),
        ("RUNNER_ARCH", "ARM64"),
        ("RUNNER_ENVIRONMENT", "self-hosted"),
        ("TUC_SERVER", "linux/arm64"),
        ("TUC_SERVER", "linux/amd64\nextra"),
    ],
)
def test_hosted_binding(host, monkeypatch, capsys, key, value):
    host()
    monkeypatch.setenv(key, value)
    assert survey.main(["--hosted", "x86_64"]) == 2
    result = capsys.readouterr()
    assert not result.out and result.err == "CPU host signals rejected\n"


_ARM = (
    b"enabled\ninterpreter /usr/bin/qemu-aarch64\nflags: POCF\noffset 0\n"
    b"magic 7f454c460201010000000000000000000200b700\n"
    b"mask ffffffffffffff00fffffffffffffffffeffffff\n"
)


def test_reject_only_matching_interpreter(host):
    _, handlers = host()
    (handlers / "renamed").write_bytes(_ARM)
    assert survey.main(["--local", "x86_64"]) == 0
    host("aarch64")
    assert survey.main(["--local", "aarch64"]) == 2
    (handlers / "renamed").write_bytes(_ARM.replace(b"enabled", b"disabled"))
    assert survey.main(["--local", "aarch64"]) == 0
    (handlers / "renamed").write_bytes(b"enabled\noffset 18\nmagic b700\n")
    assert survey.main(["--local", "aarch64"]) == 2


def test_missing_binfmt_visibility_is_explicit(host, monkeypatch):
    _, handlers = host()
    monkeypatch.setattr(survey, "_HANDLERS", handlers / "missing")
    report = survey.survey("x86_64", hosted=True)
    assert report["binfmt"] == "not_visible"
    assert report["physical_target_verified"] is False


def test_binfmt_limits_and_extensions(host):
    _, handlers = host()
    (handlers / "suffix").write_bytes(b"enabled\nextension .txt\n")
    assert survey.main(["--local", "x86_64"]) == 0
    for i in range(66):
        (handlers / str(i)).write_bytes(b"disabled\n")
    assert survey.main(["--local", "x86_64"]) == 2


def test_reject_mixed_descriptor(host):
    _, handlers = host()
    (handlers / "conflict").write_bytes(b"enabled\nextension .txt\noffset 18\nmagic 3e00\n")
    assert survey.main(["--local", "x86_64"]) == 2


def test_arm_requires_visible_cpu_features(host):
    proc, _ = host("aarch64")
    (proc / "cpuinfo").write_bytes(b"CPU implementer : 0x41\nFeatures : fp\n")
    assert survey.main(["--hosted", "aarch64"]) == 2


@pytest.mark.parametrize(
    "entry",
    [
        b"enabled\nmagic xyz",
        b"enabled\noffset 0\nmagic 7f454c46\nmask ff",
        b"enabled\noffset -1\nmagic 00",
        b"enabled\noffset 0\nmagic 00\nmagic 01",
        b"enabled\noffset 0\nmagic 7f454c46",
        b"enabled\noffset 21\nmagic 00",
        b"enabled\noffset 0\nmagic 0000\nmask 0000",
        b"enabled\noffset 0\nmagic ff\xff",
        pytest.param(b"x" * 4097, id="oversize-handler"),
        b"",
    ],
)
def test_unknown_or_ambiguous_interceptor_blocks(host, entry):
    _, handlers = host()
    (handlers / "handler").write_bytes(entry)
    assert survey.main(["--local", "x86_64"]) == 2


@pytest.mark.parametrize(
    ("file", "value"),
    [
        ("self/exe", b"\x7fELF"),
        ("self/exe", b"\x7fELF\x02\x01\x01" + bytes(11) + b"\xb7\0"),
        ("self/maps", b"private/path/qemu-user"),
        ("self/maps", b"/usr/lib/Rosetta"),
        ("self/maps", b"/tmp/FEXLoader"),
        pytest.param("self/maps", b"z" * 1048577, id="oversize-maps"),
        ("cpuinfo", b"vendor_id : GenuineIntel\nflags : lmx\n"),
        ("cpuinfo", b"CPU implementer : 0x41\nFeatures : fp asimd\n"),
        ("sys/fs/binfmt_misc/status", b"unexpected\n"),
    ],
)
def test_mismatched_host_signals_are_not_echoed(host, capsys, file, value):
    proc, _ = host()
    (proc / file).write_bytes(value)
    assert survey.main(["--local", "x86_64"]) == 2
    output = capsys.readouterr()
    assert not output.out and output.err == "CPU host signals rejected\n"


@pytest.mark.parametrize(
    "args",
    [
        [],
        ["--run"],
        ["--execute", "aarch64"],
        ["--local", "arm64"],
        ["--local", "x86_64", "--run"],
        ["--local", "aarch64"],
    ],
)
def test_closed_interface(host, args):
    host()
    assert survey.main(args) == 2


def test_manual_read_only_survey():
    path = Path(__file__).resolve().parents[1] / ".github/workflows/cpu-isa-host-survey.yml"
    text = path.read_text(encoding="utf-8")
    assert "on:\n  workflow_dispatch:\n\npermissions:\n  contents: read" in text
    assert "github.repository_id == '1260144654'" in text
    assert "github.actor_id == '159765997'" in text
    assert "github.ref == 'refs/heads/main' && github.ref_protected" in text
    assert "github.triggering_actor == 'kirchherr'" in text
    assert text.count("uses:") == 1
    assert "actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1" in text
    assert "persist-credentials: false" in text
    assert "runner: ubuntu-24.04\n" in text and "runner: ubuntu-24.04-arm\n" in text
    assert "scripts/survey_cpu_isa.py --hosted" in text
    assert "docker --host unix:///var/run/docker.sock version" in text
    for extra in (
        "pull_request",
        "push:",
        ": write",
        "secrets.",
        "docker run",
        "docker build",
        "buildx",
        "sudo ",
        "--execute",
        "--preflight",
    ):
        assert extra not in text
