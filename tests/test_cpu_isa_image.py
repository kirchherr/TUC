"""Synthetic headers only. No machine instructions, build or native invocation."""

from __future__ import annotations

import json
import struct
import tarfile
from hashlib import sha256

import pytest

from examples.cpu_isa_image import inspect_worker_image


def _header(machine=62):
    # A data fixture with an inert zero-filled payload, kept in memory.
    data = bytearray(512)
    data[:7] = b"\x7fELF\x02\x01\x01"
    struct.pack_into("<HHIQQ", data, 16, 2, machine, 1, 0x40100, 64)
    struct.pack_into("<HHH", data, 52, 64, 56, 3)
    struct.pack_into("<II6Q", data, 64, 1, 5, 0, 0x40000, 0, 512, 512, 4096)
    struct.pack_into("<II6Q", data, 120, 0x6474E551, 6, 0, 0, 0, 0, 0, 16)
    struct.pack_into("<II6Q", data, 176, 0x6474E552, 4, 288, 0x40120, 0, 32, 32, 1)
    return bytes(data)


def _inputs(*, cpu="x86_64", worker=None, path="worker", mode=0o555, kind=tarfile.REGTYPE):
    worker = _header(183 if cpu == "aarch64" else 62) if worker is None else worker
    info = tarfile.TarInfo(path)
    info.type, info.mode, info.size = kind, mode, len(worker)
    layer = info.tobuf(format=tarfile.USTAR_FORMAT) + worker + bytes(1024)
    config = {
        "os": "linux",
        "architecture": "arm64" if cpu == "aarch64" else "amd64",
        "config": {"Entrypoint": ["/worker"], "Cmd": ["--preflight"], "User": "10001:10001"},
        "rootfs": {"type": "layers", "diff_ids": ["sha256:" + sha256(layer).hexdigest()]},
    }
    return _with_config(
        {"cpu": cpu, "layer": layer, "worker_sha256": sha256(worker).hexdigest()},
        json.dumps(config).encode(),
    )


def _with_config(values, raw):
    return {**values, "config": raw, "config_digest": "sha256:" + sha256(raw).hexdigest()}


@pytest.mark.parametrize("target", ["x86_64", "aarch64"])
def test_layout_preserves_unverified_claims(target):
    request = _inputs(cpu=target)
    result = inspect_worker_image(**request)
    assert result["scope"] == "static_image_layout_only"
    assert result["platform"] == ("linux/amd64" if target == "x86_64" else "linux/arm64")
    assert result["worker_sha256"] == request["worker_sha256"]
    assert result["layer_diff_id"] == "sha256:" + sha256(request["layer"]).hexdigest()
    assert result["source_provenance_verified"] is False
    assert result["physical_target_verified"] is False
    assert result["execution_authorized"] is False
    assert result["cross_isa_portability_verified"] is False


def test_overlapping_writable_and_executable_load_ranges():
    raw = bytearray(_header())
    struct.pack_into("<H", raw, 56, 4)
    struct.pack_into("<Q", raw, 24, 0x40180)
    struct.pack_into("<II6Q", raw, 232, 1, 6, 384, 0x40180, 0, 64, 64, 4096)
    with pytest.raises(ValueError):
        inspect_worker_image(**_inputs(worker=bytes(raw)))


@pytest.mark.parametrize(
    ("offset", "encoding", "value"),
    [
        (0, "B", 0),
        (4, "B", 1),
        (5, "B", 2),
        (7, "B", 255),
        (8, "B", 1),
        (16, "H", 3),
        (18, "H", 183),
        (20, "I", 0),
        (24, "Q", 0x40000),
        (24, "Q", 0x40200),
        (32, "Q", 512),
        (48, "I", 1),
        (52, "H", 0),
        (54, "H", 55),
        (56, "H", 0),
        (56, "H", 65),
        (56, "H", 9),
        (64, "I", 2),
        (64, "I", 3),
        (68, "I", 7),
        (72, "Q", 1),
        (80, "Q", 2**64 - 1),
        (96, "Q", 513),
        (104, "Q", 256),
        (112, "Q", 3),
        (124, "I", 7),
        (176, "I", 0),
        (216, "Q", 0),
    ],
)
def test_bad_program_header_even_with_matching_hashes(offset, encoding, value):
    raw = bytearray(_header())
    struct.pack_into("<" + encoding, raw, offset, value)
    with pytest.raises(ValueError):
        inspect_worker_image(**_inputs(worker=bytes(raw)))


