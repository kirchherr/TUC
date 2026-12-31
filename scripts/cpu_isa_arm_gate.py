"""Read the pinned build or wait for a separate, receipt-bound owner dispatch.

Only this isolated helper gets the read token. It never loads an image or starts Docker.
"""

from __future__ import annotations

import hashlib
import http.client
import json
import os
import re
import sys
import time
from pathlib import Path
from typing import Any
from urllib.parse import urlsplit

REPO = "kirchherr/TUC"
PROJECT = 1260144654
OWNER = 159765997
BUILD = 52914728973
SOURCE = "ffe057b102159136c58abb83ba74304bcdb55093"
ARTIFACT = 18309197619
SIZE = 288155
ARCHIVE = "640e5e69c36abc0e60f60e6c1d7fd5092c3676bd9d0a90950fc56f035c8a3bb9"
WORKFLOW = "cpu-isa-arm-observe.yml"
API = f"/repos/{REPO}/actions/"
LIMIT = 1024 * 1024


def require(ok: bool) -> None:
    if not ok:
        raise ValueError("unrecognized ARM review request")


def _request(path: str, *, redirect: bool = False) -> Any:
    conn = http.client.HTTPSConnection("api.github.com", timeout=15)
    try:
        conn.request(
            "GET",
            API + path,
            headers={
                "User-Agent": "TUC-ARM-observation",
                "X-GitHub-Api-Version": "2022-11-28",
                "Accept": "application/vnd.github+json",
                "Authorization": "Bearer " + os.environ["TUC_READ_TOKEN"],
            },
        )
        result = conn.getresponse()
        if redirect:
            require(result.status == 302)
            return result.getheader("Location")
        require(result.status == 200)
        data = result.read(LIMIT + 1)
        require(0 < len(data) <= LIMIT)
        return json.loads(data)
    finally:
        conn.close()


def _download(location: str) -> bytes:
    # Never forward credentials to storage or follow another redirect.
    url = urlsplit(location)
    require(url.scheme == "https" and url.netloc == url.hostname and not url.fragment)
    host = url.hostname
    require(
        host is not None
        and host.endswith((".blob.core.windows.net", ".actions.githubusercontent.com"))
    )
    require(url.path.startswith("/") and bool(url.query))
    conn = http.client.HTTPSConnection(url.netloc, timeout=30)
    try:
        conn.request("GET", url.path + "?" + url.query)
        response = conn.getresponse()
        require(response.status == 200)
        raw = response.read(SIZE + 1)
        require(len(raw) == SIZE and hashlib.sha256(raw).hexdigest() == ARCHIVE)
        return raw
    finally:
        conn.close()


def _owner_run(row: dict[str, Any], rev: str) -> None:
    require(row["repository"]["id"] == row["head_repository"]["id"] == PROJECT)
    require(row["repository"]["full_name"] == REPO)
    require(row["actor"]["id"] == row["triggering_actor"]["id"] == OWNER)
    require(row["event"] == "workflow_dispatch" and row["run_attempt"] == 1)
    require(row["head_branch"] == "main" and row["head_sha"] == rev)
    require(row["status"] == "completed" and row["conclusion"] == "success")


def fetch_build() -> bytes:
    run = _request(f"runs/{BUILD}")
    _owner_run(run, SOURCE)
    require(run["id"] == BUILD and run["workflow_id"] == 474654155)
    item = _request(f"artifacts/{ARTIFACT}")
    require(item["id"] == ARTIFACT and item["expired"] is False)
    require(item["workflow_run"]["id"] == BUILD and item["workflow_run"]["head_sha"] == SOURCE)
    require(item["name"] == f"arm64-image-review-{BUILD}")
    require(item["size_in_bytes"] == SIZE and item["digest"] == "sha256:" + ARCHIVE)
    return _download(_request(f"artifacts/{ARTIFACT}/zip", redirect=True))


def confirmation(rev: str, current: int, proof: str) -> int | None:
    # The receipt covers this unique run, host, image, container and exact preflight.
    require(re.fullmatch("[0-9a-f]{64}", proof) is not None)
    data = _request(
        f"workflows/{WORKFLOW}/runs?event=workflow_dispatch&branch=main&head_sha={rev}&per_page=20"
    )
    runs = data["workflow_runs"]
    require(len(runs) == data["total_count"] <= 20)
    (start,) = [row for row in runs if row["id"] == current]
    require(start["status"] == "in_progress" and start["run_attempt"] == 1)
    require(start["display_title"] == "ARM64 preflight " + ARCHIVE and start["head_sha"] == rev)
    matches = [row for row in runs if row["display_title"] == "ARM64 authorize " + proof]
    if not matches:
        return None
    (decision,) = matches
    if decision["status"] != "completed":
        return None
    _owner_run(decision, rev)
    require(decision["workflow_id"] == start["workflow_id"])
    require(decision["run_number"] > start["run_number"] and decision["id"] != current)
    number = decision["id"]
    if type(number) is not int or number <= 0:
        raise ValueError("invalid approval run identifier")
    # A workflow with all jobs skipped can be green. Require the exact owner job.
    jobs = _request(f"runs/{number}/attempts/1/jobs")["jobs"]
    (job,) = [j for j in jobs if j["conclusion"] == "success"]
    require(job["name"] == "Confirm preflight" and job["run_id"] == number)
    require(job["head_sha"] == rev and job["status"] == "completed")
    return number


def main(args: list[str]) -> int:
    try:
        env = os.environ
        require(args in (["--fetch"], ["--wait"]))
        require(env["GITHUB_REPOSITORY_ID"] == str(PROJECT))
        require(
            env["GITHUB_ACTOR_ID"] == str(OWNER) and env["GITHUB_TRIGGERING_ACTOR"] == "kirchherr"
        )
        require(env["GITHUB_REF"] == "refs/heads/main" and env["GITHUB_REF_PROTECTED"] == "true")
        require(
            env["GITHUB_EVENT_NAME"] == "workflow_dispatch" and env["GITHUB_RUN_ATTEMPT"] == "1"
        )
        rev = env["GITHUB_SHA"]
        require(re.fullmatch("[0-9a-f]{40}", rev) is not None)
        require(rev == env["TUC_REVIEWED"] == env["GITHUB_WORKFLOW_SHA"])
        require(env["TUC_ARCHIVE"] == ARCHIVE)
        temp = Path(env["RUNNER_TEMP"])
        root = temp / "tuc-arm-observe"
        require(temp.resolve() == temp and temp.is_dir() and not root.is_symlink())
        if args == ["--fetch"]:
            root.mkdir(mode=0o700)
            raw = fetch_build()
            with (root / "review.zip").open("xb") as file:
                file.write(raw)
            return 0
        path = root / "preflight.json"
        require(path.is_file() and not path.is_symlink() and 0 < path.stat().st_size <= 8192)
        proof = hashlib.sha256(path.read_bytes()).hexdigest()
        deadline = time.monotonic() + 900
        while time.monotonic() < deadline:
            decision = confirmation(rev, int(env["GITHUB_RUN_ID"]), proof)
            if decision is not None and time.monotonic() < deadline:
                with (root / "confirmation").open("x", encoding="ascii") as file:
                    file.write(f"{decision} {proof}\n")
                print("Verified owner dispatch", decision, proof)
                return 0
            time.sleep(12)
    except (
        OSError,
        ValueError,
        TypeError,
        LookupError,
        http.client.HTTPException,
        RecursionError,
        AttributeError,
    ):
        pass
    print("ARM archive or operator check failed", file=sys.stderr)
    return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
