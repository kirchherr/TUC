# Review the TUC 0.2.0 release procedure

The project selected [protected build 48736079581](https://github.com/kirchherr/TUC/actions/runs/48736079581)
in [PR #150](https://github.com/kirchherr/TUC/pull/150). The
[project validation report](../evidence/PROJECT_REPRODUCTION_9FB35EF.md)
covers the supplied wheel on a fresh Linux runner. Its M1 review is
[PR #151](https://github.com/kirchherr/TUC/pull/151). This review concerns
transport and publishing controls. It grants no permission to publish.
The [workflow proposal](publish-research-release.yml) is stored under
`docs/release` for review with no Actions trigger. The
[candidate pin](tuc-0.2.0-pin.json) leaves `acceptance` unset.

[PR #152](https://github.com/kirchherr/TUC/pull/152) recorded the original
procedure. [PR #153](https://github.com/kirchherr/TUC/pull/153) merged the
[December 16 host recheck](../evidence/RELEASE_HOST_9FB35EF.md) as
[`ae0b5e5`](https://github.com/kirchherr/TUC/commit/ae0b5e5c5af5c3f718e79a38cf44341335178103).
It covers the bounded model run on the assessed host. Worker deployment
and conversion of untrusted source remain outside the recommendation.

## Review the inputs

The proposed release uses the original archive 16498177920, source
`9fb35efc442d75cb0df73beb5025ee89258df978`, and the two distributions
identified in the [M0 evidence](../evidence/RESEARCH_CANDIDATE_9FB35EF.md).
A new build needs a new review. The
[five signed statements](tuc-0.2.0-bundles.jsonl) are an exact selection
from the three retained M0 files. The Delta statements for earlier runs
remain in the archive of evidence. The offline tests compare the selected
bytes and all eight subject and predicate pairs. Verifying their signatures
separately requires the pinned verifier and current trust material.

From the repository root with the usual test dependencies, run the offline tests.

```bash
python -m pytest -q tests/test_research_release_preflight.py
```

For a local rehearsal, provide absolute paths to the preserved original
archive, the verified GitHub CLI 2.106.1 executable and an unused output
directory with an existing parent. Use the reviewed Linux preparation tool
to extract the executable from the official archive. The preflight contacts
public GitHub endpoints for repository identity and trust material.
Local requests use anonymous access. In Actions the proposed verification
step uses the [job token](https://docs.github.com/en/actions/how-tos/security-for-github-actions/security-guides/use-github_token-in-workflows)
for read access to repository metadata, reviews, commits and the release
tag. Only a fixed set of GET paths is permitted. The verifier never follows
redirects from the API or passes the token to the signature tool. HTTP
failures report the status and a zero remaining quota when indicated.
The [separate publishing job](https://docs.pypi.org/trusted-publishers/using-a-publisher/)
has no checkout and remains behind the protected environment.

```bash
python3.12 -I -S scripts/preflight_research_release.py \
  --pin docs/release/tuc-0.2.0-pin.json \
  --archive "$ARCHIVE" --gh "$VERIFIER" \
  --bundles docs/release/tuc-0.2.0-bundles.jsonl --output "$OUTPUT"
```

Check the output receipt, the eight verification results and both
distribution hashes. The local preflight only stages files. An error
reading or matching review metadata stops the run before staging.

## What the current rehearsal checks

Both modes read the merged GitHub pull requests for the candidate (#150),
project validation (#151) and host assessment (#153). For each one the
verifier checks the repository, target branch, reviewed head, merge commit
and Git tree. The receipt records the three identities in `reviewed_merges`.
The fixed set of Git object lookups avoids downloading file patches.
A procedure review such as #152 cannot stand in for the host assessment.

The [December 16 local rehearsal](review-rehearsal-153.json) ran after #153
merged. Windows and Ubuntu verified the same eight signed results and both
original distributions. The package bytes matched the earlier transfer.
The signature reports used different UTC offsets for equivalent instants.
The comparison normalized only the timestamps in the verification results.
The Linux transfer checks rejected eleven invalid inputs or contexts.
The original [verifier snapshot](preflight-152.py.txt) preserves the bytes
referenced by the [earlier local](linux-rehearsal.json) and
[hosted](hosted-rehearsal.json) records.

The rehearsal works with `acceptance` unset and without a release tag.
It leaves `publication_preflight` and `acceptance_record_checked` false.
Publication still needs a reviewed decision for this exact source and
host review, the protected workflow context and a tag at the candidate
source. A successful local run grants no authority to publish.

## What the hosted rehearsal tested

The [first attempt](https://github.com/kirchherr/TUC/actions/runs/49531671470/job/152497348212)
downloaded the original archive but stopped on an HTTP error during the
anonymous metadata lookup. The log did not record the status code. The
revised lookup restricts the job token to the repository reads described
above and reports HTTP status without printing response bodies.

On December 15 the [verification job](https://github.com/kirchherr/TUC/actions/runs/49532307940/job/152499515332)
checked the archive, verified eight signed subject bindings and transferred
the wheel and source distribution. A [second job](https://github.com/kirchherr/TUC/actions/runs/49532307940/job/152499848593)
received exactly those two files and verified both digests. A separate
download matched the transfer archive digest. Both files matched the
originals byte for byte. The eight verifier outputs matched the downloaded
[M1 job](https://github.com/kirchherr/TUC/actions/runs/49521686768/job/152462577244)
outputs. The [record](hosted-rehearsal.json) retains the digests and job
identities after temporary artifact expiry. Offline tests compare the
retained inputs and results. The actual jobs require review on GitHub.

The [test workflow](https://github.com/kirchherr/TUC/blob/a183f3df0b20b48c3c036155c701cfa9083ce81d/.github/workflows/rehearse-release-transfer.yml)
ran on a separate branch with read permissions. It required a negative
publication decision for transfer and had no publishing step, environment
or OIDC permission. Keep it off main. In the proposed workflow a dry run
stops before transfer. A protected dispatch, the PyPI binding and upload
remain separate checks. See the [security assessment](SECURITY-REVIEW.md) and
[release notes for review](release-notes-draft.md).

## Check the transfer on protected main

The [verification workflow](../../.github/workflows/verify-research-release.yml)
has a different filename from the proposed PyPI publisher. It accepts a
manual dispatch without inputs and checks the repository, owner, protected
`main` ref and workflow commit before checkout. It has read access to
repository data, no environment and no OIDC permission. Keep the candidate
pin unchanged. The workflow never requests a release tag.

After review and merge, select **Verify the TUC 0.2.0 release transfer** in
Actions and run it on `main`. Record the commit, run, attempt and both job
IDs. Check both jobs for success. A skipped job leaves the check open.

1. The first job downloads artifact `16498177920` from build `48736079581`.
   It checks the signed inputs and three merged reviews. It compares the
   complete preflight file with the canonical `release_input` from the
   [reviewed Linux rehearsal](review-rehearsal-153.json). The digest covers
   the expected count of eight signature checks, the package and verifier
   identities and the negative publication decision. The log lists the
   hash of each signature report.
2. The transfer contains only the wheel and source distribution. The
   recipient requires a single artifact ID from the verification job,
   rejects extra or linked files and checks both digests against fixed
   values from the original pin. Compare the printed digests in both jobs
   with the [release notes](release-notes-draft.md). The transfer artifact
   has one-day retention. It cannot replace the original candidate archive.
3. If the archive is unavailable or a check fails, stop and investigate.
   The workflow has no fallback build. Retain the logs and artifact digest
   before expiry. This test exercises the protected transfer only. A
   replacement publisher still needs its own review and dry run.

The [offline tests](../../tests/test_release_transfer_rehearsal.py) compare
the action pins and verification commands with the inactive proposal. On
Linux they exercise the receipt, artifact ID and receiving checks with
valid and invalid fixtures. No account credentials are needed.

## Decisions before activation

1. Confirm the M1 evidence review merged with the expected head and tree.
   The project controls the run. Both independent-acceptance fields remain
   false. Check any change to the expected source or process before reuse.
2. Recheck the intended host and current advisories against the scope in
   #153. Inspect the decision and the two original package hashes.
   The merge identity checks cannot assess a different host.
3. Review the workflow proposal, pinned actions and caller permissions.
   Verify the PyPI Trusted Publisher entry for owner `kirchherr`, repository
   `TUC`, workflow `publish-research-release.yml` and environment `pypi`.
   Confirm branch, immutable tag and deployment protections. The current
   proposal leaves the historical publisher disabled.
4. Any activation requires a separate reviewed change. Perform the hosted
   dry run before publication. Verify all transferred bytes and the original
   archive availability. Review the release notes, checksums and signed
   evidence with the release owner. Keep the two package files as the only
   input to the publishing job.
5. The release tag must identify the accepted package source. Publication
   also needs the explicit release decision and eligible protected
   environment approval under the [release policy](../RELEASE_GOVERNANCE.md).

The verifier checks the references to the reviews, the approved identities
and the tag. Human review remains responsible for decision content, PyPI
configuration and the applicable security assessment. No release claim,
performance result, independent reproduction or real-data acceptance follows
from this procedure.
