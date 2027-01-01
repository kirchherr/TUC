"""Inert fixtures only. No Docker, GitHub calls, compiler or worker starts."""

from __future__ import annotations

import io
import json
import re
import tarfile
import zipfile
from copy import deepcopy
from pathlib import Path
from types import SimpleNamespace

import pytest

from scripts import cpu_isa_arm_gate as gate
from scripts import observe_cpu_isa_arm as arm

ROOT = Path(__file__).resolve().parents[1]
COMMIT = "a" * 40
PROOF = "b" * 64


def _dispatch():
    return dict(
        repository={"id": gate.PROJECT, "full_name": gate.REPO},
        head_repository={"id": gate.PROJECT},
        actor={"id": gate.OWNER},
        triggering_actor={"id": gate.OWNER},
        event="workflow_dispatch",
        run_attempt=1,
        head_branch="main",
        head_sha=COMMIT,
        status="completed",
        conclusion="success",
        workflow_id=99,
        id=102,
        run_number=2,
        display_title="ARM64 authorize " + PROOF,
    )


@pytest.fixture
def api(monkeypatch):
    current = dict(
        _dispatch(),
        id=101,
        run_number=1,
        status="in_progress",
        display_title="ARM64 preflight " + gate.ARCHIVE,
    )
    decision = _dispatch()
    job = dict(
        name="Confirm preflight",
        conclusion="success",
        run_id=102,
        head_sha=COMMIT,
        status="completed",
    )
    data = {"workflow_runs": [current, decision], "total_count": 2}
    jobs = {"jobs": [job]}

    def read(path):
        if (
            path == f"workflows/{gate.WORKFLOW}/runs?event=workflow_dispatch&branch=main"
            f"&head_sha={COMMIT}&per_page=20"
        ):
            return data
        assert path == "runs/102/attempts/1/jobs"
        return jobs

    monkeypatch.setattr(gate, "_request", read)
    return current, decision, job, data, jobs


def test_separate_proof(api):
    assert gate.confirmation(COMMIT, 101, PROOF) == 102
    assert gate.confirmation(COMMIT, 101, "0" * 64) is None
    api[1]["status"] = "queued"
    assert gate.confirmation(COMMIT, 101, PROOF) is None


@pytest.mark.parametrize(
    ("which", "key", "value"),
    [
        (0, "run_attempt", 2),
        (0, "status", "completed"),
        (0, "display_title", "ARM64 preflight"),
        (1, "run_attempt", 2),
        (1, "conclusion", "cancelled"),
        (1, "run_number", 1),
        (1, "event", "push"),
        (1, "actor", {"id": 99}),
        (1, "triggering_actor", {"id": 99}),
        (1, "head_sha", "c" * 40),
        (1, "head_branch", "test"),
        (1, "head_repository", {"id": 17}),
        (1, "workflow_id", 1),
        (1, "repository", {"id": gate.PROJECT, "full_name": "another/repo"}),
        (2, "name", "Observe fixed ARM64 worker"),
        (2, "conclusion", "skipped"),
        (2, "run_id", 103),
        (2, "head_sha", "d" * 40),
        (2, "status", "queued"),
        (3, "total_count", 21),
        (4, "jobs", []),
    ],
)
def test_unrelated_or_skipped_confirmation(api, which, key, value):
    api[which][key] = value
    with pytest.raises(ValueError):
        gate.confirmation(COMMIT, 101, PROOF)


def test_duplicate_decision(api):
    api[3]["workflow_runs"].append(dict(api[1], id=103))
    api[3]["total_count"] += 1
    with pytest.raises(ValueError):
        gate.confirmation(COMMIT, 101, PROOF)


@pytest.mark.parametrize(
    "location",
    [
        "http://host.blob.core.windows.net/x?y",
        "https://another.invalid/x?a",
        "https://x.blob.core.windows.net.attacker.invalid/a?b",
        "https://name@x.blob.core.windows.net/x?b",
        "https://x.blob.core.windows.net/x",
        "https://x.blob.core.windows.net/a?b#f",
        "file:///tmp/x",
    ],
)
def test_no_arbitrary_storage_redirect(monkeypatch, location):
    monkeypatch.setattr(gate.http.client, "HTTPSConnection", lambda *a, **k: pytest.fail("network"))
    with pytest.raises(ValueError):
        gate._download(location)


