# Review Policy

TUC uses pull request review, CODEOWNERS, RFCs, and CI checks to protect compiler
correctness, security boundaries, and release integrity.

## Review with one maintainer

Use a pull request for every change to the default branch. Review the
actual diff, test results and outstanding discussions before merging.
The [branch rules](BRANCH_PROTECTION.md) require current checks and
resolved conversations. They require zero approving reviews and allow
the maintainer to merge after the technical review.

[CODEOWNERS](../.github/CODEOWNERS) identifies the accounts responsible
for each path and can route review requests. A second account does not
establish a second reviewer. Describe automated checks and technical
review accurately and claim independent review only when it occurred.

A merge never authorizes a release. The release owner must explicitly
authorize publication and the [deployment rules](RELEASE_GOVERNANCE.md)
still apply.

## Critical Change Classes

Cover these changes explicitly in the technical review:

- GitHub Actions, Dependabot, release workflows, branch rules, or publishing.
- Dockerfiles, dependency manifests, package metadata, or build-system changes.
- Parser, frontend metadata, IR model, IR dumps, lowering, or dialect contracts.
- Backend capability schemas, backend conformance, manifests, or simulator
  behavior.
- Runtime partitioning, transfer-cost modeling, manual placement overrides,
  runtime plans, or generated artifact handling.
- Proof examples, proof metadata, proof golden files, HAC-IR proof fixtures,
  runtime-plan proof fixtures, or proof documentation.
- Security baseline, release governance, branch protection, or vulnerability
  handling.
- RFCs that change compatibility, architecture, backend contracts, governance,
  or release policy.

## Review Expectations

The technical review should answer:

- Which trust boundary changed?
- Which invariants are validated before lowering or publishing?
- What resource budget prevents graph, metadata, artifact, or CI abuse?
- Does the change add imports, subprocesses, dynamic libraries, network access,
  generated-code execution, or filesystem writes?
- Are diagnostics bounded and free of secrets or misleading fallbacks?
- Which tests or golden artifacts prove the intended behavior?
- If claims, proof gates, public evidence, source ingestion, or performance
  boundaries changed, does `python examples/research_scope_claim_gate.py` still
  pass, bind missing source-ingestion approval, and keep production compiler,
  vendor replacement, native performance, source-ingestion, plugin-execution,
  and generated-artifact claims blocked?
- If placement overrides are involved, does the PR follow
  [Runtime manual override policy](RUNTIME_OVERRIDE_POLICY.md)?
- If proof artifacts changed, does the PR answer
  [Proof artifact review checklist](PROOF_ARTIFACT_REVIEW.md)?

## Merge Policy

A maintainer may merge when:

- Required checks pass.
- The technical review covers the current changes and conversations are resolved.
- Security-relevant questions are answered in the PR or linked RFC.
- Any temporary exception is documented as follow-up work.

Do not merge by bypassing review except during a documented incident recovery.

## CODEOWNERS Maintenance

CODEOWNERS must be updated when:

- New compiler, runtime, backend, parser, or release directories are added.
- Maintainer teams are introduced.
- GitHub workflow names or release paths change.
- A new externally consumed API or artifact format is introduced.
