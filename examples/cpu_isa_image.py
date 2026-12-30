"""Inspect a proposed single-file CPU comparison image as bounded bytes only."""

from __future__ import annotations

import json
import struct
import tarfile
from hashlib import sha256
from typing import cast

from examples.bounded_compiler_emission import (
    _assert_plain_json,
    _object_without_duplicates,
    _reject_non_finite,
)
from examples.cpu_isa_plans import reviewed_plans

_MAX_LAYER = 8 * 1024 * 1024
_ELF = struct.Struct("<16sHHIQQQIHHHHHH")
_SEGMENT = struct.Struct("<IIQQQQQQ")
_MACHINES = {"x86_64": 62, "aarch64": 183}
_PT_LOAD, _PT_DYNAMIC, _PT_INTERP = 1, 2, 3
_PT_STACK, _PT_RELRO = 0x6474E551, 0x6474E552
_DEFAULT_PATH = "PATH=/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin"


def _require(ok: bool) -> None:
    if not ok:
        raise ValueError("CPU image review rejected")


def _layout(worker: bytes, machine: int) -> None:
    # Inspect the final stripped ELF independently of the builder's readelf checks.
    _require(len(worker) >= _ELF.size)
    ident, kind, arch, version, entry, offset, _, flags, size, stride, count, *_ = _ELF.unpack_from(
        worker
    )
    _require(ident[:7] == b"\x7fELF\x02\x01\x01" and ident[7] in (0, 3))
    _require(ident[8:] == bytes(8) and kind == 2 and arch == machine and version == 1)
    _require(flags == 0 and size == offset == _ELF.size and stride == _SEGMENT.size)
    _require(1 <= count <= 64 and offset + count * stride <= len(worker))
    entry_points = stacks = relro = 0
    ranges: list[tuple[int, int]] = []
    for i in range(count):
        tag, perms, start, address, _, length, memory, align = _SEGMENT.unpack_from(
            worker, offset + i * stride
        )
        _require(tag not in (_PT_DYNAMIC, _PT_INTERP))
        _require(start + length <= len(worker) and address + memory <= 1 << 64)
        if tag == _PT_LOAD:
            _require(memory > 0 and length <= memory and perms in (4, 5, 6))
            _require(align > 0 and align & (align - 1) == 0 and start % align == address % align)
            _require(all(address >= end or address + memory <= low for low, end in ranges))
            ranges.append((address, address + memory))
            if perms == 5 and address <= entry < address + length:
                _require(start + entry - address >= offset + count * stride)
                entry_points += 1
        elif tag == _PT_STACK:
            _require(perms == 6)
            stacks += 1
        elif tag == _PT_RELRO:
            _require(memory > 0 and perms == 4)
            relro += 1
    _require(entry_points == stacks == relro == 1)


def _worker(layer: bytes) -> bytes:
    # Read one regular header only. Never follow links, decompress or extract to disk.
    _require(len(layer) % 512 == 0 and len(layer) >= 2048)
    _require(layer[:100] == b"worker".ljust(100, b"\0"))
    header = tarfile.TarInfo.frombuf(layer[:512], "ascii", "strict")
    _require(header.type == tarfile.REGTYPE and header.name == "worker")
    _require(header.mode == 0o555 and header.uid == header.gid == 0 and not header.linkname)
    end = 512 + header.size
    _require(header.size >= _ELF.size and end + 1024 <= len(layer))
    _require(layer.count(b"\0", end) == len(layer) - end)
    return layer[512:end]


def _config(raw: bytes, platform: str, layer_digest: str) -> None:
    data = json.loads(
        raw.decode("utf-8"),
        object_pairs_hook=_object_without_duplicates,
        parse_constant=_reject_non_finite,
    )
    _assert_plain_json(data)
    _require(type(data) is dict and data.get("os") == "linux")
    _require(
        set(data) <= {"architecture", "os", "variant", "created", "history", "config", "rootfs"}
    )
    _require(data.get("architecture") == platform)
    _require(data.get("variant", "") in (("", "v8") if platform == "arm64" else ("",)))
    _require(data.get("rootfs") == {"type": "layers", "diff_ids": [layer_digest]})
    runtime = data.get("config")
    _require(type(runtime) is dict)
    expected = {"User": "10001:10001", "Entrypoint": ["/worker"], "Cmd": ["--preflight"]}
    _require(all(runtime.get(key) == value for key, value in expected.items()))
    _require(set(runtime) <= set(expected) | {"WorkingDir", "Env", "ArgsEscaped"})
    _require(runtime.get("WorkingDir", "/") == "/")
    _require(runtime.get("Env", []) in ([], [_DEFAULT_PATH]))
    _require(type(runtime.get("ArgsEscaped", False)) is bool)


def inspect_worker_image(
    *, cpu: str, config: bytes, layer: bytes, config_digest: str, worker_sha256: str
) -> dict[str, object]:
    """Cross-check a raw OCI config and uncompressed layer against separate build records.

    Supply the config digest from the image descriptor and the post-strip
    worker hash from the build. Agreement is necessary but cannot establish
    approved provenance, program semantics or the actual host architecture.
    """
    _require(type(cpu) is str and len(cpu) <= 8 and cpu in _MACHINES)
    _require(type(config) is bytes and 0 < len(config) <= 64 * 1024)
    _require(type(layer) is bytes and 0 < len(layer) <= _MAX_LAYER)
    _require(type(config_digest) is str and config_digest == "sha256:" + sha256(config).hexdigest())
    _require(type(worker_sha256) is str and len(worker_sha256) == 64)
    targets = cast(list[dict[str, str]], reviewed_plans()["targets"])
    (target,) = (item for item in targets if item["cpu"] == cpu)
    diff_id = "sha256:" + sha256(layer).hexdigest()
    try:
        _config(config, target["platform"].split("/")[1], diff_id)
        worker = _worker(layer)
        _require(sha256(worker).hexdigest() == worker_sha256)
        _layout(worker, _MACHINES[cpu])
    except (ValueError, RecursionError, tarfile.TarError, struct.error, OverflowError):
        raise ValueError("CPU image review rejected") from None
    return {
        "scope": "static_image_layout_only",
        "expected_plan": target["plan"],
        "platform": target["platform"],
        "config_digest": config_digest,
        "layer_diff_id": diff_id,
        "worker_sha256": worker_sha256,
        "source_provenance_verified": False,
        "physical_target_verified": False,
        "execution_authorized": False,
        "cross_isa_portability_verified": False,
    }