@pytest.mark.parametrize(
    ("field", "bad"),
    [
        ("expired", True),
        ("id", 1),
        ("digest", "x"),
        ("name", "other"),
        ("size_in_bytes", gate.SIZE + 1),
        ("workflow_run", {"id": 3}),
    ],
)
def test_archive_rejected_before_fetch(monkeypatch, field, bad):
    meta = dict(
        id=gate.ARTIFACT,
        expired=False,
        digest="sha256:" + gate.ARCHIVE,
        name=f"arm64-image-review-{gate.BUILD}",
        size_in_bytes=gate.SIZE,
        workflow_run=dict(id=gate.BUILD, head_sha=gate.SOURCE),
    )
    meta[field] = bad
    run = dict(_dispatch(), id=gate.BUILD, head_sha=gate.SOURCE, workflow_id=474654155)

    def request(path):
        return {f"runs/{gate.BUILD}": run, f"artifacts/{gate.ARTIFACT}": meta}[path]

    monkeypatch.setattr(gate, "_request", request)
    with pytest.raises(ValueError):
        gate.fetch_build()


def test_pinned_zip_only():
    for value in (b"", b"0" * gate.SIZE, b"0" * (gate.SIZE + 1)):
        with pytest.raises(ValueError):
            arm._load_bytes(value)


@pytest.mark.parametrize(
    "problem",
    ["extra", "wrong_size", "wrong_digest", "wrong_run", "wrong_plan", "incorrect_review", None],
)
def test_only_authenticated_bytes_repacked(monkeypatch, problem):
    config = b"c" * 943
    layer = b"l" * 601600
    monkeypatch.setattr(arm, "IMAGE", "sha256:" + arm._digest(config))
    monkeypatch.setattr(arm, "DIFF", "sha256:" + arm._digest(layer))
    static = dict(expected_plan=arm.build.PLAN, layer_diff_id=arm.DIFF)
    origin = dict(run=str(gate.BUILD), source=gate.SOURCE)
    if problem == "wrong_run":
        origin["run"] = "7"
    review = dict(
        host=dict(github=origin),
        worker_started=False,
        execution_authorized=False,
        builder=arm.build.BUILDER,
        context_sha256=arm.build.CONTEXT_SHA,
        static_review=dict(static),
    )
    if problem == "wrong_plan":
        review["static_review"]["expected_plan"] = "wrong"
    raw = arm._encode(review).ljust(1396)
    monkeypatch.setattr(arm, "REVIEW", arm._digest(raw))
    monkeypatch.setattr(arm, "inspect_worker_image", lambda **kw: static)
    file = io.BytesIO()
    with zipfile.ZipFile(file, "w", compression=zipfile.ZIP_DEFLATED) as z:
        z.writestr("review.json", raw if problem != "incorrect_review" else b"r" * 1396)
        z.writestr("config.json", config if problem != "wrong_size" else config[:-1])
        z.writestr("layer.tar", layer if problem != "wrong_digest" else b"x" * 601600)
        if problem == "extra":
            z.writestr("../bad", b"x")
    data = file.getvalue()
    monkeypatch.setattr(gate, "ARCHIVE", arm._digest(data))
    monkeypatch.setattr(gate, "SIZE", len(data))
    if problem:
        with pytest.raises(ValueError):
            arm._load_bytes(data)
        return
    with tarfile.open(fileobj=io.BytesIO(arm._load_bytes(data)), mode="r:") as tar:
        assert tar.getnames() == ["config.json", "layer.tar", "manifest.json"]
        assert tar.extractfile("layer.tar").read() == layer
        assert tar.extractfile("config.json").read() == config
        assert json.load(tar.extractfile("manifest.json")) == [
            {"Config": "config.json", "RepoTags": [], "Layers": ["layer.tar"]}
        ]


def _wire(execute):
    return (
        json.dumps(
            dict(
                schema="tuc.cpu_isa_worker.v0",
                cpu="aarch64",
                plan=arm.build.PLAN,
                process_guard=True,
                input_copy_bytes=[128, 64] if execute else [0, 0],
                mode="execute" if execute else "preflight",
                calls=[1, 1] if execute else [0, 0],
                exact=[execute, execute],
            ),
            separators=(",", ":"),
        ).encode()
        + b"\n"
    )


