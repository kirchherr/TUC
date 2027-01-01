"""Two bounded observations of the fixed ARM64 artifact on one reviewed hosted VM."""

from __future__ import annotations

import io
import json
import os
import re
import select
import subprocess
import sys
import tarfile
import time
import zipfile
from datetime import datetime
from hashlib import sha256
from pathlib import Path
from typing import Any

from examples.cpu_isa_image import inspect_worker_image
from examples.cpu_isa_transcript import Capture, _check
from scripts import cpu_isa_arm_gate as gate
from scripts import prepare_cpu_isa_arm as build
from scripts.cpu_isa_arm_gate import require

IMAGE = "sha256:4c10777900e9e1947d0fbc83b3a4402247739f3d9f52e7468d35638ab7aa0b0a"
DIFF = "sha256:d5986bc964b4ab7092b18fb51b963642c56458680eca51513c4f6dcbcf0965c7"
WORKER = "adfe5a2b0b4356d106cb9f00cacaff30be9be31f5dd8e8f5796a5a5fd2f5cb07"
REVIEW = "f51b9a88f734fa181c532559df39c4335e7849d0e9731406e650439cf5191c2f"
LIMITS = (
    "--platform=linux/arm64",
    "--pull=never",
    "--network=none",
    "--read-only",
    "--user=10001:10001",
    "--cap-drop=ALL",
    "--security-opt=no-new-privileges:true",
    "--pids-limit=8",
    "--memory=128m",
    "--memory-swap=128m",
    "--cpus=1",
    "--ipc=private",
    "--shm-size=4m",
    "--ulimit=core=0",
    "--ulimit=nofile=32:32",
    "--log-driver=none",
)
DOCKER = ("docker", "--host", "unix:///var/run/docker.sock")
SANDBOX = {
    "NetworkMode": "none",
    "ReadonlyRootfs": True,
    "Privileged": False,
    "AutoRemove": False,
    "Memory": 134217728,
    "MemorySwap": 134217728,
    "NanoCpus": 1000000000,
    "IpcMode": "private",
    "ShmSize": 4194304,
    "PidsLimit": 8,
    "SecurityOpt": ["no-new-privileges:true"],
    "CapDrop": ["ALL"],
    "Runtime": "runc",
}


def _encode(obj: object) -> bytes:
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), allow_nan=False).encode("ascii")


def _digest(data: bytes) -> str:
    return sha256(data).hexdigest()


def _load_bytes(raw: bytes) -> bytes:
    """Verify the entire ZIP before parsing it. Repack only two authenticated entries."""
    require(len(raw) == gate.SIZE and _digest(raw) == gate.ARCHIVE)
    expected = {
        "config.json": (943, IMAGE[7:]),
        "layer.tar": (601600, DIFF[7:]),
        "review.json": (1396, REVIEW),
    }
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        require(len(z.infolist()) == len(expected) and set(z.namelist()) == set(expected))
        files = {}
        for name, (size, digest) in expected.items():
            entry = z.getinfo(name)
            require(entry.file_size == size and entry.compress_type == zipfile.ZIP_DEFLATED)
            with z.open(entry) as stream:
                data = stream.read(size + 1)
            require(len(data) == size and _digest(data) == digest)
            files[name] = data
    build._context()
    review = build._json(files.pop("review.json"))
    origin = review["host"]["github"]
    require(origin["source"] == gate.SOURCE and origin["run"] == str(gate.BUILD))
    require(review["worker_started"] is False and review["execution_authorized"] is False)
    require(review["builder"] == build.BUILDER and review["context_sha256"] == build.CONTEXT_SHA)
    static = inspect_worker_image(
        cpu="aarch64",
        config=files["config.json"],
        layer=files["layer.tar"],
        config_digest=IMAGE,
        worker_sha256=WORKER,
    )
    require(_encode(static) == _encode(review["static_review"]))
    require(static["expected_plan"] == build.PLAN and static["layer_diff_id"] == DIFF)
    # A fresh untagged Docker archive. Never give the original ZIP or a raw export to Docker.
    files["manifest.json"] = _encode(
        [{"Config": "config.json", "RepoTags": [], "Layers": ["layer.tar"]}]
    )
    buf = io.BytesIO()
    with tarfile.open(fileobj=buf, mode="w", format=tarfile.USTAR_FORMAT) as tar:
        for name, body in sorted(files.items()):
            header = tarfile.TarInfo(name)
            header.mode, header.size = 0o400, len(body)
            tar.addfile(header, io.BytesIO(body))
    return buf.getvalue()


