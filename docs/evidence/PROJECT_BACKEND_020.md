# M3 project review of the installed TUC 0.2.0 backend contract

**Decision.** Accept the project-controlled capability and planning test
under [RFC 0346](../../rfcs/0346-project-controlled-backend-validation.md)
on the normal protected merge of this review. Both fresh installations
produced the same [receipt](project-backend-020/receipt.json) without
any changes to TUC core. No discrepancy remains for this package.

TUC controlled the author and reviewer environments and used Codex for
both steps. Independent authorship remains unverified. Separate installs
test reproducibility. They cannot establish the origin of a design.

## Workload and design history

The [design record](project-backend-020/AUTHOR.md) and
[package](project-backend-020/backend.json) specified the expected outcomes
before the first installation. The project took the two operation families
from the [measurement pilot model](../../integration/measurement_pilot/example/model.json).
Unlike the [row statistics example](../../integration/backend_author/row_statistics.json),
`measurement-affine` supports matrix multiplication and rejects reductions
and vector input. It uses row-major data in host RAM.

The project first recorded the acceptance criteria, then committed the
design and eight predictions, then ran the two checks below. The package
passed unchanged on its first run. The two positive cases represent the
projection and bias operation families. The six other cases exercise both
diagnostic classes, including an unsupported operation on a blocked input.

## Installed evidence

Both runs used the [original wheel](../release/0.2.0/publication.json),
[locked requirements](../../integration/backend_author/requirements.txt)
and [verifier from #158](https://github.com/kirchherr/TUC/blob/5c6d5176d880fd0e2e8acf1ee53b46097f339f17/integration/backend_author/verify.py).
Each used a fresh virtual environment outside the checkout with CPython
3.12.3 on Linux x86-64. The project checked the wheel hashes before
installing and compared every one of the 169 installed Python sources
against the wheel before and after the checks.

| Check | Result |
| --- | --- |
| [Author and reviewer observations](project-backend-020/observations.json) | Ubuntu 24.04.1 under WSL and a separate Ubuntu 24.04.4 container with no network and a read-only root. Both project controlled. |
| Installed API and CLI | Identical original report bytes. All eight predictions matched. |
| Diagnostic grid | Two accepted pairs, eight unsupported layouts and ten unsupported operations across all 20 pairs. |
| Compiler assignments | The original `project` probe and separate row-major `matmul` and `elementwise` probes selected `measurement-affine`. |
| Six built-in rejection controls | Execution permission, code inclusion, plugin field, unknown schema, incorrect reason and duplicate key all rejected. |
| Eight additional reviewer controls | Changed input bytes, authorship, assignment, operation, execution permission, diagnostic precedence, softmax and vector-only input all rejected with status 2 and empty standard output. |

The reviewer recomputed the receipt before comparing it with the original
through `--check`. The two JSON files are the only submission inputs. The
reviewer supplied the trusted verifier and dependencies separately.

| Identity | SHA-256 |
| --- | --- |
| Published wheel | `ee28960379611e1c20ccef9b08fbf298119accf388005c9045956e680a1ce2a6` |
| Package file | `78c7dacc8c4a636c39ae1ce67138c977242dca1e4489f5e51f93aaa61f364d52` |
| API and CLI report | `aa507c93dbc98e287f680ca470cc8a37f228bd1045850186769e53cb9c6da5b2` |
| Receipt file | `295d66ced7137559ad8c9aa37811b24f74187031f2067db754ea9872342964a8` |

## Effort and limits

One new manifest and eight cases were needed. Automated drafting and
recording of those cases took about 30 seconds after selecting the model
and scope. This excludes the earlier kit development, roadmap and review
work. No outside assistance or core patch was needed. No human onboarding
time or productivity benefit can be inferred.

The author setup, verification and replay took 4.512, 5.106 and 3.348
seconds. Reviewer times were 4.689, 4.823 and 3.805 seconds. The eight
extra checks took 20.726 seconds. These are elapsed times for this procedure,
including process startup. They measure no backend performance.

WSL lacked `ensurepip`. Both runs created environments without pip and
bootstrapped the same hash-checked pip 26.3.1 wheel locally. The two
[known release limits](BACKEND_AUTHOR_020.md) were reproduced as controls.
The softmax probe lacks an axis and the planner sets row-major layout before
assignment. The chosen package requires neither softmax nor another input
layout. No development build contributed to this result.

The v0 compiler plans symbolic probes. No measurement rows, numerical
scores, executable plugins, hardware access or transfers were exercised.
M4 through M6 retain their own physical, performance and adoption criteria.

## Reproduce the receipt

From a trusted checkout on Linux x86-64 with CPython 3.12 and ordinary
`venv` tooling, run the following in a shell that stops on error. Use
`PIP_NO_INDEX=1` and `PIP_FIND_LINKS` with a trusted wheel directory
for an offline install.

```bash
set -eu
work=$(mktemp -d)
cp integration/backend_author/verify.py integration/backend_author/requirements.txt "$work/"
cp docs/evidence/project-backend-020/backend.json docs/evidence/project-backend-020/receipt.json "$work/"
cd "$work"
python3.12 -I -m venv client
client/bin/python -I -m pip install --only-binary=:all: --require-hashes -r requirements.txt
client/bin/python -I -m pip check
client/bin/python -I verify.py backend.json > regenerated.json
cmp receipt.json regenerated.json
client/bin/python -I verify.py backend.json --check receipt.json
```

The expected result is `PASS - receipt reproduced`. The
[retained-data tests](../../tests/test_project_backend_review.py)
and [source regression](../../tests/test_backend_author_kit.py) check
the stored observations and detect changes to the report. A new
installation is required to make a new installed observation.