def _container(execute, finished):
    mode = "--execute" if execute else "--preflight"
    when = "2026-01-01T12:0" + str(int(execute)) + ":0"
    empty = "0001-01-01T00:00:00Z"
    return dict(
        Id=("d" if execute else "c") * 64,
        Name="name",
        Image=arm.IMAGE,
        Path="/worker",
        Args=[mode],
        Created=when + "0Z",
        Platform="linux",
        RestartCount=0,
        Mounts=[],
        Config=dict(
            User="10001:10001",
            Entrypoint=["/worker"],
            WorkingDir="/",
            Cmd=[mode],
            Image=arm.IMAGE,
            Env=["PATH=/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin"],
        ),
        State=dict(
            Status="exited" if finished else "created",
            Running=False,
            Paused=False,
            Restarting=False,
            OOMKilled=False,
            Dead=False,
            Error="",
            Pid=0,
            ExitCode=0,
            StartedAt=when + "1Z" if finished else empty,
            FinishedAt=when + "2Z" if finished else empty,
        ),
        HostConfig=dict(
            deepcopy(arm.SANDBOX),
            OomKillDisable=False,
            LogConfig={"Type": "none"},
            RestartPolicy={"Name": "no"},
            Ulimits=[dict(Name="core", Soft=0, Hard=0), dict(Name="nofile", Soft=32, Hard=32)],
        ),
    )


@pytest.mark.parametrize(
    ("key", "bad"),
    [
        ("Mounts", [1]),
        ("RestartCount", 1),
        ("Platform", "other"),
        ("State.OOMKilled", True),
        ("State.ExitCode", False),
        ("State.Pid", 42),
        ("State.Running", True),
        ("State.Error", "problem"),
        ("State.StartedAt", "2026-01-01"),
        ("Config.User", "0"),
        ("Config.Image", "mutable"),
        ("Config.Entrypoint", ["other"]),
        ("Config.Cmd", ["--execute"]),
        ("Config.Env", ["KEY=value"]),
        ("Config.Volumes", ["/host"]),
        ("Config.Healthcheck", {"Test": "test"}),
        ("HostConfig.Binds", ["/"]),
        ("HostConfig.DeviceRequests", [1]),
        ("HostConfig.Devices", [1]),
        ("HostConfig.CapAdd", ["ALL"]),
        ("HostConfig.PidMode", "host"),
        ("HostConfig.UTSMode", "host"),
        ("HostConfig.UsernsMode", "host"),
        ("HostConfig.OomKillDisable", True),
        ("HostConfig.OomKillDisable", 0),
        ("HostConfig.OomKillDisable", None),
        ("HostConfig.Ulimits", []),
        ("HostConfig.LogConfig", {"Type": "json-file"}),
        ("HostConfig.RestartPolicy", {"Name": "always"}),
        *[("HostConfig." + k, None) for k in arm.SANDBOX],
    ],
)
def test_bad_controls(key, bad):
    row = _container(False, False)
    arm._controls(row, "--preflight", finished=False)
    folder, _, field = key.rpartition(".")
    (row[folder] if folder else row)[field] = bad
    with pytest.raises(ValueError):
        arm._controls(row, "--preflight", finished=False)


@pytest.fixture
def fake(tmp_path, monkeypatch):
    state = SimpleNamespace(
        starts=[],
        removed=[],
        preflight=_wire(False),
        result=_wire(True),
        host={"boot_commitment": "abc"},
        row=_container(False, False),
    )

    def cli(*args, data=b""):
        if args[:2] == ("image", "load"):
            assert data == b"fixed"
            return b""
        if args[:2] == ("image", "inspect"):
            return arm._encode(
                [
                    dict(
                        Id=arm.IMAGE,
                        Architecture="arm64",
                        Os="linux",
                        Config=_container(False, False)["Config"],
                        RootFS={"Type": "layers", "Layers": [arm.DIFF]},
                    )
                ]
            )
        if args[0] == "create":
            assert args[1:-1] == (*arm.LIMITS, arm.IMAGE)
            state.row = _container(args[-1] == "--execute", False)
            return state.row["Id"].encode()
        assert args[-1] == state.row["Id"]
        if args[0] == "inspect":
            return arm._encode([state.row])
        assert args[0] == "rm"
        state.removed.append(args[-1])
        return args[-1].encode()

    def start(cid):
        assert cid == state.row["Id"]
        execute = state.row["Args"] == ["--execute"]
        state.starts.append(execute)
        state.row = _container(execute, True)
        return arm.Capture(0, state.result if execute else state.preflight, b"")

    monkeypatch.setattr(arm, "_cli", cli)
    monkeypatch.setattr(arm, "_start", start)
    monkeypatch.setattr(arm, "_host", lambda: state.host)
    monkeypatch.setattr(arm, "_load_bytes", lambda raw: b"fixed")
    monkeypatch.setenv("GITHUB_RUN_ID", "101")
    (tmp_path / "review.zip").write_bytes(b"fixture")
    return state