def _cli(*args: str, data: bytes = b"") -> bytes:
    proc = subprocess.run([*DOCKER, *args], input=data, capture_output=True, timeout=20, check=True)
    require(not proc.stderr and len(proc.stdout) <= build.SMALL)
    return proc.stdout


def _host() -> dict[str, Any]:
    require(os.environ["TUC_ARCHIVE"] == gate.ARCHIVE and "TUC_READ_TOKEN" not in os.environ)
    require(
        not any(
            os.environ.get(k)
            for k in (
                "DOCKER_HOST",
                "DOCKER_CONTEXT",
                "DOCKER_TLS_VERIFY",
                "DOCKER_API_VERSION",
            )
        )
    )
    result = build._host()
    require(
        _cli("version", "--format", "{{.Server.Os}}/{{.Server.Arch}}").strip() == b"linux/arm64"
    )
    version = build._json(_cli("version", "--format", "{{json .Server}}"))
    require(version["Version"] == "28.0.4" and version["GitCommit"] == "6430e49")
    (runc,) = [p["Version"] for p in version["Components"] if p["Name"] == "runc"]
    require(re.fullmatch(r"[a-zA-Z0-9._+-]{1,60}", runc) is not None)
    security = build._json(_cli("info", "--format", "{{json .SecurityOptions}}"))
    require("name=seccomp,profile=builtin" in security)
    # Keep a job-scoped fingerprint, never the VM boot ID or raw CPU/daemon inventory.
    boot = Path("/proc/sys/kernel/random/boot_id").read_bytes()
    require(re.fullmatch(rb"[0-9a-f-]{36}\n", boot) is not None)
    fingerprint = _digest(os.environ["GITHUB_RUN_ID"].encode("ascii") + b"\0" + boot)
    image = os.environ["TUC_VM_IMAGE"]
    require(re.fullmatch(r"[0-9]{8}\.[0-9]+\.[0-9]+", image) is not None)
    with Path("/proc/cpuinfo").open("rb") as stream:
        info = stream.read(1024 * 1024 + 1)
    require(0 < len(info) <= 1024 * 1024)
    ids = {}
    for key in ("implementer", "part"):
        (value,) = set(
            re.findall(rb"(?m)^CPU " + key.encode() + rb"\s*:\s*(0x[0-9a-fA-F]{1,8})$", info)
        )
        ids[key] = value.decode("ascii")
    return {
        "signals": result,
        "boot_commitment": fingerprint,
        "cpu": ids,
        "vm_image": image,
        "docker": version["Version"],
        "engine_commit": version["GitCommit"],
        "runc": runc,
        "seccomp": "builtin",
    }


def _image() -> None:
    (row,) = build._json(_cli("image", "inspect", IMAGE))
    require(row["Id"] == IMAGE and row["Os"] == "linux" and row["Architecture"] == "arm64")
    require(row["RootFS"] == {"Type": "layers", "Layers": [DIFF]})
    cfg = row["Config"]
    require(cfg["User"] == "10001:10001" and cfg["Entrypoint"] == ["/worker"])
    require(cfg["Cmd"] == ["--preflight"] and not cfg.get("Volumes") and not cfg.get("Healthcheck"))


def _inspect(cid: str, mode: str) -> dict[str, Any]:
    (row,) = build._json(_cli("inspect", "--type=container", cid))
    if not isinstance(row, dict):
        raise ValueError("invalid container metadata")
    require(row["Id"] == cid and row["Image"] == IMAGE)
    require(row["Path"] == "/worker" and row["Args"] == [mode])
    return row


