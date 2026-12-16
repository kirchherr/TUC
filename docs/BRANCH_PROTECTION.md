# Branch Protection Policy

The [default branch ruleset](https://github.com/kirchherr/TUC/rules/17319611)
keeps every change to `main` on a pull request with strict CI checks.
On 16 December 2026 the maintainer set required approvals to zero and
turned off mandatory Code Owner approval. The project has one maintainer.
An approval from another account controlled by the same person cannot
demonstrate independent review.

The [review policy](REVIEW_POLICY.md) covers technical review and
evidence. The [release controls](RELEASE_GOVERNANCE.md) still require an
explicit release decision and approval in the protected `pypi` environment.

## Protected Branch

Protect:

```text
main
```

If the repository default branch is renamed, apply the same policy to the new
default branch before deleting or unprotecting `main`.

## Required Pull Request Rules

Enable:

- Require a pull request before merging.
- Set required approvals to zero and leave required Code Owner review off.
- Dismiss stale pull request approvals when new commits are pushed.
- Require conversation resolution before merging.
- Require linear history.
- Allow squash and rebase merges only.
- Keep the bypass list empty, including for administrators.

Do not enable direct pushes to `main`.

## Required Status Checks

Enable strict required status checks, including the branch-up-to-date setting.

Require these pull-request checks:

```text
python
CodeQL
Dependency Review
```

`python` is the main CI job. It runs linting, typing, unit tests, current
examples, the Runtime Evidence Gate, the Runtime Candidate Scoring Gate, and a
baseline benchmark smoke test.

`CodeQL` and `Dependency Review` are security workflow jobs. `OpenSSF Scorecard`
runs on push and schedule, but not on pull requests, so it should not be a
required PR check until the workflow is changed to provide a PR-safe check.

## Force Push And Deletion Rules

Disable:

- Allow force pushes.
- Allow deletions.

These should stay disabled even for administrators unless the repository is
under explicit recovery procedures.

## Optional Rules For Later

Consider enabling these once contributor tooling is ready:

- Require signed commits.
- Require merge queue.
- Restrict pushes to named maintainer teams.

These are not required in v0 because the repository does not yet define
release signing or maintainer teams.

## GitHub UI Setup

Recommended setup through GitHub rulesets:

1. Open repository settings.
2. Open `Rules` and then `Rulesets`.
3. Open the existing `main` branch ruleset.
4. Target the default branch.
5. Enable pull request, status check, linear history, force-push, and deletion
   rules as listed above.
6. Add required checks only after the checks have appeared at least once on a
   pull request.
7. Set enforcement to active.

Branch protection rules can also be used when rulesets are unavailable. The
settings should match this document.

After saving, verify the active ruleset, including the GitHub Actions source
for each required check. Do not commit credentials to automate this check.

## Review Cadence

Review this policy whenever:

- A workflow name or job name changes.
- Native compiler code is added.
- Release automation is added.
- Ownership changes or an independent maintainer joins.
- The default branch is renamed.