@pytest.mark.parametrize("stage", ["create", "start", "capture"])
def test_failure_reports_only_the_collector_line_and_start_boundary(
    tmp_path, fake, monkeypatch, capsys, stage
):
    root = tmp_path / "tuc-arm-observe"
    root.mkdir()
    (root / "review.zip").write_bytes(b"fixture")
    monkeypatch.setenv("RUNNER_TEMP", str(tmp_path.resolve()))

    def rejected(*args, **kwargs):
        raise ValueError("private data\n::error::unsafe")

    if stage == "create":
        monkeypatch.setattr(arm, "_image", rejected)
    elif stage == "start":
        monkeypatch.setattr(arm, "_start", rejected)
    else:
        fake.preflight = b"private bytes"
    assert arm.main(["--preflight"]) == 2
    log = capsys.readouterr()
    assert re.fullmatch(r"ARM observation rejected at collector line [1-9][0-9]*\n", log.err)
    expected = []
    if stage != "create":
        expected.append("ARM worker start requested")
    if stage == "capture":
        expected.append("ARM worker capture complete")
    assert log.out.splitlines() == expected
    assert (root / "preflight.intent").is_file()
    assert not (root / "preflight.json").exists()
    assert len(fake.removed) == int(stage != "create")


@pytest.mark.parametrize("final", [False, None])
def test_preflight_then_separate_confirmation(tmp_path, fake, monkeypatch, final):
    start = arm._start

    def observe(cid):
        capture = start(cid)
        fake.row["HostConfig"]["OomKillDisable"] = final
        return capture

    monkeypatch.setattr(arm, "_start", observe)
    raw = arm._run(tmp_path, execute=False)
    assert fake.starts == [False] and len(fake.removed) == 1
    assert json.loads(raw)["preflight"]["oom_kill_disable"] == [False, final]
    assert json.loads(raw)["preflight"]["stdout"] == _wire(False).decode()
    proof = arm._digest(raw)
    (tmp_path / "confirmation").write_bytes(f"102 {proof}\n".encode())
    result = json.loads(arm._run(tmp_path, execute=True))
    assert result["execute"]["oom_kill_disable"] == [False, final]
    assert result["preflight_sha256"] == proof and result["decision"] == "102"
    assert result["execute"]["stdout"] == _wire(True).decode()
    for flag in (True, False):
        with pytest.raises(FileExistsError):
            arm._run(tmp_path, execute=flag)
    assert fake.starts == [False, True] and fake.removed == ["c" * 64, "d" * 64]


@pytest.mark.parametrize("change", ["missing", "true", "zero", "empty", "memory", "oom", "other"])
def test_only_the_observed_docker_transition_is_allowed(tmp_path, fake, monkeypatch, change):
    start = arm._start

    def observe(cid):
        capture = start(cid)
        host = fake.row["HostConfig"]
        host["OomKillDisable"] = {"true": True, "zero": 0, "empty": ""}.get(change)
        if change == "missing":
            del host["OomKillDisable"]
        if change == "memory":
            host["Memory"] *= 2
        if change == "oom":
            fake.row["State"]["OOMKilled"] = True
        if change == "other":
            host["Unexpected"] = None
        return capture

    monkeypatch.setattr(arm, "_start", observe)
    with pytest.raises(ValueError):
        arm._run(tmp_path, execute=False)
    assert not (tmp_path / "preflight.json").exists()
    assert fake.removed == ["c" * 64] and fake.starts == [False]


