"""Check the inactive proposal and its exact release inputs entirely offline."""

import base64
import json
import os
import re
import sys
import tempfile
import unittest
import urllib.error
from collections import Counter
from hashlib import sha256
from io import BytesIO, StringIO
from pathlib import Path
from unittest.mock import patch

from scripts import preflight_research_release as gate

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "docs/release"
REHEARSED = BASE / "preflight-152.py.txt"
M0 = ROOT / "docs/evidence/research-candidate-9fb35ef"
M1 = ROOT / "docs/evidence/project-reproduction-9fb35ef"
PIN = gate.read_pin(BASE / "tuc-0.2.0-pin.json")
URL = "https://github.com/kirchherr/TUC/pull/"
CONTEXT = {
    "GITHUB_REPOSITORY": gate.REPO,
    "GITHUB_REPOSITORY_ID": str(gate.REPOSITORY_ID),
    "GITHUB_REPOSITORY_OWNER_ID": str(gate.OWNER_ID),
    "GITHUB_REF": "refs/heads/main",
    "GITHUB_REF_PROTECTED": "true",
    "GITHUB_EVENT_NAME": "workflow_dispatch",
    "GITHUB_WORKFLOW_REF": (
        "kirchherr/TUC/.github/workflows/publish-research-release.yml@refs/heads/main"
    ),
}


def test_pin_matches_reviewed_candidate_and_run() -> None:
    candidate = json.loads((M0 / "candidate-artifacts.json").read_bytes())
    job = json.loads((M1 / "job.json").read_bytes())
    assert PIN["acceptance"] is None
    assert PIN["source"] == candidate["source"] == job["source"] == gate.SOURCE
    assert PIN["run"] == candidate["workflow_run"] == job["candidate"]
    assert PIN["artifact"] == candidate["artifact_id"]
    assert PIN["archive_sha256"] == candidate["transport_sha256"]
    assert PIN["checksums"] == candidate["checksums"]
    assert job["merge"] == gate.M0_MERGE
    assert job["artifact_sha256"] == gate.M1_ARTIFACT
    assert job["scope"] == "project_controlled"
    for flag in ("independent_operator_acceptance", "external_origin_verified",
                 "publication_authorized"):
        assert job[flag] is False


def test_selected_bundles_and_subjects_are_exact() -> None:
    # Statement inspection tests input consistency. Preflight checks the signatures.
    data = (BASE / "tuc-0.2.0-bundles.jsonl").read_bytes()
    assert sha256(data).hexdigest() == PIN["bundles_sha256"]
    retained = {
        row
        for name in ("provenance-bundles.jsonl", "worker.bundles.jsonl", "delta.bundles.jsonl")
        for row in (M0 / name).read_bytes().splitlines()
    }
    selected = data.splitlines()
    assert len(selected) == len(set(selected)) == 5
    assert set(selected) <= retained
    pairs: list[tuple[str, str]] = []
    for row in selected:
        envelope = json.loads(row)["dsseEnvelope"]
        stmt = json.loads(base64.b64decode(envelope["payload"], validate=True))
        for subject in stmt["subject"]:
            name = subject["name"]
            assert subject["digest"]["sha256"] == PIN["checksums"][name]
            pairs.append((name, stmt["predicateType"]))
    expected = [
        (name, gate.PROVENANCE)
        for name in (gate.WHEEL, gate.SDIST, gate.OCI, gate.KIT, gate.DELTA)
    ] + [(name, gate.SBOM) for name in (gate.WHEEL, gate.SDIST, gate.OCI)]
    assert Counter(pairs) == Counter(expected)