def _controls(row: dict[str, Any], mode: str, *, finished: bool) -> None:
    cfg, host, state = row["Config"], row["HostConfig"], row["State"]
    require(row["Platform"] == "linux" and row["RestartCount"] == 0 and row["Mounts"] == [])
    require(cfg["Image"] == IMAGE and cfg["User"] == "10001:10001" and cfg["WorkingDir"] == "/")
    require(cfg["Entrypoint"] == ["/worker"] and cfg["Cmd"] == [mode])
    require(cfg["Env"] == ["PATH=/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin"])
    require(
        not any(
            cfg.get(k)
            for k in ("Tty", "OpenStdin", "AttachStdin", "Volumes", "ExposedPorts", "Healthcheck")
        )
    )
    require(_encode({k: host[k] for k in SANDBOX}) == _encode(SANDBOX))
    require(
        not any(
            host.get(k)
            for k in (
                "Binds",
                "VolumesFrom",
                "Mounts",
                "Tmpfs",
                "Devices",
                "DeviceRequests",
                "DeviceCgroupRules",
                "CapAdd",
                "GroupAdd",
                "Links",
                "Init",
                "PublishAllPorts",
                "PortBindings",
                "ExtraHosts",
                "Sysctls",
                "CgroupParent",
                "ContainerIDFile",
            )
        )
    )
    disable = host.get("OomKillDisable", True)
    require(disable is False or (finished and disable is None))
    require(all(host.get(k) in ("", "private", None) for k in ("PidMode", "UTSMode")))
    require(host.get("UsernsMode") != "host" and host["LogConfig"]["Type"] == "none")
    require(host["RestartPolicy"]["Name"] in ("", "no"))
    require(
        len(host["Ulimits"]) == 2
        and {r["Name"]: (r["Soft"], r["Hard"]) for r in host["Ulimits"]}
        == {"core": (0, 0), "nofile": (32, 32)}
    )
    require(state["Status"] == ("exited" if finished else "created"))
    require(
        all(state[k] is False for k in ("Running", "Paused", "Restarting", "OOMKilled", "Dead"))
    )
    require(
        state["Error"] == ""
        and state["Pid"] == 0
        and type(state["ExitCode"]) is int
        and state["ExitCode"] == 0
    )
    if finished:
        start, end = [datetime.fromisoformat(state[k]) for k in ("StartedAt", "FinishedAt")]
        require(
            datetime.fromisoformat(row["Created"]) <= start
            and 0 < (end - start).total_seconds() <= 20
        )
    else:
        require(all(state[k].startswith("0001-") for k in ("StartedAt", "FinishedAt")))


def _capture(proc: subprocess.Popen[bytes], start: float) -> Capture:
    if proc.stdout is None or proc.stderr is None:
        raise ValueError("missing worker output channel")
    streams = [proc.stdout, proc.stderr]
    stdout = bytearray()
    while streams:
        left = start + 20 - time.monotonic()
        require(left > 0)
        ready, _, _ = select.select(streams, [], [], left)
        require(bool(ready))
        for stream in ready:
            data = os.read(stream.fileno(), 513 - len(stdout) if stream is proc.stdout else 1)
            if not data:
                streams.remove(stream)
            else:
                require(stream is proc.stdout and len(stdout) + len(data) <= 512)
                stdout.extend(data)
    status = proc.wait(timeout=max(0.0, start + 20 - time.monotonic()))
    require(0 < time.monotonic() - start <= 20)
    return Capture(status, bytes(stdout), b"")


def _start(cid: str) -> Capture:
    start = time.monotonic()
    with subprocess.Popen(
        [*DOCKER, "start", "--attach", cid],
        stdin=subprocess.DEVNULL,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        bufsize=0,
    ) as proc:
        try:
            return _capture(proc, start)
        finally:
            if proc.poll() is None:
                proc.kill()


def _observe(*, execute: bool) -> dict[str, Any]:
    mode = "--execute" if execute else "--preflight"
    _image()
    cid = _cli("create", *LIMITS, IMAGE, mode).decode("ascii").strip()
    require(re.fullmatch("[0-9a-f]{64}", cid) is not None)
    try:
        before = _inspect(cid, mode)
        _controls(before, mode, finished=False)
        # A failed job must distinguish a rejected setup from an attempted start.
        print("ARM worker start requested", flush=True)
        captured = _start(cid)
        print("ARM worker capture complete", flush=True)
        after = _inspect(cid, mode)
        _controls(after, mode, finished=True)
        for key in ("Created", "Name", "Config"):
            require(_encode(before[key]) == _encode(after[key]))
        # Moby 28 defaults this pointer to false on create. At start it clears the
        # pointer on hosts without the disable switch. Both ends were checked above.
        original, final = before["HostConfig"], after["HostConfig"]
        require(_encode({**original, "OomKillDisable": final["OomKillDisable"]}) == _encode(final))
        _check(captured, "aarch64", build.PLAN, executed=execute)
    finally:
        # Only the freshly created, image- and command-bound container may be stopped.
        last = _inspect(cid, mode)
        if last["State"]["Running"]:
            require(_cli("stop", "--time=1", cid).strip() == cid.encode())
        require(_cli("rm", cid).strip() == cid.encode())
    return {
        "container_sha256": _digest(cid.encode("ascii")),
        "created": before["Created"],
        "started": after["State"]["StartedAt"],
        "finished": after["State"]["FinishedAt"],
        "removed": True,
        "controls": SANDBOX,
        "host_mounts": 0,
        "devices": 0,
        "restarts": 0,
        "oom": False,
        "oom_kill_disable": [original["OomKillDisable"], final["OomKillDisable"]],
        "exit": captured.exit_code,
        "stderr_bytes": len(captured.stderr),
        "stdout": captured.stdout.decode("ascii"),
        "stdout_sha256": _digest(captured.stdout),
    }