@pytest.mark.parametrize(
    "bad",
    [
        "no_confirmation",
        "wrong_digest",
        "same_run",
        "other_vm",
        "early_calls",
        "nonzero",
        "not_removed",
        "oom",
        "bad_digest",
        "different_limits",
    ],
)
def test_no_execution_on_any_preflight_mismatch(tmp_path, fake, bad):
    pre = json.loads(arm._run(tmp_path, execute=False))
    record = pre["preflight"]
    if bad == "other_vm":
        fake.host["boot_commitment"] = "different"
    if bad == "early_calls":
        record.update(stdout=_wire(True).decode(), stdout_sha256=arm._digest(_wire(True)))
    if bad == "nonzero":
        record["exit"] = 1
    if bad == "not_removed":
        record["removed"] = False
    if bad == "oom":
        record["oom"] = True
    if bad == "bad_digest":
        record["stdout_sha256"] = "9" * 64
    if bad == "different_limits":
        record["controls"]["PidsLimit"] = 999
    raw = arm._encode(pre) + b"\n"
    (tmp_path / "preflight.json").write_bytes(raw)
    proof = PROOF if bad == "wrong_digest" else arm._digest(raw)
    decision = 101 if bad == "same_run" else 102
    if bad != "no_confirmation":
        (tmp_path / "confirmation").write_bytes(f"{decision} {proof}\n".encode())
    with pytest.raises(ValueError):
        arm._run(tmp_path, execute=True)
    assert fake.starts == [False]


@pytest.mark.parametrize("data", [_wire(True), _wire(False) + b"x", b"", b"x" * 513])
def test_bad_transcript_removed_without_retry(tmp_path, fake, data):
    fake.preflight = data
    with pytest.raises(ValueError):
        arm._run(tmp_path, execute=False)
    assert fake.removed == ["c" * 64] and not (tmp_path / "preflight.json").exists()
    with pytest.raises(FileExistsError):
        arm._run(tmp_path, execute=False)
    assert fake.starts == [False]


@pytest.mark.parametrize(
    ("size", "err", "timeout"),
    [(512, False, False), (513, False, False), (20, True, False), (5, False, True)],
)
def test_stream_limits(monkeypatch, size, err, timeout):
    proc = SimpleNamespace(
        stdout=SimpleNamespace(fileno=lambda: 1),
        stderr=SimpleNamespace(fileno=lambda: 2),
        wait=lambda timeout: 0,
    )
    values = {1: b"a" * size, 2: b"x" if err else b""}

    def read(fd, n):
        data = values[fd][:n]
        values[fd] = values[fd][n:]
        return data

    monkeypatch.setattr(arm, "os", SimpleNamespace(read=read))
    monkeypatch.setattr(arm, "time", SimpleNamespace(monotonic=lambda: 21 if timeout else 1))
    monkeypatch.setattr(arm, "select", SimpleNamespace(select=lambda f, *args: (list(f), [], [])))
    if err or timeout or size > 512:
        with pytest.raises(ValueError):
            arm._capture(proc, 0)
    else:
        assert arm._capture(proc, 0) == arm.Capture(0, b"a" * size, b"")


def test_workflow_no_build_and_no_automatic_dispatch():
    workflow = (ROOT / ".github/workflows" / gate.WORKFLOW).read_text()
    assert "on:\n  workflow_dispatch:" in workflow
    assert workflow.count("github.run_attempt == 1") == 2
    assert workflow.count("github.ref == 'refs/heads/main' && github.ref_protected") == 2
    assert workflow.count("github.actor_id == '159765997'") == 2
    assert workflow.count("inputs.reviewed_commit == github.sha") == 2
    assert "run-name: ARM64 ${{ inputs.operation }} ${{ inputs.proof }}" in workflow
    assert "contents: read\n  actions: read" in workflow and "permissions: {}" in workflow
    assert "runs-on: ubuntu-24.04-arm" in workflow and "persist-credentials: false" in workflow
    assert "retention-days: 1" in workflow and "if-no-files-found: error" in workflow
    assert gate.ARCHIVE in workflow and "tuc-arm-observe/preflight.json" in workflow
    assert workflow.count("uses:") == 2 and workflow.count("github.token") == 2
    assert "actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1" in workflow
    assert "actions/upload-artifact@cf430e030ddbb5b0abf93d22962f4752f3646cd9" in workflow
    order = [
        "--hosted aarch64",
        "--fetch",
        "--require-hashes",
        "--preflight",
        "actions/upload-artifact",
        "--wait",
        "--execute",
    ]
    indices = [workflow.index(text) for text in order]
    assert indices == sorted(indices)
    for prohibited in (
        "pull_request",
        "push:",
        ": write",
        "secrets.",
        "sudo ",
        "self-hosted",
        "docker build",
        "docker pull",
        "--privileged",
        "--volume",
    ):
        assert prohibited not in workflow