def test_local_rehearsal_matches_review_files() -> None:
    receipt = json.loads((BASE / "linux-rehearsal.json").read_bytes())
    for key, path in (
        ("workflow_sha256", BASE / "publish-research-release.yml"),
        ("binding_sha256", BASE / "tuc-0.2.0-pin.json"),
        ("verifier_script_sha256", REHEARSED),
    ):
        assert sha256(path.read_bytes()).hexdigest() == receipt[key]
    assert receipt["verifier_script_sha256"] == (
        "b3c77689afbb0b4a8406d190e16aa7cc48cb424f04eae8d08fe8e8995bebb3fd"
    )
    assert receipt["result"] == "PASS"
    assert receipt["signed_results_equal_to_windows"] == 8
    assert receipt["distributions_byte_equal_to_windows"] == 2
    assert len(set(receipt["negative_cases"])) == 11
    for flag in ("github_actions_dispatched", "package_publication_performed",
                 "trusted_publisher_verified", "publish_ready"):
        assert receipt[flag] is False
    result = receipt["release_input"]
    assert result["signature_checks"] == 8 and result["status"] == "PASS"
    assert result["operator_scope"] == "project_controlled"
    assert result["verifier_sha256"] == gate.GH["posix"]
    assert result["verifier_version"] == gate.VERIFIER_VERSION
    for key in ("run", "source", "artifact", "archive_sha256"):
        assert result[key] == PIN[key]
    for key, name in (("wheel_sha256", gate.WHEEL), ("sdist_sha256", gate.SDIST)):
        assert result[key] == PIN["checksums"][name]
    for flag in ("publication_preflight", "acceptance_record_checked",
                 "package_publication_performed", "external_origin_verified",
                 "independent_operator_acceptance"):
        assert result[flag] is False


def test_current_rehearsal_adds_only_verified_merges_to_the_original_result() -> None:
    original = (BASE / "linux-rehearsal.json").read_bytes()
    assert sha256(original).hexdigest() == (
        "cd0e0f46fde9dc8111e98b54215a819cb2ec37bddc3915da2f0d5966b77e2473"
    )
    updated = (BASE / "review-rehearsal-153.json").read_bytes()
    assert sha256(updated).hexdigest() == (
        "1ce6bf01c1709f293d1a6d40fa7f4dab593310204b4adf5bcb79119dfcccd449"
    )
    receipt = json.loads(updated)
    history = receipt["release_input"].pop("reviewed_merges")
    assert history == {
        "150": {"head": gate.M0_HEAD, "merge": gate.M0_MERGE, "tree": gate.M0_TREE},
        "151": {"head": gate.M1_HEAD, "merge": gate.M1_MERGE, "tree": gate.M1_TREE},
        "153": {"head": gate.HOST_HEAD, "merge": gate.HOST_MERGE, "tree": gate.HOST_TREE},
    }
    script = ROOT / "scripts/preflight_research_release.py"
    assert receipt == {
        **json.loads(original),
        "verifier_script_sha256": sha256(script.read_bytes()).hexdigest(),
    }


def test_hosted_rehearsal_transferred_only_the_pinned_distributions() -> None:
    data = (BASE / "hosted-rehearsal.json").read_bytes()
    assert sha256(data).hexdigest() == (
        "d42759a818522e1ee6036aa8394dc31797eb0b323d7b0c10434ba02eb10f4d8f"
    )
    run = json.loads(data)
    assert run["repository_id"] == gate.REPOSITORY_ID
    assert (run["run"], run["attempt"], run["conclusion"]) == (49532307940, 1, "success")
    assert [(j["id"], j["name"], j["conclusion"], j["successful_steps"])
            for j in run["jobs"]] == [
        (152499515332, "verify", "success", 13),
        (152499848593, "receive", "success", 5),
    ]
    assert run["preflight"] == json.loads((BASE / "linux-rehearsal.json").read_bytes())[
        "release_input"
    ]
    assert run["verification_host"]["host_filter_patch_accepted"] is False
    for flag in ("publishing_environment_used", "oidc_permission_requested",
                 "protected_dispatch", "pypi_binding_verified"):
        assert run[flag] is False
    hashes = run["verified_sha256"]
    for path in (BASE / "publish-research-release.yml", BASE / "tuc-0.2.0-pin.json",
                 BASE / "tuc-0.2.0-bundles.jsonl"):
        assert hashes[path.relative_to(ROOT).as_posix()] == sha256(path.read_bytes()).hexdigest()
    digest = sha256(REHEARSED.read_bytes()).hexdigest()
    assert hashes["scripts/preflight_research_release.py"] == digest
    receipt = (json.dumps(run["preflight"], sort_keys=True, indent=2) + "\n").encode()
    assert hashes["preflight.json"] == sha256(receipt).hexdigest()
    expected = {name: PIN["checksums"][name] for name in (gate.WHEEL, gate.SDIST)}
    assert run["transfer"]["receiver_sha256"] == expected
    assert {k.removeprefix("distributions/"): v for k, v in hashes.items()
            if k.startswith("distributions/")} == expected
    signed = {k for k in hashes if k.startswith("verified-attestations/")}
    assert signed == {
        f"verified-attestations/{name}.{kind}.json"
        for name in (gate.WHEEL, gate.SDIST, gate.OCI, gate.KIT, gate.DELTA)
        for kind in (("provenance",) if name in (gate.KIT, gate.DELTA) else ("provenance", "sbom"))
    }


