# TUC 0.2.0 research release

**Accepted for protected publication.** The release owner approved the
original wheel and source distribution from [PR #150](https://github.com/kirchherr/TUC/pull/150).
The [decision](tuc-0.2.0-accepted.json) binds these files to the
[project-run validation](../evidence/PROJECT_REPRODUCTION_9FB35EF.md).
No independent reproduction is claimed. A successful deployment and
verification of both PyPI files are still required to close M2.

TUC 0.2.0 packages portable FP32 model bundles, model-bound requests, reusable
CPU build sessions and the installed `tuc-model-app` single and batch interface.
The reviewed execution scope is Linux x86-64, CPython 3.12, local Docker and
the bounded all-C11 path. The current model, shape, request and cumulative
session limits apply. The model path validates identities and public output
data. Runtime planning for other targets has separate execution requirements.

## Accepted build

| Record | Value |
| --- | --- |
| Source | `9fb35efc442d75cb0df73beb5025ee89258df978` |
| Build | [48736079581, attempt 1](https://github.com/kirchherr/TUC/actions/runs/48736079581) |
| Artifact | `16498177920` |
| ZIP SHA-256 | `fe0a0782b4683486a68a0b67636fd6bdfe89a87740fc24e508d0968ed6cda36f` |
| Wheel SHA-256 | `ee28960379611e1c20ccef9b08fbf298119accf388005c9045956e680a1ce2a6` |
| Source distribution SHA-256 | `013c1ff8a86d8467af7735960e0144e33eeccba9953d3c72bdabdc699c9a0941` |
| Worker OCI SHA-256 | `84dc4d9c0d5efd7e4120503fabfbbd8afe9cb90d584b206ff7ae4b587927cca7` |
| Package SBOM SHA-256 | `2de3635d3021b7799665d4a093abe6c80fe5537236a17b847bee2ecfb9fd3d2d` |
| Worker SBOM SHA-256 | `273a6e9aea9b873655e6da58e9d60e2cf1743f2624d3fdb90ab8224cdd699ce6` |

The [project-controlled rehearsal](https://github.com/kirchherr/TUC/actions/runs/48798034191/job/150028279766)
used this exact wheel outside the checkout. The
[delivery and pilot rehearsal](https://github.com/kirchherr/TUC/actions/runs/49486720675/job/152343135621)
rechecked the archive, eight signed subject bindings and the synthetic
calibration rollback. Both runs provide project evidence. The CSV integration
scripts are supplied separately from the wheel.

After the candidate review, the [project run](https://github.com/kirchherr/TUC/actions/runs/49521686768/job/152462577244)
repeated all three installed consumer experiments. Each audit passed 18
scalar comparisons and four rejection checks. Session reuse, CLI lifecycle
and synthetic calibration rollback passed. The project verified the twelve
client records offline. [Run identity and limits](https://github.com/kirchherr/TUC/blob/dcf0da10f3d31c765676a0adb5c80212f68145e0/docs/evidence/PROJECT_REPRODUCTION_9FB35EF.md)

The [M1 review](https://github.com/kirchherr/TUC/pull/151) merged on
December 15. [PR #153](https://github.com/kirchherr/TUC/pull/153) recorded
the [December 16 host recheck](../evidence/RELEASE_HOST_9FB35EF.md). The project
repeated the original wheel tests and synthetic pilot on a temporary runner
with libseccomp 2.6.2. This observation is specific to that runner. The
PyPI payload contains the wheel and source distribution only.
Keep the original worker archive as evidence. The separate worker refresh
has its own digest and falls outside this candidate.

## Release scope and evidence

The [host assessment](../evidence/RELEASE_HOST_9FB35EF.md) excludes worker
deployment and conversion of untrusted source. The experiments used synthetic
calibration data. Evaluate other hosts separately. Other hardware targets,
performance gains, unrestricted plugin or source execution and organizational
deployment have separate acceptance requirements.

The [protected transfer](https://github.com/kirchherr/TUC/actions/runs/50071408123)
and [publisher dry run](https://github.com/kirchherr/TUC/actions/runs/50260684585)
matched the original files. The [CycloneDX package SBOM](0.2.0/tuc.cdx.json),
[Objective Delta data-only kit](0.2.0/tuc-objective-delta-reproduction-kit-v0.zip)
and [replay receipt](0.2.0/tuc-objective-delta-reproduction-receipt.v0.json)
are preserved here with their [signed statements](tuc-0.2.0-bundles.jsonl).

## Verify the distributions

Place the two downloaded distributions in `dist/`. From the repository
root, check the [file hashes](0.2.0/distributions.sha256) and original
build signatures with GitHub CLI 2.106.1. The source tag `v0.2.0`
identifies the package commit. The publishing workflow has a later commit.

```bash
set -euo pipefail
(cd dist && sha256sum --strict --check ../docs/release/0.2.0/distributions.sha256)
for file in dist/tuc-0.2.0-py3-none-any.whl dist/tuc-0.2.0.tar.gz; do
  for predicate in https://slsa.dev/provenance/v1 https://cyclonedx.org/bom; do
    gh attestation verify "$file" --repo kirchherr/TUC \
      --bundle docs/release/tuc-0.2.0-bundles.jsonl \
      --signer-workflow kirchherr/TUC/.github/workflows/research-release-candidate.yml \
      --signer-digest 9fb35efc442d75cb0df73beb5025ee89258df978 \
      --source-digest 9fb35efc442d75cb0df73beb5025ee89258df978 \
      --source-ref refs/heads/main --deny-self-hosted-runners \
      --cert-oidc-issuer https://token.actions.githubusercontent.com \
      --predicate-type "$predicate"
  done
done
```