@pytest.mark.parametrize("bad", ["size", "hash", "redirect", None])
def test_storage_receives_no_token(monkeypatch, bad):
    body = b"synthetic"
    monkeypatch.setattr(gate, "SIZE", len(body))
    monkeypatch.setattr(gate, "ARCHIVE", arm._digest(body))
    monkeypatch.setenv("TUC_READ_TOKEN", "fake-token")
    storage = "example.blob.core.windows.net"
    seen = []

    class Connection:
        def __init__(self, host, timeout):
            self.host = host
            assert host in ("api.github.com", storage) and timeout <= 30

        def request(self, method, path, headers=None):
            assert method == "GET"
            seen.append(self.host)
            if self.host == storage:
                assert not headers and path == "/file?sig=example"
            else:
                assert headers["Authorization"] == "Bearer fake-token"

        def getresponse(self):
            if self.host != storage:
                return SimpleNamespace(
                    status=302, getheader=lambda k: "https://" + storage + "/file?sig=example"
                )
            payload = body + b"x" if bad == "size" else b"different" if bad == "hash" else body
            return SimpleNamespace(
                status=302 if bad == "redirect" else 200, read=lambda n: payload[:n]
            )

        def close(self):
            pass

    monkeypatch.setattr(gate.http.client, "HTTPSConnection", Connection)
    location = gate._request("artifacts/1/zip", redirect=True)
    if bad:
        with pytest.raises(ValueError):
            gate._download(location)
    else:
        assert gate._download(location) == body
    assert seen == ["api.github.com", storage]


@pytest.fixture
def env(tmp_path, monkeypatch):
    fields = dict(
        GITHUB_REPOSITORY_ID=str(gate.PROJECT),
        GITHUB_ACTOR_ID=str(gate.OWNER),
        GITHUB_TRIGGERING_ACTOR="kirchherr",
        GITHUB_REF="refs/heads/main",
        GITHUB_REF_PROTECTED="true",
        GITHUB_EVENT_NAME="workflow_dispatch",
        GITHUB_RUN_ATTEMPT="1",
        GITHUB_RUN_ID="101",
        GITHUB_SHA=COMMIT,
        TUC_REVIEWED=COMMIT,
        GITHUB_WORKFLOW_SHA=COMMIT,
        RUNNER_TEMP=str(tmp_path.resolve()),
        TUC_ARCHIVE=gate.ARCHIVE,
    )
    for k, v in fields.items():
        monkeypatch.setenv(k, v)
    monkeypatch.setattr(gate, "fetch_build", lambda: b"dummy")
    return tmp_path / "tuc-arm-observe"


@pytest.mark.parametrize(
    "field",
    [
        "GITHUB_REPOSITORY_ID",
        "GITHUB_ACTOR_ID",
        "GITHUB_TRIGGERING_ACTOR",
        "GITHUB_REF",
        "GITHUB_REF_PROTECTED",
        "GITHUB_EVENT_NAME",
        "GITHUB_RUN_ATTEMPT",
        "GITHUB_SHA",
        "TUC_REVIEWED",
        "GITHUB_WORKFLOW_SHA",
        "TUC_ARCHIVE",
    ],
)
def test_dispatch_context_required(env, monkeypatch, field):
    monkeypatch.setenv(field, "bad")
    assert gate.main(["--fetch"]) == 2 and not env.exists()


def test_polling_requires_an_explicit_decision(env, monkeypatch):
    assert gate.main(["--fetch"]) == 0 and gate.main(["--fetch"]) == 2
    raw = b"an inert receipt\n"
    (env / "preflight.json").write_bytes(raw)
    seen = []

    def inspect(rev, run, proof):
        assert (rev, run, proof) == (COMMIT, 101, arm._digest(raw))
        seen.append(run)
        return 102 if len(seen) == 2 else None

    monkeypatch.setattr(gate, "time", SimpleNamespace(sleep=lambda n: None, monotonic=lambda: 1))
    monkeypatch.setattr(gate, "confirmation", inspect)
    assert gate.main(["--wait"]) == 0 and seen == [101, 101]
    assert (env / "confirmation").read_text() == f"102 {arm._digest(raw)}\n"


def test_expired_review_stays_closed(env, monkeypatch):
    assert gate.main(["--fetch"]) == 0
    (env / "preflight.json").write_bytes(b"fixture")
    clock = iter([1, 920])
    monkeypatch.setattr(gate, "time", SimpleNamespace(monotonic=lambda: next(clock)))
    assert gate.main(["--wait"]) == 2
    assert not (env / "confirmation").exists()


