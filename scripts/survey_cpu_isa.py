"""Read bounded Linux host signals. Never build, start Docker or run a target."""

from __future__ import annotations

import json
import os
import re
import struct
import sys
from itertools import islice
from pathlib import Path

_TARGETS = {"x86_64": (62, "X64", "amd64"), "aarch64": (183, "ARM64", "arm64")}
_PROC = Path("/proc")
_HANDLERS = _PROC / "sys/fs/binfmt_misc"


def _require(ok: bool) -> None:
    if not ok:
        raise ValueError("host check rejected")


def _read(path: Path, limit: int) -> bytes:
    _require(not path.is_symlink())
    with path.open("rb") as stream:
        data = stream.read(limit + 1)
    _require(0 < len(data) <= limit)
    return data


def _matches(entry: bytes, machine: int) -> bool:
    # Linux reports offsets and masked binary prefixes in binfmt_misc.
    # A worker has no filename extension and is an ET_EXEC file, unlike many interpreters.
    lines = entry.splitlines()
    _require(bool(lines) and lines[0] in (b"enabled", b"disabled"))
    if lines[0] == b"disabled":
        return False
    parts: dict[bytes, bytes] = {}
    for line in lines[1:]:
        key, _, value = line.partition(b" ")
        if key in (b"offset", b"magic", b"mask", b"extension"):
            _require(key not in parts)
            parts[key] = value
    if b"extension" in parts:
        _require(len(parts) == 1 and parts[b"extension"].startswith(b"."))
        return False
    _require(re.fullmatch(rb"[0-9]{1,3}", parts[b"offset"]) is not None)
    offset = int(parts[b"offset"])
    magic = bytes.fromhex(parts[b"magic"].decode("ascii"))
    mask = (
        bytes.fromhex(parts[b"mask"].decode("ascii")) if b"mask" in parts else b"\xff" * len(magic)
    )
    _require(0 < len(magic) == len(mask) <= 256)
    for abi in (0, 3):
        prefix = b"\x7fELF\x02\x01\x01" + bytes([abi]) + bytes(8) + struct.pack("<HH", 2, machine)
        # Conservatively treat unconstrained later bytes as a possible match.
        if all(
            (actual ^ wanted) & bits == 0
            for actual, wanted, bits in zip(prefix[offset:], magic, mask, strict=False)
        ):
            return True
    return False


def _handlers(machine: int) -> str:
    status = _HANDLERS / "status"
    if not status.exists():
        return "not_visible"
    state = _read(status, 64).strip()
    if state == b"disabled":
        return "disabled"
    _require(state == b"enabled")
    paths = list(islice(_HANDLERS.iterdir(), 67))
    _require(len(paths) <= 66)
    for path in paths:
        if path.name not in ("register", "status"):
            _require(not _matches(_read(path, 4096), machine))
    return "no_matching_handler"


def _hosted(runner_arch: str, docker_arch: str) -> dict[str, str]:
    env = os.environ
    _require(env.get("GITHUB_ACTIONS") == "true" and env.get("RUNNER_OS") == "Linux")
    _require(env.get("RUNNER_ENVIRONMENT") == "github-hosted")
    _require(env.get("RUNNER_ARCH") == runner_arch)
    _require(env.get("TUC_SERVER") == "linux/" + docker_arch)
    _require(env.get("GITHUB_REPOSITORY_ID") == "1260144654")
    _require(
        env.get("GITHUB_REF") == "refs/heads/main" and env.get("GITHUB_REF_PROTECTED") == "true"
    )
    _require(env.get("GITHUB_EVENT_NAME") == "workflow_dispatch")
    source = env["GITHUB_SHA"]
    _require(re.fullmatch("[0-9a-f]{40}", source) is not None)
    _require(source == env["GITHUB_WORKFLOW_SHA"] == env["TUC_CHECKOUT"])
    run, attempt = env["GITHUB_RUN_ID"], env["GITHUB_RUN_ATTEMPT"]
    for token in (run, attempt):
        _require(re.fullmatch("[1-9][0-9]{0,19}", token) is not None)
    return {
        "runner_arch": runner_arch,
        "daemon": docker_arch,
        "source": source,
        "run": run,
        "attempt": attempt,
    }


def survey(cpu: str, *, hosted: bool) -> dict[str, object]:
    machine, runner_arch, docker_arch = _TARGETS[cpu]
    _require(sys.platform == "linux" and os.uname().machine == cpu)
    _require(sys.byteorder == "little" and struct.calcsize("P") == 8)
    # This one kernel link identifies the interpreter we are already running.
    with (_PROC / "self/exe").open("rb") as stream:
        elf = stream.read(20)
    _require(len(elf) == 20 and elf[:7] == b"\x7fELF\x02\x01\x01")
    _require(int.from_bytes(elf[18:20], "little") == machine)
    info = _read(_PROC / "cpuinfo", 1024 * 1024)
    if cpu == "x86_64":
        _require(re.search(rb"(?m)^vendor_id\s*:\s*(GenuineIntel|AuthenticAMD)$", info) is not None)
        _require(re.search(rb"(?m)^flags\s*:[^\n]*\blm\b", info) is not None)
    else:
        _require(re.search(rb"(?m)^CPU implementer\s*:\s*0x[0-9a-fA-F]+$", info) is not None)
        _require(re.search(rb"(?m)^Features\s*:[^\n]*\basimd\b", info) is not None)
    maps = _read(_PROC / "self/maps", 1024 * 1024).lower()
    _require(not any(tag in maps for tag in (b"qemu-", b"fexloader", b"/box64", b"rosetta")))
    return {
        "schema": "tuc.cpu_isa_host.v0",
        "scope": "linux_signals_only",
        "cpu": cpu,
        "interpreter_machine": machine,
        "binfmt": _handlers(machine),
        "github": _hosted(runner_arch, docker_arch) if hosted else None,
        "physical_target_verified": False,
        "build_authorized": False,
        "execution_authorized": False,
        "cross_isa_portability_verified": False,
    }


def main(args: list[str] | None = None) -> int:
    if args is None:
        args = sys.argv[1:]
    try:
        _require(len(args) == 2 and args[0] in ("--local", "--hosted") and args[1] in _TARGETS)
        result = json.dumps(
            survey(args[1], hosted=args[0] == "--hosted"),
            sort_keys=True,
            separators=(",", ":"),
            allow_nan=False,
        )
        _require(len(result) < 512)
        print(result)
        return 0
    except (OSError, KeyError, ValueError):
        print("CPU host signals rejected", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
