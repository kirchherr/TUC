"""Static plan and synthetic wire checks. Never compile, run or claim a physical result."""

from __future__ import annotations

import json
import re
import struct
import subprocess
from dataclasses import replace
from hashlib import sha256

import pytest

from examples import cpu_isa_plans as plans
from examples.cpu_isa_transcript import Capture, check_transcripts


def test_plans_from_fixed_sources_without_invocations(monkeypatch, capsys):
    def blocked(*args, **kwargs):
        pytest.fail("offline checks must not spawn processes")

    monkeypatch.setattr(subprocess, "Popen", blocked)
    assert plans.main([]) == 0
    assert capsys.readouterr().out.encode() == plans.GOLDEN.read_bytes()
    assert plans.main(["--check"]) == 0
    assert capsys.readouterr().out == "Both plans match. No build or execution.\n"
    report = plans.reviewed_plans()
    ref = plans.reference.build_reference()
    assert report["expected"] == ref["expected"]
    assert report["baseline"] == ref["baseline"]
    for field in (
        "build_authorized",
        "execution_authorized",
        "physical_target_observed",
        "cross_isa_portability_verified",
    ):
        assert report[field] is False


def test_targets_share_only_the_reviewed_program_and_vector():
    report = plans.reviewed_plans()
    contexts = plans.reviewed_contexts()
    assert list(contexts) == ["x86_64", "aarch64"]
    x64, arm = report["targets"]
    assert x64["platform"] == "linux/amd64"
    assert arm["platform"] == "linux/arm64"
    assert x64["builder_manifest"] != arm["builder_manifest"]
    assert x64["plan"] != arm["plan"]
    shared = {
        "worker.c",
        "generated_compiler_emitted_c11_functions.c",
        "generated_compiler_emitted_c11_functions.h",
        "compiler_emitted_c11_workload.h",
    }
    different = {"Dockerfile", "review.h", "binding.h", "SHA256SUMS"}
    for row in (x64, arm):
        files = contexts[row["cpu"]]
        assert set(files) == shared | different
        assert all(data and len(data) < 8192 for data in files.values())
        for name, digest in row["source_sha256"].items():
            assert sha256(files[name]).hexdigest() == digest
        assert files["binding.h"] == f'#define TUC_PLAN "{row["plan"]}"\n'.encode()
        assert sha256(files["binding.h"]).hexdigest() == row["binding_sha256"]
        assert sha256(files["SHA256SUMS"]).hexdigest() == row["checksums_sha256"]
        assert files["SHA256SUMS"] == b"".join(
            f"{sha256(files[name]).hexdigest()}  {name}\n".encode()
            for name in sorted(shared | {"review.h", "binding.h"})
        )
        for name in shared - {"worker.c"}:
            assert files[name] == (plans.ROOT / "docker/c11-observation" / name).read_bytes()
        recipe = files["Dockerfile"].decode()
        assert recipe.startswith(
            f"FROM --platform={row['platform']} gcc@{row['builder_manifest']} AS build\n"
        )
        for check in (
            "RUN --network=none",
            "sha256sum --strict --check",
            "-ffp-contract=off",
            "-static",
            "Machine:.*" + row["elf_machine"],
            "INTERP|DYNAMIC",
        ):
            assert check in recipe
        assert recipe.split("FROM scratch\n")[1].splitlines() == [
            "COPY --from=build --chmod=0555 /worker /worker",
            "USER 10001:10001",
            'ENTRYPOINT ["/worker"]',
            'CMD ["--preflight"]',
        ]
    for name in shared | different:
        assert (contexts["x86_64"][name] == contexts["aarch64"][name]) == (name in shared)
    contexts["x86_64"]["worker.c"] = b"changed"
    assert plans.reviewed_contexts()["x86_64"]["worker.c"] == plans.WORKER.read_bytes()


def test_reference_bytes_and_order_cover_relu_masked_errors():
    for files in plans.reviewed_contexts().values():
        header = files["review.h"].decode()
        projection = bytes(map(int, header.split("{")[1].split("}")[0].split(",")))
        outputs = files["compiler_emitted_c11_workload.h"].split(b"TUC_C11_EXPECTED_OUTPUT")[1]
        activation = struct.pack("<8f", *map(float, re.findall(rb"(-?[\d.]+)F", outputs)))
        assert sum(v < 0 for v in struct.unpack("<8f", projection)) == 4
        expected = plans.reviewed_plans()["expected"]
        assert sha256(projection).hexdigest() == expected["projection_sha256"]
        assert sha256(activation).hexdigest() == expected["activation_sha256"]
        code = files["worker.c"].decode()
        steps = (
            "argc != 2 || !process_guard()",
            "return report(false, 0, 0)",
            'strcmp(argv[1], "--execute")',
            "memcpy(a,",
            "memcpy(b,",
            "tuc_projection_matmul_4x8x2_f32(",
            "memcmp(projection, expected_projection",
            "tuc_activated_relu_4x2_f32(",
            "memcmp(activated, TUC_C11_EXPECTED_OUTPUT",
            "return report(true, sizeof(a), sizeof(b))",
        )
        assert all(code.count(step) == 1 for step in steps)
        assert [code.index(step) for step in steps] == sorted(code.index(step) for step in steps)
        for guard in ("SYS_capget", "PR_GET_NO_NEW_PRIVS", "SECCOMP_MODE_FILTER", "geteuid()"):
            assert guard in code
        assert "__aarch64__" in code and "__x86_64__" in code


