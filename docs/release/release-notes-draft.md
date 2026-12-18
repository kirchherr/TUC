# TUC 0.2.0 release notes for review

**Draft for the release owner.** [PR #150](https://github.com/kirchherr/TUC/pull/150)
records the reviewed candidate. TUC tested the supplied wheel on a fresh
GitHub-hosted runner. No independent reproduction is claimed. The regular
evidence review and the publishing controls are separate decisions.

TUC 0.2.0 packages portable FP32 model bundles, model-bound requests, reusable
CPU build sessions and the installed `tuc-model-app` single and batch interface.
The reviewed execution scope is Linux x86-64, CPython 3.12, local Docker and
the bounded all-C11 path. The current model, shape, request and cumulative
session limits apply. The model path validates identities and public output
data. Runtime planning for other targets has separate execution requirements.

## Candidate identities

| Record | Candidate value |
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
proposed PyPI payload contains the wheel and source distribution only.
Keep the original worker archive as evidence. The separate worker refresh
has its own digest and falls outside this candidate.

## Decisions for the final notes

- Recheck current advisories and the intended deployment host. The
  [assessment](../evidence/RELEASE_HOST_9FB35EF.md) excludes worker deployment
  and conversion of untrusted source.
- The [protected transfer](https://github.com/kirchherr/TUC/actions/runs/50071408123)
  matched both original distributions. Check the [publisher dry run](README.md#test-the-publisher)
  and recheck the configured PyPI binding before authorizing a release.
- Add the release decision, original source tag, protected deployment and
  final distribution links when available.

Keep the bounded model scope explicit. Other hardware targets, performance
gains, unrestricted plugin or source execution and organizational deployment
have separate acceptance requirements.
