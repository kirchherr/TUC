# TUC 0.2.0 project validation on Linux

On 15 December 2026 TUC installed the original protected wheel on a fresh
GitHub-hosted runner and exercised the model API, sessions, installed CLI
and synthetic measurement pilot. All [17 job steps](https://github.com/kirchherr/TUC/actions/runs/49521686768/job/152462577244)
passed, including 133 focused tests. TUC controlled this run. No independent
tester participated. The [M1 decision](../../rfcs/0344-project-controlled-release-validation.md)
takes effect when the normal evidence review merges. Publication is a separate
decision under [release governance](../RELEASE_GOVERNANCE.md).

## Which code ran

| Item | Recorded identity |
| --- | --- |
| [Protected build](https://github.com/kirchherr/TUC/actions/runs/48736079581) | Source `9fb35efc442d75cb0df73beb5025ee89258df978`, attempt 1, artifact `16498177920` |
| Build archive SHA-256 | `fe0a0782b4683486a68a0b67636fd6bdfe89a87740fc24e508d0968ed6cda36f` |
| Supplied wheel SHA-256 | `ee28960379611e1c20ccef9b08fbf298119accf388005c9045956e680a1ce2a6` |
| [Codeowner approval](https://github.com/kirchherr/TUC/pull/150#pullrequestreview-6346949353) | Reviewed head `dffcd7c6b7715bc01a07c49eaa4a96c5ae882823` |
| [Merged candidate evidence](https://github.com/kirchherr/TUC/pull/150) | Main `d8f40b865ba1dc386351e1ef654741b08e349a2b` |
| [Post-review workflow](https://github.com/kirchherr/TUC/blob/c319bc2fc8a36090ea1b4cdf8a1a50673424ceb9/.github/workflows/verify-candidate-delivery.yml) | Commit `c319bc2fc8a36090ea1b4cdf8a1a50673424ceb9`, run `49521686768`, attempt 1 |
| [Project observations](https://github.com/kirchherr/TUC/actions/runs/49521686768/artifacts/16869457823) | 96,517 bytes, SHA-256 `8b00f74b0b627e9d25d45a774c3c3221b40e25ff811ffac3c0e6537bb9edd04a` |

The reviewed head, PR test merge and main share tree
`8b2c5fe592c5d5c2f8222953e6aaec13317b509a`.
The [main regression](https://github.com/kirchherr/TUC/actions/runs/49495951718/job/152373887498)
passed 7,884 tests with two skips. The project workflow compared the
consumer procedure, lock and auditor with the reviewed inputs, downloaded
the protected archive by ID and verified nine checksums and eight signed
statements. It used the supplied distribution outside the checkout.
[Candidate manifest](research-candidate-9fb35ef/candidate-artifacts.json) ·
[Verified delivery](project-reproduction-9fb35ef/staged/delivery.json)

## Results and limits

| Check | Observation |
| --- | --- |
| Core, session and CLI | Each numerical audit passed 18 scalar comparisons and four rejection controls across three contexts. |
| Session lifecycle | Two builds, four invocations, three successes, sequences `[1,2,1]`, terminal cleanup and closed-session rejection. |
| Installed CLI | Three successful requests, batch `[1,2]`, single `1`, seven rejection controls and clean workspaces. |
| [Synthetic CSV pilot](project-reproduction-9fb35ef/observations/pilot-summary.json) | Scores `[1,-0.5,1.75]`, changed calibration `[1.5,0,2.25]`, original identities and scores restored. Incomplete input and overwrite attempts were rejected. |

The pilot used three [example measurements](../../integration/measurement_pilot/example/measurement_export.csv).
All three score vectors and request identities agree with the
[earlier pilot](https://github.com/kirchherr/TUC/actions/runs/49486720675/job/152343135621).
The completion times and corresponding output hashes changed. The results
cover only the fixed FP32, all-C11 Linux x86-64 path. They establish no
time savings, real-data acceptance or production readiness.

### Runner assessment

The [runner observations](project-reproduction-9fb35ef/project-host.json)
record CPython 3.12.16, Docker 28.0.4, cgroup v2, runc 1.5.3 and Docker's
built-in seccomp profile. The runtime reported libseccomp 2.5.5 and the
Ubuntu package was `2.5.5-1ubuntu3.1`. The workflow checked the runtime,
cgroup and filter settings before executing the fixed project inputs.
The [Ubuntu package listing](https://packages.ubuntu.com/seccomp) and
[upstream 2.6.2 fixes](https://github.com/seccomp/libseccomp/releases/tag/v2.6.2)
do not establish equivalent fixes in this runtime. The inventory cannot
certify effective filter behavior or the precise daemon linkage.
`host_filter_patch_accepted` remains false. Review applicable fixes and
the [worker and converter findings](RESEARCH_CANDIDATE_9FB35EF.md#worker-review)
before public release or use with other inputs. Keep the existing execution
and isolation limits.

## Verify the retained evidence

The [job summary](project-reproduction-9fb35ef/job.json) records the source
and run identities for review against GitHub. All 19 entries in the
[original job manifest](project-reproduction-9fb35ef/SHA256SUMS) matched the
downloaded artifact and job log. The 12 files under `native/` and
`project-audit.json` matched the [earlier run](https://github.com/kirchherr/TUC/actions/runs/48798034191/job/150028279766)
byte for byte. The repository stores those bytes once, in
[supplied-wheel](research-candidate-9fb35ef/supplied-wheel) and the
[offline audit](research-candidate-9fb35ef/rehearsal-ci/supplied-model-offline-audit.json).
The other six entries are retained under
[project-reproduction-9fb35ef](project-reproduction-9fb35ef).
The job manifest uses its original archive paths. The test maps those paths
to the fixed repository copies and checks all digests.

Run from the root of a trusted checkout. The first command needs only the
standard library. Run the second with the project test dependencies.

```bash
python -I -S scripts/audit_supplied_model_candidate.py \
  docs/evidence/research-candidate-9fb35ef/supplied-wheel
python -m pytest -q tests/test_project_reproduction.py
```

These commands check the retained numerical, lifecycle and pilot results
offline. They cannot establish who ran the job. Inspect the linked workflow,
commit and job history for that question. Use the
[supplied candidate procedure](../SUPPLIED_CANDIDATE_OPERATOR.md) for a new run.
