"""Write the reviewed ARM input and inspect a local Docker export. No launcher."""

from __future__ import annotations

import io
import json
import os
import re
import sys
import tarfile
from hashlib import sha256
from pathlib import Path
from typing import Any

from examples.bounded_compiler_emission import _object_without_duplicates, _reject_non_finite
from examples.cpu_isa_image import inspect_worker_image
from examples.cpu_isa_plans import reviewed_contexts
from scripts.survey_cpu_isa import survey

CONTEXT_SHA = "e6be91070ade7540317b4074506fa5ca5e3987570f282231495254954ce4710b"
BUILDER = "sha256:66035d353338cb93b64f621393dc6fecde85258651ca454f0cf36ff2639b1352"
PLAN = "sha256:d2402d757caca7a53a584ebb25e9ae1f60171eb5a1d054a9a575a568e0afb961"
SMALL = 64 * 1024
LAYER = 8 * 1024 * 1024
OCI = "application/vnd.oci.image."


def _require(ok: bool) -> None:
    if not ok:
        raise ValueError("unrecognized ARM build record")


def _digest(raw: bytes) -> str:
    return "sha256:" + sha256(raw).hexdigest()


def _read(path: Path, maximum: int) -> bytes:
    _require(path.is_file() and not path.is_symlink())
    size = path.stat().st_size
    _require(0 < size <= maximum)
    with path.open("rb") as stream:
        raw = stream.read(maximum + 1)
    _require(len(raw) == size == path.stat().st_size)
    return raw


def _json(raw: bytes) -> Any:
    _require(0 < len(raw) <= SMALL)
    return json.loads(
        raw.decode("utf-8"),
        object_pairs_hook=_object_without_duplicates,
        parse_constant=_reject_non_finite,
    )


def _host() -> dict[str, object]:
    env = os.environ
    _require(
        env["GITHUB_ACTOR_ID"] == "159765997" and env["GITHUB_TRIGGERING_ACTOR"] == "kirchherr"
    )
    _require(env["GITHUB_RUN_ATTEMPT"] == "1" and env["TUC_REVIEWED"] == env["GITHUB_SHA"])
    result = survey("aarch64", hosted=True)
    _require(result["binfmt"] in ("disabled", "no_matching_handler"))
    return result


def _context() -> bytes:
    files = reviewed_contexts()["aarch64"]
    _require(len(files) == 8)
    block = io.BytesIO()
    with tarfile.open(fileobj=block, mode="w", format=tarfile.USTAR_FORMAT) as archive:
        for name, body in sorted(files.items()):
            entry = tarfile.TarInfo(name)
            entry.mode, entry.size = 0o444, len(body)
            archive.addfile(entry, io.BytesIO(body))
    raw = block.getvalue()
    _require(len(raw) == 20480 and sha256(raw).hexdigest() == CONTEXT_SHA)
    return raw


def _records(raw: bytes) -> dict[str, bytes]:
    """Accept bounded regular entries from docker image save. No extraction."""
    _require(2048 <= len(raw) <= 2 * LAYER and len(raw) % 512 == 0)
    files: dict[str, bytes] = {}
    seen: set[str] = set()
    offset = 0
    while offset + 512 <= len(raw) and any(raw[offset : offset + 512]):
        header = tarfile.TarInfo.frombuf(raw[offset : offset + 512], "ascii", "strict")
        name, size = header.name, header.size
        _require(name not in seen and len(seen) < 16 and not header.linkname)
        seen.add(name)
        offset += 512
        if header.type == tarfile.DIRTYPE:
            _require(name in ("blobs", "blobs/sha256") and size == 0)
            continue
        _require(header.type == tarfile.REGTYPE and 0 < size <= LAYER)
        end = offset + size
        _require(end <= len(raw))
        body = raw[offset:end]
        if name in ("oci-layout", "index.json", "manifest.json"):
            _require(size <= SMALL)
        else:
            _require(name == "blobs/sha256/" + sha256(body).hexdigest())
        files[name] = body
        offset = (end + 511) & ~511
        _require(not any(raw[end:offset]))
    _require(offset + 1024 <= len(raw) and not any(raw[offset:]))
    return files


def _image(raw: bytes, identity: str, layer_id: str) -> tuple[bytes, bytes, str]:
    files = _records(raw)

    def blob(entry: dict[str, Any], kind: str, limit: int) -> bytes:
        _require(type(entry) is dict and entry["mediaType"] == OCI + kind)
        _require(set(entry) == {"digest", "size", "mediaType"})
        _require(re.fullmatch("sha256:[0-9a-f]{64}", entry["digest"]) is not None)
        data = files["blobs/sha256/" + entry["digest"][7:]]
        _require(type(entry["size"]) is int and len(data) == entry["size"] <= limit)
        return data

    _require(_json(files["oci-layout"]) == {"imageLayoutVersion": "1.0.0"})
    index = _json(files["index.json"])
    _require(index["schemaVersion"] == 2 and index["mediaType"] == OCI + "index.v1+json")
    (desc,) = index["manifests"]
    manifest = _json(blob(desc, "manifest.v1+json", SMALL))
    _require(manifest["schemaVersion"] == 2 and manifest["mediaType"] == OCI + "manifest.v1+json")
    config = blob(manifest["config"], "config.v1+json", SMALL)
    (layer_desc,) = manifest["layers"]
    layer = blob(layer_desc, "layer.v1.tar", LAYER)
    _require(_digest(config) == identity and _digest(layer) == layer_id)
    (docker,) = _json(files["manifest.json"])
    _require(docker["Config"] == "blobs/sha256/" + identity[7:])
    _require(docker["Layers"] == ["blobs/sha256/" + layer_id[7:]])
    return config, layer, desc["digest"]


