"""Describe current research-worker materials; retain the frozen v0 generator."""

from __future__ import annotations

import argparse
import json
import re
import uuid
from hashlib import sha256
from pathlib import Path
from urllib.parse import quote

_BASE = re.compile(r"^FROM python:([^@\s]+)@sha256:([a-f0-9]{64})$", re.MULTILINE)
_PACKAGE_STAGE = "FROM scratch AS bookworm-security"
_PACKAGE_NAMES = (
    "libpam0g", "libpam-modules-bin", "libpam-modules", "libpam-runtime", "libzstd1", "zlib1g",
    "libc6", "libc-bin", "bsdutils", "libblkid1", "libmount1", "libsmartcols1", "libuuid1",
    "mount", "util-linux", "util-linux-extra", "login", "passwd",
)
_SECURITY_POOL = "https://security.debian.org/debian-security/pool/updates/main/"
_FILES = {
    "dockerfile": "docker/research-source-worker/Dockerfile",
    "build_context_policy": "docker/research-source-worker/Dockerfile.dockerignore",
    "security_package_lock": "docker/research-source-worker/security-packages.json",
    "source_intent": "src/tuc/frontend/source_intent.py",
    "source_intent_intake": "src/tuc/frontend/source_intent_intake.py",
    "triton_source": "src/tuc/frontend/triton_source.py",
    "research_parser": "src/tuc/frontend/source_to_intent_research_parser.py",
    "research_ingress": "src/tuc/frontend/source_to_intent_research_kernel_ingress.py",
    "worker_source": "src/tuc/frontend/_isolated_source_ingestion_worker.py",
}


def _security_package_components(
    recipe: str, package_lock: bytes,
) -> list[dict[str, object]]:
    lock = json.loads(package_lock)
    if (lock.get("schema_version") != "tuc.research_worker_debian_security_inputs.v0"
            or lock.get("suite") != "bookworm-security"):
        raise ValueError("research worker supply-chain pins rejected")
    packages = lock["packages"]
    if tuple(package["name"] for package in packages) != _PACKAGE_NAMES:
        raise ValueError("research worker supply-chain pins rejected")
    downloads = []
    components = []
    for package in packages:
        name, version, arch = package["name"], package["version"], package["architecture"]
        url, digest = package["url"], package["sha256"]
        filename = f"{name}_{version.split(':')[-1]}_{arch}.deb"
        if (arch not in {"amd64", "all"} or not re.fullmatch(r"[0-9][0-9a-z.+:~\-]*", version)
                or not re.fullmatch(r"[a-f0-9]{64}", digest)
                or package["filename"] != filename
                or not re.fullmatch(
                    re.escape(_SECURITY_POOL) + r"[a-z0-9]+/[a-z0-9.+-]+/" + re.escape(filename),
                    url,
                )):
            raise ValueError("research worker supply-chain pins rejected")
        downloads.append(f"ADD --checksum=sha256:{digest} {url} /updates/{name}.deb")
        purl = f"pkg:deb/debian/{name}@{quote(version, safe='')}?arch={arch}&distro=bookworm"
        components.append({
            "type": "library", "bom-ref": purl, "name": name, "version": version,
            "purl": purl, "scope": "required", "hashes": [{"alg": "SHA-256", "content": digest}],
            "externalReferences": [{"type": "distribution", "url": url}],
        })
    stage_lines = recipe.split(_PACKAGE_STAGE + "\n", 1)[1].split("\nFROM python:", 1)[0]
    all_downloads = [line for line in recipe.splitlines() if re.match(r"\s*ADD\s", line, re.I)]
    if stage_lines.strip().splitlines() != downloads or all_downloads != downloads:
        raise ValueError("research worker supply-chain pins rejected")
    return components


def generate_research_source_worker_sbom(project_root: Path) -> dict[str, object]:
    """Return deterministic CycloneDX metadata for this finite build profile."""
    files = {name: (project_root / path).read_bytes() for name, path in _FILES.items()}
    recipe = "\n".join(files["dockerfile"].decode("utf-8").splitlines())
    bases = _BASE.findall(recipe)
    from_lines = [
        line for line in recipe.splitlines() if re.match(r"FROM\s", line.lstrip(), re.IGNORECASE)
    ]
    if (len(bases) != 1 or len(from_lines) != 2 or from_lines[0] != _PACKAGE_STAGE
            or from_lines[1] != f"FROM python:{bases[0][0]}@sha256:{bases[0][1]}"):
        raise ValueError("research worker supply-chain pins rejected")
    tag, base_digest = bases[0]
    packages = _security_package_components(recipe, files["security_package_lock"])
    digests = {name: sha256(data).hexdigest() for name, data in files.items()}
    material = json.dumps(digests, sort_keys=True, separators=(",", ":"))
    worker_ref = "pkg:oci/tuc-source-ingestion-worker@research-0.2.0"
    python_ref = f"pkg:oci/python@sha256:{base_digest}"
    package_refs = [package["bom-ref"] for package in packages]
    return {
        "bomFormat": "CycloneDX",
        "specVersion": "1.6",
        "version": 1,
        "serialNumber": "urn:uuid:"
        + str(uuid.uuid5(uuid.NAMESPACE_URL, "tuc:research-worker:" + material)),
        "metadata": {
            "component": {
                "type": "container",
                "bom-ref": worker_ref,
                "name": "tuc-source-ingestion-worker",
                "version": "research-0.2.0",
                "purl": worker_ref,
                "properties": [
                    {"name": "tuc:platform", "value": "linux/amd64"},
                    *(
                        {"name": f"tuc:material:{name}:sha256", "value": digest}
                        for name, digest in sorted(digests.items())
                    ),
                    *(
                        {"name": f"tuc:material:{name}:path", "value": path}
                        for name, path in sorted(_FILES.items())
                    ),
                ],
            },
            "tools": {
                "components": [
                    {
                        "type": "application",
                        "name": "tuc-generate-research-worker-sbom",
                        "version": "0",
                    }
                ]
            },
        },
        "components": [
            {
                "type": "container",
                "bom-ref": python_ref,
                "name": "python",
                "version": tag,
                "purl": python_ref,
                "scope": "required",
                "hashes": [{"alg": "SHA-256", "content": base_digest}],
            },
            *packages,
        ],
        "dependencies": [
            {"ref": worker_ref, "dependsOn": [python_ref, *package_refs]},
            *({"ref": ref, "dependsOn": []} for ref in (python_ref, *package_refs)),
        ],
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project-root", type=Path, default=Path.cwd())
    parser.add_argument(
        "--output", type=Path, default=Path("dist/tuc-source-ingestion-worker.cdx.json")
    )
    args = parser.parse_args()
    report = generate_research_source_worker_sbom(args.project_root.resolve())
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