def test_security_refresh_reconciles_with_original_worker_and_lock() -> None:
    data = (BASE / "security-review.json").read_bytes()
    assert sha256(data).hexdigest() == (
        "ff8ccff099a6f943bc7906f908a3b828a0615324ded53c421527fb77f4219a7e"
    )
    review = json.loads(data)
    assert review["scope"] == "project_recheck_only"
    assert review["source"] == review["candidate_tools"]["source"] == PIN["source"]
    assert review["archive_sha256"] == PIN["archive_sha256"]
    lock = (ROOT / "requirements/research-release.txt").read_bytes()
    assert sha256(lock).hexdigest() == review["candidate_tools"]["requirements_sha256"]
    worker = review["worker"]
    assert worker["oci_sha256"] == PIN["checksums"][gate.OCI]
    original = json.loads((M0 / "worker-advisory-matches.json").read_bytes())
    assert len(original) == 341
    assert len(review["new_matches"]) == len(review["changed_rows"]) == 4
    for before, after in review["changed_rows"]:
        assert before["Severity"] == "UNKNOWN"
        assert after == {**before, "Severity": "MEDIUM"}
        original.remove(before)
        original.append(after)
    rows = review["worker_rows"]
    assert sorted(map(gate.encoded, original + review["new_matches"])) == sorted(
        map(gate.encoded, rows)
    )
    assert len(rows) == worker["advisory_package_matches"] == 345
    assert Counter(row["Severity"] for row in rows) == worker["matches_by_severity"]
    fixable = [row for row in rows if row["FixedVersion"]]
    assert fixable == worker["matches_with_available_fix"] == []
    for key in ("pinned", "current_tag"):
        converter = review["copy_only_converter"][key]
        assert converter["matches"] == 402
        fixes = converter["fixable_matches"]
        assert len(fixes) == 57 and all(row["FixedVersion"] for row in fixes)
        per_package = Counter(row["PkgName"] for row in fixes)
        assert per_package == converter["fixable_matches_by_package"]
        assert len(per_package) == 17 and per_package["pip"] == 6


def test_archived_proposal_keeps_its_original_permissions_and_bytes() -> None:
    path = BASE / "publish-research-release.yml"
    assert sha256(path.read_bytes()).hexdigest() == (
        "8a054e73fc39e6c335ac259a119824123f19a771dd18eee8d6d464a6fb589f13"
    )
    source = path.read_text(encoding="utf-8")
    assert re.findall(r"^  (\w+):", source.split("permissions:", 1)[0], re.M) == [
        "workflow_dispatch"
    ]
    assert "default: false" in source and "permissions: {}" in source
    verify, publish = source.split("\n  publish:\n")
    assert "github.ref == 'refs/heads/main' && github.ref_protected" in verify
    assert "contents: read" in verify and "actions: read" in verify
    assert "pull-requests: read" in verify
    assert verify.count("TUC_RELEASE_READ_TOKEN: ${{ github.token }}") == 1
    assert "TUC_RELEASE_READ_TOKEN" not in publish
    assert "persist-credentials: false" in verify and "id-token:" not in verify
    assert "if: inputs.publish && steps.preflight.outputs.publish_ready == 'true'" in verify
    assert "if: inputs.publish && needs.verify.outputs.publish_ready == 'true'" in publish
    assert "environment: pypi" in publish and "id-token: write" in publish
    assert "actions/checkout" not in publish and "skip-existing: false" in publish
    assert "sha256sum --strict --check" in publish
    actions = re.findall(r"uses:\s+([^\s]+)", source)
    assert len(actions) == 6 and all(re.fullmatch(r"[\w./-]+@[0-9a-f]{40}", a) for a in actions)
    assert "secrets." not in source


