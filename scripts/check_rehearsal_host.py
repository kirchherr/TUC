"""Verify the disposable runner before and after the original-wheel tests."""

import json
import os
import platform
import subprocess
from hashlib import sha256
from pathlib import Path


def output(*argv):
    return subprocess.check_output(
        argv,
        stdin=subprocess.DEVNULL,
        timeout=30,
        text=True,
        env={"PATH": "/usr/bin:/bin", "LANG": "C.UTF-8"},
    ).strip()


def digest(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def info(field):
    return json.loads(
        output(
            "/usr/bin/docker",
            "--host",
            "unix:///var/run/docker.sock",
            "info",
            "--format",
            "{{json ." + field + "}}",
        )
    )


runtime = info("Runtimes")["runc"]
features = json.loads(runtime["status"]["org.opencontainers.runtime-spec.features"])
annotations = features["annotations"]
linkage = output("/usr/bin/ldd", "/usr/bin/runc")
(library,) = (
    line.split("=>")[1].split()[0]
    for line in linkage.splitlines()
    if line.strip().startswith("libseccomp.so.2 => ")
)
record = {
    "m2_merge": os.environ["M2"],
    "package_sha256": os.environ["DEB_SHA"],
    "runtime_path": runtime["path"],
    "runc_sha256": digest("/usr/bin/runc"),
    "libseccomp_path": str(Path(library).resolve(strict=True)),
    "libseccomp_sha256": digest(library),
    "daemon_seccomp": annotations["io.github.seccomp.libseccomp.version"],
    "daemon_runc": annotations["org.opencontainers.runc.version"].strip(),
    "daemon_commit": annotations["org.opencontainers.runc.commit"].strip(),
    "daemon_features_sha256": sha256(json.dumps(features, sort_keys=True).encode()).hexdigest(),
    "seccomp_enabled": features["linux"]["seccomp"]["enabled"],
    "external_origin_verified": False,
    "effective_filter_audited": False,
    "scope": "project_controlled",
    "independent_operator_acceptance": False,
    "host_filter_patch_accepted": False,
    "publication_authorized": False,
    "source": os.environ["SOURCE"],
    "review": os.environ["REVIEW"],
    "commit": os.environ["GITHUB_SHA"],
    "run": int(os.environ["GITHUB_RUN_ID"]),
    "attempt": int(os.environ["GITHUB_RUN_ATTEMPT"]),
    "runner": os.environ["TUC_RUNNER_TYPE"],
    "python": platform.python_version(),
    "kernel": platform.release(),
    "runc": output("/usr/bin/runc", "--version"),
    "libseccomp_package": output("/usr/bin/dpkg-query", "-W", "-f=${Version}", "libseccomp2"),
    "docker": info("ServerVersion"),
    "cgroup": info("CgroupVersion"),
    "runtime": info("DefaultRuntime"),
    "security": info("SecurityOptions"),
}
text = json.dumps(record, sort_keys=True)
print(text)
if (
    record["cgroup"] != "2"
    or record["runtime"] != "runc"
    or record["runner"] != "github-hosted"
    or record["runtime_path"] not in ("runc", "/usr/bin/runc")
    or record["libseccomp_package"] != "2.6.2-2"
    or record["libseccomp_sha256"] != os.environ["LIB_SHA"]
    or record["runc_sha256"] != os.environ["RUNC_SHA"]
    or record["daemon_seccomp"] != "2.6.2"
    or record["seccomp_enabled"] is not True
    or "libseccomp: 2.6.2" not in record["runc"].splitlines()
    or "runc version " + record["daemon_runc"] not in record["runc"].splitlines()
    or "commit: " + record["daemon_commit"] not in record["runc"].splitlines()
    or "name=seccomp,profile=builtin" not in record["security"]
):
    raise SystemExit("Unexpected runner configuration")
path = Path(os.environ["RUNNER_TEMP"]) / "project-host.json"
if path.exists():
    if path.read_text() != text + "\n":
        raise SystemExit("Host changed during the project run")
else:
    path.write_text(text + "\n")