@pytest.mark.parametrize(
    ("key", "value"),
    [
        ("created", "2026-01-02T12:00:00Z"),
        ("finished", "2026-01-02T12:00:00Z"),
        ("started", "2026-01-01T12:00:01"),
        ("unexpected", 1),
        ("restarts", False),
        ("container_sha256", "invalid"),
        ("exit", False),
        ("oom_kill_disable", [None, False]),
        ("oom_kill_disable", [False, True]),
        ("oom_kill_disable", [False, 0]),
        ("oom_kill_disable", [False]),
        ("oom_kill_disable", [0, None]),
        ("stderr_bytes", 1),
        ("devices", 1),
    ],
)
def test_offline_review_rejects_changed_receipts(tmp_path, fake, key, value):
    receipt = json.loads(arm._run(tmp_path, execute=False))["preflight"]
    receipt[key] = value
    with pytest.raises((TypeError, ValueError)):
        arm.check_observation(receipt, execute=False)


@pytest.mark.parametrize("bad", [True, -1, 0, "102"])
def test_decision_requires_a_positive_integer(api, bad):
    api[1]["id"] = bad
    with pytest.raises(ValueError):
        gate.confirmation(COMMIT, 101, PROOF)


@pytest.mark.parametrize("bad", [None, 0, "other", []])
def test_container_inspection_requires_an_object(monkeypatch, bad):
    monkeypatch.setattr(arm, "_cli", lambda *args: arm._encode([bad]))
    with pytest.raises(ValueError):
        arm._inspect("e" * 64, "--preflight")


@pytest.mark.parametrize("missing", ["stdout", "stderr"])
def test_missing_worker_pipe_rejected(missing):
    proc = SimpleNamespace(stdout=object(), stderr=object())
    setattr(proc, missing, None)
    with pytest.raises(ValueError):
        arm._capture(proc, 0)


@pytest.mark.parametrize("bad", [None, "engine", "seccomp", "cpu", "version", "token", "socket"])
def test_observation_host(monkeypatch, tmp_path, bad):
    for key in (
        "DOCKER_HOST",
        "DOCKER_CONTEXT",
        "DOCKER_TLS_VERIFY",
        "DOCKER_API_VERSION",
        "TUC_READ_TOKEN",
    ):
        monkeypatch.delenv(key, raising=False)
    monkeypatch.setenv("GITHUB_RUN_ID", "701")
    monkeypatch.setenv("TUC_ARCHIVE", gate.ARCHIVE)
    monkeypatch.setenv("TUC_VM_IMAGE", "20261213.212.1" if bad != "version" else "unexpected")
    if bad == "token":
        monkeypatch.setenv("TUC_READ_TOKEN", "fixture")
    if bad == "socket":
        monkeypatch.setenv("DOCKER_HOST", "unexpected")
    boot = tmp_path / "boot"
    boot.write_bytes(b"00000000-0000-0000-0000-000000000001\n")
    cpu = tmp_path / "cpu"
    cpu.write_bytes(
        b"CPU implementer\t: 0x41\nCPU part\t: 0xd0c\n"
        + (b"CPU part\t: 0xd00\n" if bad == "cpu" else b"")
    )
    monkeypatch.setattr(
        arm,
        "Path",
        lambda name: {"/proc/sys/kernel/random/boot_id": boot, "/proc/cpuinfo": cpu}[name],
    )
    monkeypatch.setattr(arm.build, "_host", lambda: {"cpu": "aarch64"})
    version = dict(
        Version="28.0.4",
        GitCommit="6430e49" if bad != "engine" else "unknown",
        Components=[dict(Name="runc", Version="1.3.6")],
    )
    security = [] if bad == "seccomp" else ["name=seccomp,profile=builtin"]

    def cli(*args):
        return {
            "{{.Server.Os}}/{{.Server.Arch}}": b"linux/arm64",
            "{{json .Server}}": arm._encode(version),
            "{{json .SecurityOptions}}": arm._encode(security),
        }[args[-1]]

    monkeypatch.setattr(arm, "_cli", cli)
    if bad:
        with pytest.raises(ValueError):
            arm._host()
    else:
        observed = arm._host()
        assert observed["cpu"] == dict(implementer="0x41", part="0xd0c")
        assert observed["boot_commitment"] == arm._digest(b"701\0" + boot.read_bytes())
        assert b"00000000-" not in arm._encode(observed)