def check_observation(record: dict[str, Any], *, execute: bool) -> Capture:
    """Recheck a bounded receipt offline. The caller must establish origin separately."""
    require(
        set(record)
        == {
            "container_sha256",
            "created",
            "started",
            "finished",
            "removed",
            "controls",
            "host_mounts",
            "devices",
            "restarts",
            "oom",
            "oom_kill_disable",
            "exit",
            "stderr_bytes",
            "stdout",
            "stdout_sha256",
        }
    )
    require(re.fullmatch(r"[a-f0-9]{64}", record["container_sha256"]) is not None)
    created, started, finished = [
        datetime.fromisoformat(record[k]) for k in ("created", "started", "finished")
    ]
    require(created.tzinfo is not None and created <= started)
    require(0 < (finished - started).total_seconds() <= 20)
    require(record["removed"] is True and record["oom"] is False)
    require(_encode(record["oom_kill_disable"]) in (b"[false,false]", b"[false,null]"))
    for key in ("restarts", "host_mounts", "devices", "stderr_bytes"):
        require(type(record[key]) is int and record[key] == 0)
    require(_encode(record["controls"]) == _encode(SANDBOX))
    line = record["stdout"].encode("ascii")
    require(record["stdout_sha256"] == _digest(line))
    captured = Capture(record["exit"], line, b"")
    _check(captured, "aarch64", build.PLAN, executed=execute)
    return captured


def _accepted(root: Path, header: dict[str, Any]) -> tuple[str, str, dict[str, Any]]:
    raw = build._read(root / "preflight.json", 8192)
    receipt = build._json(raw)
    token = build._read(root / "confirmation", 96).decode("ascii")
    require(re.fullmatch(r"[1-9][0-9]{0,19} [a-f0-9]{64}\n", token) is not None)
    decision, proof = token.split()
    require(decision != os.environ["GITHUB_RUN_ID"] and proof == _digest(raw))
    require(_encode(receipt) + b"\n" == raw and _encode(receipt["binding"]) == _encode(header))
    require(set(receipt) == {"binding", "preflight"})
    pre = receipt["preflight"]
    check_observation(pre, execute=False)
    return decision, proof, pre


def _run(root: Path, *, execute: bool) -> bytes:
    host = _host()
    archive = _load_bytes(build._read(root / "review.zip", gate.SIZE))
    binding = {
        "host": host,
        "build": gate.BUILD,
        "source": gate.SOURCE,
        "archive": gate.ARCHIVE,
        "image": IMAGE,
        "layer": DIFF,
        "worker": WORKER,
        "plan": build.PLAN,
        "context": build.CONTEXT_SHA,
    }
    step = "execute" if execute else "preflight"
    # An interrupted attempt is consumed. Never retry a start in this job.
    with (root / (step + ".intent")).open("xb") as file:
        file.write(_encode(binding))
    record: dict[str, Any] = {"binding": binding}
    if execute:
        decision, proof, previous = _accepted(root, binding)
        record.update(decision=decision, preflight_sha256=proof)
    else:
        _cli("image", "load", "--quiet", data=archive)
    outcome = _observe(execute=execute)
    check_observation(outcome, execute=execute)
    require(_encode(_host()) == _encode(host))
    if execute:
        require(outcome["container_sha256"] != previous["container_sha256"])
        require(
            datetime.fromisoformat(outcome["created"])
            > datetime.fromisoformat(previous["finished"])
        )
    record[step] = outcome
    raw = _encode(record) + b"\n"
    require(len(raw) <= 8192)
    with (root / (step + ".json")).open("xb") as file:
        file.write(raw)
    return raw


def _failure_site(error: Exception) -> int:
    """Only expose the final line number in this reviewed collector."""
    location = 0
    trace = error.__traceback__
    while trace is not None:
        if trace.tb_frame.f_globals is globals():
            location = trace.tb_lineno
        trace = trace.tb_next
    return location


def main(args: list[str]) -> int:
    try:
        require(args in (["--preflight"], ["--execute"]))
        temp = Path(os.environ["RUNNER_TEMP"])
        root = temp / "tuc-arm-observe"
        require(temp.resolve() == temp and root.is_dir() and not root.is_symlink())
        raw = _run(root, execute=args == ["--execute"])
        # Emit only a validated transcript and the bounded observation, never raw errors.
        print("ARM observation", _digest(raw), raw.decode("ascii").rstrip())
        return 0
    except (
        OSError,
        ValueError,
        TypeError,
        LookupError,
        RecursionError,
        AttributeError,
        subprocess.SubprocessError,
        tarfile.TarError,
        zipfile.BadZipFile,
        OverflowError,
    ) as error:
        print("ARM observation rejected at collector line", _failure_site(error), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
