# Supplied bounded-model candidate procedure

For TUC 0.2.0 the project operates the
[M1 run](evidence/PROJECT_REPRODUCTION_9FB35EF.md) under
[RFC0344](../rfcs/0344-project-controlled-release-validation.md).
Use the exact original distribution and retain the actual run origin.
Separate operator control is required only for an additional independent
claim. A project run keeps both independence fields false.

This procedure installs the 0.2.0 wheel from protected run `48736079581` on
source `9fb35efc442d75cb0df73beb5025ee89258df978`. The candidate archive is
available through January 10, 2027. Preserve its authenticated contents for
the independent run. Use the reviewed checkout for the procedure and retain
its revision with the returned observation.
[Candidate archive](https://github.com/kirchherr/TUC/actions/runs/48736079581/artifacts/16498177920) ·
[Candidate evidence](evidence/RESEARCH_CANDIDATE_9FB35EF.md)

## Environment and wheel verification

Use a disposable Linux x86-64 host under your control with CPython 3.12, venv,
Git at `/usr/bin/git`, Docker at `/usr/bin/docker`, and the local
`/var/run/docker.sock`. Use cgroup v2 for this audit. The original runner
can observe both cgroup versions, while the retained candidate auditor
requires version 2. The fixed clients build and execute isolated C11
workloads. Their requirements come from the hash-locked research toolchain.

Compare the candidate ZIP and all file digests to the recorded manifest.
Verify the supplied wheel before installing it. Prepare the version-pinned
Linux GitHub CLI in a new directory with an existing parent. The preparer
authenticates the archive and executable separately.
[Artifact manifest](evidence/research-candidate-9fb35ef/candidate-artifacts.json)

```bash
curl --proto '=https' --proto-redir '=https' --tlsv1.2 --location --fail \
  --output /absolute/path/gh_2.106.1_linux_amd64.tar.gz \
  https://github.com/cli/cli/releases/download/v2.106.1/gh_2.106.1_linux_amd64.tar.gz
python3.12 -I -S scripts/prepare_research_verifier.py \
  --archive /absolute/path/gh_2.106.1_linux_amd64.tar.gz \
  --output /absolute/path/verified-gh
```

Use the prepared executable and the retained signed bundle to verify the wheel.

```bash
/absolute/path/verified-gh/gh attestation verify /absolute/path/tuc-0.2.0-py3-none-any.whl \
  --bundle docs/evidence/research-candidate-9fb35ef/provenance-bundles.jsonl \
  --repo kirchherr/TUC \
  --signer-workflow kirchherr/TUC/.github/workflows/research-release-candidate.yml \
  --signer-digest 9fb35efc442d75cb0df73beb5025ee89258df978 \
  --source-digest 9fb35efc442d75cb0df73beb5025ee89258df978 \
  --source-ref refs/heads/main \
  --cert-oidc-issuer https://token.actions.githubusercontent.com \
  --predicate-type https://slsa.dev/provenance/v1 \
  --deny-self-hosted-runners --format json > wheel-provenance.json
```

Compare the certificate with GitHub repository ID `1260144654`, owner ID
`159765997`, the `github-hosted` runner, the `workflow_dispatch` trigger and
run `48736079581`, attempt 1. Use the current repository identity for the
numeric ID comparison.
[Recorded provenance verification](evidence/research-candidate-9fb35ef/provenance-verification.json)

## Execute and return the observations

Fetch the source objects for the fixed candidate. Use a fresh absolute output
directory outside the checkout with an existing parent. The runner checks
the wheel hash first, reads the finite source-material list from Git and
installs the authenticated wheel in a fresh environment. The fixed consumers
exercise model execution, session reuse and the installed CLI.

```bash
git fetch --no-tags --depth=1 https://github.com/kirchherr/TUC.git \
  9fb35efc442d75cb0df73beb5025ee89258df978
python3.12 -I -S scripts/rehearse_supplied_model_wheel.py run \
  --wheel /absolute/path/tuc-0.2.0-py3-none-any.whl \
  --output /absolute/path/outside-checkout/tuc-supplied-9fb35ef
```

Return `rehearsal.json`, the three clients' `record.json`, `audit.json` and
`ci-record.json`, `session/session-observation.json`, `cli/cli-observation.json`,
and the verified wheel provenance. Include your identity, who administers
the host, the handoff revision, the command/run log and the agreed return
channel. Review locally recorded paths and environment details before sharing.

Supply the configured Docker runtime, the daemon's linked libseccomp version,
the actual filter profile and its applicable vendor fixes or backports.
Record any unconfirmed linkage or backport explicitly. An eligible reviewer
separately assesses the host and execution origin. The next libseccomp
review uses the fixes in 2.6.2 or the equivalent
vendor backports for the actual host configuration.
[Upstream libseccomp fixes](https://github.com/seccomp/libseccomp/releases/tag/v2.6.2)

## Offline review

Run the fixed consistency auditor from a trusted checkout. It authenticates
the expected source, wheel, procedure, lock and source-material claims,
reruns the three numerical audits and verifies the lifecycle records. The
returned files are bounded data. The auditor uses the repository's own
numerical verifier.

```bash
python3.12 -I -S scripts/audit_supplied_model_candidate.py \
  /absolute/path/returned/tuc-supplied-9fb35ef > offline-audit.json
```

The reviewer records the external execution origin and the actual host
assessment separately from the numerical and lifecycle results.