class Local(unittest.TestCase):
    def test_damaged_download_and_cli(self):
        with tempfile.TemporaryDirectory() as work:
            path = Path(work).resolve() / "other"
            path.write_bytes(b"bad")
            with self.assertRaisesRegex(gate.Rejected, "candidate_archive_digest"):
                gate.validate_archive(path, PIN)
            with self.assertRaisesRegex(gate.Rejected, "verifier_digest"):
                gate.verified_cli(path)

    def test_substituted_candidate(self):
        with tempfile.TemporaryDirectory() as work:
            path = Path(work).resolve() / "other"
            for k, v in (
                ("source", "f" * 40),
                ("artifact", 1),
                ("archive_bytes", 5),
                ("run", 1),
                ("archive_sha256", "a" * 64),
                ("run", True),
            ):
                with self.subTest(field=k), self.assertRaises(gate.Rejected):
                    path.write_text(json.dumps({**PIN, k: v}))
                    gate.read_pin(path)
            for data in (b"{}", b"[]", b'{"item":1,"item":2}'):
                with self.assertRaises(gate.Rejected):
                    path.write_bytes(data)
                    gate.read_pin(path)


class RepositoryMetadata(unittest.TestCase):
    def setUp(self):
        self.enterContext(patch.dict(os.environ, {
            **CONTEXT,
            "GITHUB_ACTIONS": "true",
            "TUC_RELEASE_READ_TOKEN": "fixture",
        }, clear=True))
        factory = self.enterContext(patch.object(gate.urllib.request, "build_opener"))
        self.request = factory.return_value.open
        self.request.return_value = BytesIO(b'{"id":1260144654}')

    def test_scoped_github_read(self):
        self.assertEqual(gate.public_get("pulls/151"), {"id": gate.REPOSITORY_ID})
        request = self.request.call_args.args[0]
        self.assertEqual(request.full_url, "https://api.github.com/repos/kirchherr/TUC/pulls/151")
        self.assertEqual(request.get_method(), "GET")
        self.assertEqual(request.unredirected_hdrs.get("Authorization"), "Bearer fixture")
        self.assertNotIn("Authorization", request.headers)

    def test_local_rehearsal_never_uses_ambient_tokens(self):
        with patch.dict(os.environ, {"GITHUB_ACTIONS": "false", "GH_TOKEN": "unused"}):
            gate.public_get("")
        request = self.request.call_args.args[0]
        self.assertEqual(request.full_url, "https://api.github.com/repos/kirchherr/TUC")
        self.assertIsNone(request.get_header("Authorization"))

    def test_unexpected_identity_or_endpoint_stops_before_request(self):
        for key in ("GITHUB_REPOSITORY", "GITHUB_REPOSITORY_ID",
                    "GITHUB_REPOSITORY_OWNER_ID", "TUC_RELEASE_READ_TOKEN"):
            with self.subTest(key=key), patch.dict(os.environ, {key: ""}), self.assertRaisesRegex(
                gate.Rejected, "repository_read_context"
            ):
                gate.public_get("")
        for route in (
            "pulls/0", "pulls/151/comments", "pulls/152", "commits/main", "git/ref/tags/v0.1.0",
            "commits/" + gate.M1_MERGE, "git/commits/" + gate.M1_HEAD, "git/commits/" + "f" * 40,
        ):
            with self.subTest(route=route), self.assertRaisesRegex(
                gate.Rejected, "repository_endpoint"
            ):
                gate.public_get(route)
        self.request.assert_not_called()

    def test_http_diagnostics_omit_headers_and_response(self):
        for code, remaining, expected in (
            (403, "0", "github_http_403_quota_exhausted"),
            (403, "10", "github_http_403"),
            (302, None, "github_http_302"),
        ):
            error = urllib.error.HTTPError(
                "https://api.github.com", code, "hidden",
                {"X-RateLimit-Remaining": remaining}, BytesIO(b"private body"),
            )
            self.request.side_effect = error
            with self.subTest(code=code), self.assertRaises(gate.Rejected) as rejected:
                gate.public_get("")
            self.assertEqual(str(rejected.exception), expected)

    def test_reject_ambiguous_metadata(self):
        for body in (b"[]", b'{"a":1,"a":2}', b"x" * (gate.MAX_JSON + 1)):
            self.request.return_value = BytesIO(body)
            with self.assertRaises(gate.Rejected):
                gate.public_get("")