@pytest.mark.parametrize(
    "change",
    [
        {"cpu": "arm"},
        {"cpu": "aarch64"},
        {"cpu": None},
        {"cpu": []},
        {"worker_sha256": "0" * 64},
        {"config_digest": "sha256:" + "0" * 64},
        {"layer": b""},
        {"layer": b"A" * (8 * 1024 * 1024 + 1)},
        {"layer": bytearray(4096)},
        {"config": b"\0" * 65537},
        {"config": None},
    ],
    ids=[
        "unknown",
        "wrong-cpu",
        "null",
        "array",
        "binary-hash",
        "config-hash",
        "empty",
        "oversize",
        "mutable",
        "large-config",
        "no-config",
    ],
)
def test_reject_unsupported_request(change):
    with pytest.raises(ValueError):
        inspect_worker_image(**{**_inputs(), **change})


@pytest.mark.parametrize(
    "kwargs",
    [
        {"path": "../worker"},
        {"path": "/worker"},
        {"path": "private/worker"},
        {"kind": tarfile.SYMTYPE},
        {"kind": tarfile.LNKTYPE},
        {"kind": tarfile.CHRTYPE},
        {"kind": tarfile.XHDTYPE},
        {"mode": 0o755},
        {"mode": 0o4555},
        {"worker": b""},
    ],
)
def test_require_one_regular_read_only_file(kwargs):
    with pytest.raises(ValueError):
        inspect_worker_image(**_inputs(**kwargs))


@pytest.mark.parametrize("corrupt", ["tail", "member", "header", "truncate"])
def test_bad_layer_even_if_config_matches(corrupt):
    req = _inputs()
    data = req["layer"]
    raw = {
        "tail": data[:-1] + b"!",
        "member": data[:1024] + data,
        "header": b"!" + data[1:],
        "truncate": data[:-512],
    }[corrupt]
    config = json.loads(req["config"])
    config["rootfs"]["diff_ids"] = ["sha256:" + sha256(raw).hexdigest()]
    req["layer"] = raw
    with pytest.raises(ValueError):
        inspect_worker_image(**_with_config(req, json.dumps(config).encode()))


@pytest.mark.parametrize(
    ("field", "value"),
    [
        ("os", "windows"),
        ("Config", {}),
        ("architecture", "arm64"),
        ("variant", "v8"),
        ("rootfs", {"type": "layers", "diff_ids": []}),
        ("config", None),
        ("config.User", "0"),
        ("config.Cmd", ["--execute"]),
        ("config.Entrypoint", ["/other"]),
        ("config.Healthcheck", {}),
        ("config.Env", ["UNKNOWN=1"]),
        ("config.WorkingDir", "/tmp"),
        ("config.Volumes", {}),
        ("config.ArgsEscaped", 1),
    ],
)
def test_config_drift(field, value):
    req = _inputs()
    config = json.loads(req["config"])
    if "." in field:
        config["config"][field.split(".")[1]] = value
    else:
        config[field] = value
    with pytest.raises(ValueError):
        inspect_worker_image(**_with_config(req, json.dumps(config).encode()))


@pytest.mark.parametrize(
    "data",
    [
        b"\xff",
        b"[]",
        b'{"a":NaN}',
        b"[" * 1100 + b"]" * 1100,
        b'{"a":1,"a":2}',
        b'{"x":1e9999}',
        b'{"private":' + b"9" * 5000 + b"}",
    ],
    ids=["encoding", "type", "nan", "depth", "duplicate", "infinite", "integer"],
)
def test_bad_config_does_not_leak_input(data):
    with pytest.raises(ValueError, match="^CPU image review rejected$"):
        inspect_worker_image(**_with_config(_inputs(), data))