@pytest.mark.parametrize("arg", ["--run", "--build", "--execute", "arm64", "../worker.c"])
def test_no_execution_or_input_switches(arg, capsys):
    assert plans.main([arg]) == 2
    assert plans.main(["--check", arg]) == 2
    output = capsys.readouterr()
    assert not output.out
    assert arg not in output.err


@pytest.mark.parametrize("source", ["WORKER", "GOLDEN", "REFERENCE"])
@pytest.mark.parametrize("change", ["mutate", "oversize", "empty", "non-ascii"])
def test_altered_sources_reject_before_release(source, change, tmp_path, monkeypatch, capsys):
    module = plans.reference if source == "REFERENCE" else plans
    content = getattr(module, source).read_bytes()
    path = tmp_path / "private"
    path.write_bytes(
        {
            "mutate": content.replace(b"x86_64", b"aarch64"),
            "oversize": b" " * (plans.LIMIT + 1),
            "empty": b"",
            "non-ascii": b"\xff",
        }[change]
    )
    monkeypatch.setattr(module, source, path)
    assert plans.main(["--check"]) == 2
    output = capsys.readouterr()
    assert output.err == "CPU comparison plans rejected\n"
    assert not output.out
    with pytest.raises(ValueError):
        plans.reviewed_contexts()


def test_reject_injected_build_flags():
    with pytest.raises(ValueError):
        plans._recipe(replace(plans._TARGETS[0], flags="\nRUN true"))


@pytest.fixture
def synthetic():
    # Fixed positive examples, deliberately constructed without an observed job.
    fixtures = {}
    for target in json.loads(plans.GOLDEN.read_bytes())["targets"]:
        cpu = target["cpu"]
        start = (
            f'{{"schema":"tuc.cpu_isa_worker.v0","cpu":"{cpu}",'
            f'"plan":"{target["plan"]}","process_guard":true,'
        ).encode()
        fixtures[cpu] = (
            Capture(
                0,
                start + b'"input_copy_bytes":[0,0],"mode":"preflight",'
                b'"calls":[0,0],"exact":[false,false]}\n',
                b"",
            ),
            Capture(
                0,
                start + b'"input_copy_bytes":[128,64],"mode":"execute",'
                b'"calls":[1,1],"exact":[true,true]}\n',
                b"",
            ),
        )
    return fixtures


def test_matching_text_is_never_an_observation(synthetic):
    result = check_transcripts(**synthetic)
    assert result["scope"] == "transcript_consistency_only"
    assert len(set(result["plan_ids"])) == 2
    assert result["reference"] == plans.reference.build_reference()["expected"]
    for key in (
        "physical_target_verified",
        "transfers_verified",
        "cross_isa_portability_verified",
        "execution_authorized",
    ):
        assert result[key] is False


@pytest.mark.parametrize("slot", ["x86_64", "aarch64"])
@pytest.mark.parametrize("problem", ["other", "reverse", "preflight_only", "extra", "type"])
def test_wrong_or_missing_target(synthetic, slot, problem):
    pair = synthetic[slot]
    synthetic[slot] = {
        "other": synthetic["x86_64" if slot == "aarch64" else "aarch64"],
        "reverse": pair[::-1],
        "preflight_only": pair[:1],
        "extra": pair + pair,
        "type": list(pair),
    }[problem]
    with pytest.raises(ValueError):
        check_transcripts(**synthetic)


@pytest.mark.parametrize("mode", [0, 1])
@pytest.mark.parametrize(
    "change",
    [
        {"exit_code": 1},
        {"exit_code": False},
        {"stderr": b"unexpected"},
        {"stdout": b""},
        {"stdout": b"x" * 513},
        {"stdout": "not bytes"},
        {"stdout": b"\xff"},
        {"stderr": None},
    ],
)
def test_failure_or_bad_types(synthetic, mode, change):
    pair = list(synthetic["x86_64"])
    pair[mode] = replace(pair[mode], **change)
    synthetic["x86_64"] = tuple(pair)
    with pytest.raises(ValueError, match="invalid CPU worker capture"):
        check_transcripts(**synthetic)


@pytest.mark.parametrize(
    ("offset", "prior", "new"),
    [
        (0, b'"calls":[0,0]', b'"calls":[1,0]'),
        (0, b'"preflight"', b'"execute"'),
        (0, b'"process_guard":true', b'"process_guard":false'),
        (1, b"[128,64]", b"[64,128]"),
        (1, b"[1,1]", b"[1,2]"),
        (1, b"[true,true]", b"[false,true]"),
        (1, b"[true,true]", b"[true,false]"),
        (1, b'"cpu"', b'"cpu":"aarch64","cpu"'),
        (1, b"sha256:", b"sha512:"),
        (1, b"\n", b"\r\n"),
        (1, b"\n", b"\n{}\n"),
        (1, b"}", b',"device_access":true}'),
    ],
)
def test_altered_capture_rejects(synthetic, offset, prior, new):
    pair = list(synthetic["aarch64"])
    assert prior in pair[offset].stdout
    pair[offset] = replace(pair[offset], stdout=pair[offset].stdout.replace(prior, new))
    synthetic["aarch64"] = tuple(pair)
    with pytest.raises(ValueError, match="transcript mismatch"):
        check_transcripts(**synthetic)