class MockedAuthority(unittest.TestCase):
    def setUp(self):
        # All responses are synthetic. No API request, tag or approval is issued.
        self.enterContext(patch.dict(os.environ, CONTEXT, clear=True))
        self.enterContext(patch.object(gate.subprocess, "run", side_effect=AssertionError))
        self.decision = {
            "source": gate.SOURCE,
            "wheel_sha256": PIN["checksums"][gate.WHEEL],
            "m0_review": URL + "150",
            "m1_review": URL + "151",
            "host_filter_review": URL + "153",
            "host_filter_review_head": gate.HOST_HEAD,
            "operator_scope": "project_controlled",
            "project_run_artifact_sha256": gate.M1_ARTIFACT,
            "independent_operator_acceptance": False,
            "external_origin_verified": False,
        }
        self.responses = {
            "git/ref/tags/v0.2.0": {
                "ref": "refs/tags/v0.2.0",
                "object": {"type": "commit", "sha": gate.SOURCE},
            },
        }
        for number, head, merge, tree in (
            ("150", gate.M0_HEAD, gate.M0_MERGE, gate.M0_TREE),
            ("151", gate.M1_HEAD, gate.M1_MERGE, gate.M1_TREE),
            ("153", gate.HOST_HEAD, gate.HOST_MERGE, gate.HOST_TREE),
        ):
            self.responses["git/commits/" + merge] = {"sha": merge, "tree": {"sha": tree}}
            self.responses["pulls/" + number] = {
                "number": int(number),
                "merged": True,
                "html_url": URL + number,
                "merge_commit_sha": merge,
                "base": {"ref": "main", "repo": {"id": gate.REPOSITORY_ID}},
                "head": {"sha": head},
            }
        self.api = self.enterContext(
            patch.object(gate, "public_get", side_effect=self.responses.__getitem__)
        )

    def check(self, **edits):
        gate.require_reviewed_acceptance({**PIN, "acceptance": {**self.decision, **edits}})

    def test_historical_pin_refuses_publication(self):
        with self.assertRaisesRegex(gate.Rejected, "reviewed_acceptance_missing"):
            gate.require_reviewed_acceptance(PIN)
        self.api.assert_not_called()

    def test_wrong_workflow_context(self):
        for key in CONTEXT:
            with (
                patch.dict(os.environ, {key: "other"}),
                self.assertRaisesRegex(gate.Rejected, "publishing_context"),
            ):
                self.check()
        self.api.assert_not_called()

    def test_wrong_scope_or_reused_evidence(self):
        for k, v in (
            ("operator_scope", "independent"),
            ("independent_operator_acceptance", True),
            ("external_origin_verified", True),
            ("independent_operator_acceptance", 0),
            ("project_run_artifact_sha256", "a" * 64),
            ("source", "b" * 40),
            ("wheel_sha256", "0" * 64),
            ("m0_review", URL + "145"),
            ("m1_review", "https://example.invalid/anything"),
            ("m1_review", URL + "150"),
            ("host_filter_review_head", gate.M0_HEAD),
            ("host_filter_review_head", gate.M1_HEAD),
            ("host_filter_review_head", "73d386ab87b8accd6fa81bcb50b3f1b9caa9e6a0"),
            ("host_filter_review", URL + "152"),
        ):
            with (
                self.subTest(key=k),
                self.assertRaisesRegex(gate.Rejected, "reviewed_acceptance_binding"),
            ):
                self.check(**{k: v})
        self.api.assert_not_called()

    def test_review_head_base_and_merge(self):
        for number in ("150", "151", "153"):
            for key, value in (
                ("merged", False),
                ("number", 152),
                ("number", float(number)),
                ("head", None),
                ("base", {"ref": "main", "repo": None}),
                ("html_url", URL + "152"),
                ("merge_commit_sha", "b" * 40),
                ("base", {"ref": "main", "repo": {"id": 1}}),
                ("head", {"sha": "0" * 40}),
                ("merge_commit_sha", None),
            ):
                row = self.responses["pulls/" + number]
                with patch.dict(row, {key: value}), self.assertRaises(gate.Rejected):
                    self.check()

    def test_changed_review_trees_and_commit_identities(self):
        for merge in (gate.M0_MERGE, gate.M1_MERGE, gate.HOST_MERGE):
            data = self.responses["git/commits/" + merge]
            for changed in ({"tree": {"sha": "0" * 40}}, {"sha": "b" * 40}, {"tree": None}):
                with (
                    self.subTest(merge=merge, changed=changed),
                    patch.dict(data, changed),
                    self.assertRaisesRegex(gate.Rejected, "wrong_review_tree"),
                ):
                    self.check()

    def test_cannot_reuse_candidate_or_project_review_for_host(self):
        for key in ("m0_review", "m1_review"):
            with self.subTest(key=key), self.assertRaisesRegex(
                gate.Rejected, "reviewed_acceptance_binding"
            ):
                self.check(host_filter_review=self.decision[key])
        self.api.assert_not_called()

    def test_rehearsal_needs_no_tag_or_acceptance(self):
        self.responses.pop("git/ref/tags/v0.2.0")
        with patch.dict(os.environ, {}, clear=True):
            result = gate.verify_review_history()
        self.assertEqual(list(result), ["150", "151", "153"])
        self.assertEqual(result["153"], {
            "head": gate.HOST_HEAD, "merge": gate.HOST_MERGE, "tree": gate.HOST_TREE,
        })
        self.assertIsNone(PIN["acceptance"])
        self.assertEqual(self.api.call_count, 6)

    def test_open_or_substituted_host_review_never_passes_rehearsal(self):
        row = self.responses["pulls/153"]
        for edits in (
            {"merged": False},
            {"head": {"sha": gate.M1_HEAD}},
            {"merge_commit_sha": gate.M1_MERGE},
            {"base": {"ref": "other", "repo": {"id": gate.REPOSITORY_ID}}},
        ):
            with (
                self.subTest(edits=edits),
                patch.dict(row, edits),
                self.assertRaises(gate.Rejected),
            ):
                gate.verify_review_history()

    def test_dry_run_rejects_wrong_host_tree_before_staging(self):
        self.responses[""] = {
            "id": gate.REPOSITORY_ID, "owner": {"id": gate.OWNER_ID}, "full_name": gate.REPO
        }
        self.responses["git/commits/" + gate.HOST_MERGE]["tree"] = {"sha": gate.M1_TREE}
        with tempfile.TemporaryDirectory() as work:
            target = Path(work).resolve() / "staging"
            args = [
                "preflight", "--pin", str(BASE / "tuc-0.2.0-pin.json"),
                "--bundles", str(BASE / "tuc-0.2.0-bundles.jsonl"),
                "--archive", "fixture.zip", "--gh", "fixture", "--output", str(target),
            ]
            with (
                patch.object(sys, "argv", args),
                patch.object(sys, "stdout", new_callable=StringIO) as stdout,
                patch.object(gate, "validate_archive", return_value={}),
                patch.object(gate, "verified_cli"),
                patch.object(gate, "verify_signatures") as signatures,
            ):
                self.assertEqual(gate.main(), 1)
            self.assertEqual(json.loads(stdout.getvalue()), {
                "status": "REJECTED", "reason": "wrong_review_tree",
            })
            signatures.assert_not_called()
            self.assertFalse(target.exists())

    def test_missing_host_decision_has_no_network_or_subprocess(self):
        for key in ("host_filter_review", "host_filter_review_head"):
            partial = {k: v for k, v in self.decision.items() if k != key}
            with self.subTest(key=key), self.assertRaisesRegex(
                gate.Rejected, "reviewed_acceptance_missing"
            ):
                gate.require_reviewed_acceptance({**PIN, "acceptance": partial})
        self.api.assert_not_called()

    def test_wrong_tag(self):
        self.responses["git/ref/tags/v0.2.0"]["object"]["sha"] = gate.M1_HEAD
        with self.assertRaisesRegex(gate.Rejected, "release_tag_identity"):
            self.check()

    def test_release_decision_requires_a_direct_tag_on_the_package_source(self):
        pin = gate.read_pin(BASE / "tuc-0.2.0-accepted.json")
        self.assertEqual(pin["acceptance"], self.decision)
        tag = self.responses["git/ref/tags/v0.2.0"]
        for invalid in (
            {},
            {"type": "tag", "sha": gate.SOURCE},
            {"type": "commit", "sha": "abf77b4f7b26933054f6db29309ea3e5a5f6fefd"},
        ):
            with patch.dict(tag, {"object": invalid}), self.assertRaisesRegex(
                gate.Rejected, "release_tag_identity"
            ):
                gate.require_reviewed_acceptance(pin)
        self.assertEqual(gate.require_reviewed_acceptance(pin), gate.verify_review_history())

    def test_synthetic_path_checks_all_links(self):
        self.check()
        self.assertEqual(
            [call.args[0] for call in self.api.call_args_list],
            [
                "pulls/150",
                "git/commits/" + gate.M0_MERGE,
                "pulls/151",
                "git/commits/" + gate.M1_MERGE,
                "pulls/153",
                "git/commits/" + gate.HOST_MERGE,
                "git/ref/tags/v0.2.0",
            ],
        )