def _review(root: Path, host: dict[str, object]) -> tuple[bytes, bytes, dict[str, object]]:
    _require(_read(root / "aarch64.tar", SMALL) == _context())
    meta = _json(_read(root / "aarch64.metadata.json", SMALL))
    identity = _read(root / "aarch64.iid", 72).decode("ascii").removesuffix("\n")
    _require(re.fullmatch("sha256:[0-9a-f]{64}", identity) is not None)
    # This proposal covers only a local classic Docker store, with the config as image ID.
    _require(meta["containerimage.config.digest"] == meta["containerimage.digest"] == identity)
    _require("containerimage.descriptor" not in meta)
    prov = meta["buildx.build.provenance"]
    _require(prov["buildType"] == "https://mobyproject.org/buildkit@v1")
    _require(prov["invocation"]["parameters"]["frontend"] == "dockerfile.v0")
    inputs = prov["invocation"]["configSource"]
    _require(inputs["entryPoint"] == "Dockerfile" and inputs["digest"] == {"sha256": CONTEXT_SHA})
    _require(prov["invocation"]["environment"]["platform"] == "linux/arm64")
    _require(
        prov["invocation"]["parameters"]["args"] == {"force-network-mode": "none", "no-cache": ""}
    )
    _require(inputs["uri"].startswith("http://buildkit-session/"))
    _require(
        prov["materials"]
        == [
            {
                "uri": "pkg:docker/gcc?digest=" + BUILDER + "&platform=linux%2Farm64",
                "digest": {"sha256": BUILDER[7:]},
            },
            {"uri": inputs["uri"], "digest": {"sha256": CONTEXT_SHA}},
        ]
    )
    log = _read(root / "build.log", 2 * 1024 * 1024)
    (worker,) = re.findall(rb"(?m)^#[0-9]+ [0-9]+(?:\.[0-9]+)? ([0-9a-f]{64})  /worker$", log)
    _require(BUILDER.encode("ascii") in log and b"writing image " + identity.encode("ascii") in log)
    live, platform, diff = _read(root / "engine.txt", 256).decode("ascii").split()
    _require(live == identity and platform == "linux/arm64")
    config, layer, manifest = _image(_read(root / "image.tar", 2 * LAYER), identity, diff)
    result = inspect_worker_image(
        cpu="aarch64",
        config=config,
        layer=layer,
        config_digest=identity,
        worker_sha256=worker.decode("ascii"),
    )
    marker = (
        '{"schema":"tuc.cpu_isa_worker.v0","cpu":"aarch64","plan":"'
        + PLAN
        + '","process_guard":true,'
    ).encode("ascii")
    _require(result["expected_plan"] == PLAN and marker in layer[512:])
    _require(
        [step["created_by"] for step in _json(config)["history"]]
        == [
            "COPY --chmod=0555 /worker /worker # buildkit",
            "USER 10001:10001",
            'ENTRYPOINT ["/worker"]',
            'CMD ["--preflight"]',
        ]
    )
    report = {
        "scope": "arm_build_only",
        "host": host,
        "builder": BUILDER,
        "context_sha256": CONTEXT_SHA,
        "log_digest": _digest(log),
        "saved_manifest": manifest,
        "static_review": result,
        "worker_started": False,
        "execution_authorized": False,
    }
    return config, layer, report


def main(args: list[str] | None = None) -> int:
    if args is None:
        args = sys.argv[1:]
    try:
        _require(args in (["--prepare"], ["--review"]))
        host = _host()
        temp = Path(os.environ["RUNNER_TEMP"])
        _require(temp.is_absolute() and temp.resolve() == temp and temp.is_dir())
        root = temp / "tuc-arm-build"
        if args == ["--prepare"]:
            raw = _context()
            root.mkdir(mode=0o700)
            with (root / "aarch64.tar").open("xb") as file:
                file.write(raw)
            print("ARM input verified", CONTEXT_SHA)
        else:
            _require(root.is_dir() and not root.is_symlink())
            config, layer, report = _review(root, host)
            line = json.dumps(report, sort_keys=True, separators=(",", ":"), allow_nan=False)
            _require(len(line) <= 4096)
            # Copy out only the validated config, layer and bounded review record.
            evidence = root / "review"
            evidence.mkdir(mode=0o700)
            for name, data in (
                ("config.json", config),
                ("layer.tar", layer),
                ("review.json", (line + "\n").encode("ascii")),
            ):
                with (evidence / name).open("xb") as file:
                    file.write(data)
            print(line)
        return 0
    except (
        ValueError,
        TypeError,
        LookupError,
        RecursionError,
        OverflowError,
        OSError,
        tarfile.TarError,
        AttributeError,
    ):
        print("ARM build review rejected", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
