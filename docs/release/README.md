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
distribution hashes. The local preflight only stages files. A separate
Linux rehearsal used the proposed shell checks with local copies. It
verified the same packages and rejected eleven invalid inputs or contexts.
See the [local rehearsal record](linux-rehearsal.json). It records no
trusted-publisher decision and no hosted transfer.

## Decisions before activation

1. Confirm the M1 evidence review merged with the expected head and tree.
   The project controls the run. Both independent-acceptance fields remain
   false. Check any change to the expected source or process before reuse.
2. Review the host filter and image findings for the declared scope.
   Inspect the actual decision, its evidence, the reviewed head and the
   main-branch merge. A PR link alone cannot prove that a risk was resolved.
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
