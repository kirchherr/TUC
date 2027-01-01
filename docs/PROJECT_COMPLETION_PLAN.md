# Project completion review and delivery plan

Reviewed on 2026-11-12 against merged engineering baseline
`3324f72390c3e5711f1be519fa400dfe906df621` (RFC0342, PR #140).
The original [RFC0343](../rfcs/0343-acceptance-led-roadmap.md) has amendments
for [M1 and M2](../rfcs/0344-project-controlled-release-validation.md)
and [M3](../rfcs/0346-project-controlled-backend-validation.md) for 0.2.0.

On December 15, [PR #150](https://github.com/kirchherr/TUC/pull/150) merged
the candidate review as `d8f40b8`. The package source remains `9fb35ef`.
[PR #151](https://github.com/kirchherr/TUC/pull/151) completed M1 with the
[project-controlled reproduction](evidence/PROJECT_REPRODUCTION_9FB35EF.md).
No independent reproduction is claimed. On December 16,
[PR #152](https://github.com/kirchherr/TUC/pull/152) recorded the
[release procedure](release/README.md). [PR #153](https://github.com/kirchherr/TUC/pull/153)
merged the [host and image review](evidence/RELEASE_HOST_9FB35EF.md).
The [local rehearsal](release/review-rehearsal-153.json) checked the three
evidence merges and the two original distributions. The worker update
remains outside the release scope. [PR #156](https://github.com/kirchherr/TUC/pull/156)
recorded the release decision. [Publication and verification](release/release-notes.md#publication-and-verification)
completed M2 for the original distributions.

## Candidate history

Updated on 2026-11-13 with the normally merged #143 source `8044760`, its
[protected engineering dry-run and retained evidence](evidence/RESEARCH_CANDIDATE_8044760.md).
Security findings from the actual image prompted a refresh and a new candidate pin.

PR [#147](https://github.com/kirchherr/TUC/pull/147) brought the December 7
package fixes to `main`. The December 9 scan of `1ce21db` found 40 matches
with newly available fixes across ten glibc and util-linux packages.
[December 9 worker security review](evidence/RESEARCH_WORKER_SECURITY_20261209.md)

On December 11, PR #149 merged the refreshed worker as `9fb35ef`. The
protected 0.2.0 build passed from that source. Its verified archive,
image assessment, attestations and supplied-wheel rehearsal formed the
candidate review in #150.
[December 11 candidate evidence](evidence/RESEARCH_CANDIDATE_9FB35EF.md)

## What completion means

[TUC 0.2.0](https://pypi.org/project/tuc/0.2.0/) delivers the reviewed
**bounded CPU model research release**.

```text
model + explicit capabilities -> portable bundle -> exact request
    -> isolated CPU execution -> checked public output bits
```

It includes the existing Python APIs, reusable build sessions and installed
`tuc-model-app` single/batch interface. Existing static FP32, graph, shape,
request and cumulative budgets define its scope. C11/CUDA/mixed source planning
remains available; this runtime admits only the existing all-C11 Linux x86-64
boundary. The capability and planning contracts stay hardware-neutral.

M0 through M3 are complete for this release. M4 adds a separate
[physical comparison](evidence/CPU_ISA_0347.md) of one static program on
x86-64 and AArch64. Performance evidence and an accepted organizational
pilot remain separate milestones. The bounded release grants no
production source, plugin or general native backend admission.

## Review findings

This is a maintainer/AI-assisted review of the model CLI, backend declaration
decoder, session lifecycle, original-context validation, retained observations,
CI results and planning/governance documents. The reviewed source boundaries
preserve validation before execution, closed targets, cumulative budgets,
per-request identity and cleanup before result publication. No new blocking
runtime defect was identified in this scope.

| ID | Severity and finding at the baseline | Disposition |
| --- | --- | --- |
| R1 | P2: Roadmap entries describe merged RFC0341/0342 as candidates with validation still delegated to the PR; implementation status and independent acceptance are not separated. | Corrected with merge/source evidence and explicit open acceptance state. |
| R2 | P2: The priority list mixes maintenance, older completed increments and future research without an ordered release completion test. | Replaced by M0-M6, owners, dependencies and required exit artifacts. |
| R3 | P2: New CLI/session observations are retained in 14-day CI artifacts; the existing offline kit retains the older original numerical observation. Rebuilding that kit cannot recreate the actual new lifecycle observation. | Four actual baseline JSON files are retained byte-for-byte with artifact/source bindings and offline audits in the [evidence index](evidence/BOUNDED_MODEL_APPLICATION_3324F72.md). |
| R4 | P1 for release readiness: effective `main` rules enforce PR review, deletion and non-fast-forward protection, but omit `required_status_checks` and linear-history enforcement required by the documented branch policy. | Resolved. Owner-approved ruleset `17319611` enforces strict Actions-bound required checks, linear history, Squash/Rebase and Codeowner review, with no bypass actors. #143 merged normally; actual rule suite `5098619497` passed all five evaluations. |
| R5 | P2: The only listed codeowner is `@kirchherr`, also author of the recent PRs. The active rule requires one codeowner approval; technical self-comments did not satisfy it, and #139/#140 used separately authorized exceptions. | Resolved. The owner's selected Write-enabled Codeowner `mailactiveblue-blip` formally approved #143's exact final head. The ordinary Squash merge passed the active rules without bypass. Consumed exceptions confer no future permission. |
| R6 | P1 for candidate freeze: the attested engineering worker still uses the older Python/OS image; its actual scan has vendor-fixable package findings. BuildKit 0.30.0 also matches two published advisories. | The merged refresh uses BuildKit 0.35.0 and pins sixteen updated Bookworm packages in the research image. Both the merged-image and candidate scans record zero available package fixes. The freeze review includes the residual findings and the copy-only converter assessment. |

R4/R5 are verified through the ordinary #143 merge. The owner-approved tag,
alert and PyPI environment controls were also read back on 2026-11-13: required
reviewers, no self-review, no administrator bypass and unchanged deployment
filters. The separately approved historical publisher retirement was also
verified: its Actions state is `disabled_manually`, while CI and the candidate
workflow remain active. The M0 freeze review in #150 includes the R6 evidence
for the selected `9fb35ef` candidate. Consumed merge exceptions confer no future
permission.
The observed effective-rule endpoint was
`GET /repos/kirchherr/TUC/rules/branches/main`, backed by active ruleset
`17319611`. The verified controls now enforce the
[branch protection policy](BRANCH_PROTECTION.md).

## Evidence already available

- The [#143 dry-run evidence](evidence/RESEARCH_CANDIDATE_8044760.md) records the
  successful normal Codeowner path, two 7,771-test main/candidate suites,
  552 installed-model tests, actual retained core/session/CLI JSON, candidate
  checksums and eight fresh signature/SBOM checks. The CI and candidate wheels
  have distinct hashes. Image security findings supersede `8044760` for the
  freeze; current refresh code needs its own source/artifact validation.
- [PR #139](https://github.com/kirchherr/TUC/pull/139) merged reusable model
  application sessions; [PR #140](https://github.com/kirchherr/TUC/pull/140)
  merged the installed CLI. The latter's reviewed tree and PR test-merge tree
  equal the merged baseline tree.
- Both final #140 suites passed 7,768 tests with two skips, Ruff, strict Mypy
  for 169 source files and their subsequent proof gates:
  [branch regression](https://github.com/kirchherr/TUC/actions/runs/43258076800/job/131321624396),
  [PR regression](https://github.com/kirchherr/TUC/actions/runs/43258203553/job/131322068838).
- The [merged-source installed job](https://github.com/kirchherr/TUC/actions/runs/43265683372/job/131348478082)
  passed 552 selected tests, three CLI results, seven CLI rejection controls,
  the two-build session experiment and the unchanged numerical audit.
- The [baseline main regression](https://github.com/kirchherr/TUC/actions/runs/43265683017/job/131348475862)
  also passed 7,768 tests with two skips, Ruff, strict Mypy and all subsequent
  gates. All 33 baseline main checks completed: 31 successes, two expected
  skips, no failures. CI conclusions apply to that exact revision.
- Project-controlled replay and CI establish engineering reproducibility.
  No independent reproduction is available for this model path. The published
  Objective Delta v0.1.0 experiment and
  [its reproduction issue](https://github.com/kirchherr/TUC/issues/85) are a
  distinct scope; one experiment's result cannot silently close the other.

## Milestones

The ordering below governs the next work. TUC controls the M1 and M3
checks for 0.2.0. Independent reproduction and independent authorship
are separate optional results.

| ID | Outcome and owner | Required exit artifact | Current state |
| --- | --- | --- | --- |
| M0 | Freeze the candidate. Maintainer and owner. | Resolve blocking findings, verify controls and required checks, record scope and exact source, lock, package, image and verifier identities. | Reviewed in #150. Use the original build 48736079581. |
| M1 | Reproduce the candidate under project control. Maintainer and Codeowner. | Fresh core, session and CLI results, execution and host record, signed package identities and passing offline audits. | Completed in #151 at `abc9402` for the [original wheel](evidence/PROJECT_REPRODUCTION_9FB35EF.md). |
| M2 | Publish the accepted bounded research release. Release owner and eligible approver. | Protected exact-source release, wheel/sdist, checksums, SBOM and verified provenance. Release notes bind M1's result and state the supported boundary. | Completed. [Protected publication](https://github.com/kirchherr/TUC/actions/runs/50807286787) and [verification of the two PyPI downloads](release/0.2.0/publication.json) passed. |
| M3 | Validate the installed backend contract. Project author and maintainer. | New data-only package, design and effort record, negative cases, assignments and byte-identical reproduction on the unchanged release. | Completed in [#159](https://github.com/kirchherr/TUC/pull/159) at [`e5eeb0a`](https://github.com/kirchherr/TUC/commit/e5eeb0a7f5244ca427fbe6b68051c3d6582fa079). [Project evidence](evidence/PROJECT_BACKEND_020.md) met [RFC 0346](../rfcs/0346-project-controlled-backend-validation.md). |
| M4 | Add a distinct physical portability proof. Hardware operator and compiler/runtime reviewer. | One bounded neutral workload on another vendor or ISA, reviewed source/images/host boundary, correctness and transfer evidence with attributable observations. | Completed under [RFC 0347](../rfcs/0347-cpu-isa-comparison.md). The [two native CPU observations](evidence/CPU_ISA_0347.md) matched both references and the planned host copies. |
| M5 | Evaluate performance under a separate accepted protocol. Benchmark/review owners. | Planner overhead, native reference provenance, methodology, repeated measurements and interpretation accepted by the existing performance gates. | Next. Review the protocol before benchmarks. Performance claims remain gated. |
| M6 | Obtain scoped organizational adoption. Pilot organization, maintainer and applicable security reviewers. | Attributable acceptance for a declared real workload, support/compatibility and operational criteria, reviewed admission boundaries and documented integration effort/risk. | Open long-term goal; an organization and pilot workload have not been assigned. |

M5 preparation and M6 pilot design can proceed in parallel. M5 needs its
own RFC, hardware and source-bound execution authorization. The M4 approvals
covered only the recorded operations.
M6 uses the validated integration/portability results applicable to its pilot;
M5 is required for performance claims or pilot performance acceptance criteria.

## M0 controls to preserve

1. Resolve the review findings and keep the accepted numerical corpus, old
   receipts, goldens and proof-bound legacy CI intact. Keep actual current
   observations publicly replayable after CI artifact expiry.
2. Preserve the [current branch rules](BRANCH_PROTECTION.md), tag and
   environment controls. The 16 December 2026 change for one maintainer
   retained pull requests, technical review, strict `python`, `CodeQL` and
   `Dependency Review` checks, linear history and conversation resolution.
   The Codeowner approval recorded for #143 reflects the earlier policy.
   Publication still requires a separate release decision.
3. Review the open dependency/action/image update queue against current
   authoritative security information and compatibility requirements. Resolve
   applicable security findings and validate any lock/pin change separately.
   An available version update alone is not evidence of a vulnerability.
   R6 now has actual image/package and BuildKit advisory evidence. Validate the
   separate research-worker profile and active converter's current base,
   rescan the rebuilt image and assess remaining findings against the fixed
   execution/import/network boundaries. A base-only scan is insufficient.
4. Prepare the next package version and supported-platform statement, complete
   the existing protected release dry-run and verify checksums, SBOM and
   provenance. Verify actual publishing settings against
   [release governance](RELEASE_GOVERNANCE.md) and
   [release security](RELEASE_SECURITY.md).
   Version 0.2.0 and its bounded support statement are prepared in the latter.
   The protected `8044760` dry-run and fresh signature checks passed; it is
   superseded for freeze by R6. The candidate workflow keeps
   distribution builds and the isolated wheel check on a separate reviewed
   research-candidate hash lock. Historical workflow/lock/Dockerfile/SBOM
   materials and their proof remain unchanged. The old publisher has been
   disabled with owner approval. The reviewed replacement used the verified
   PyPI binding and the immutable [source tag](https://github.com/kirchherr/TUC/tree/v0.2.0).
5. Preserve the reviewed `9fb35ef` candidate and its single exact source
   and artifact identities for M1. Build input, lock, consumer or verifier
   changes require explicit review and applicable repeat validation. The
   candidate evidence preserves the original 0.2.0 build and rehearsal.

Evaluate additional input formats, operations, runtime targets and optimizations
under the milestone or RFC that specifies their hardware-independence tests.

## M1 project validation for 0.2.0

Use the [supplied-wheel procedure](SUPPLIED_CANDIDATE_OPERATOR.md) on a fresh
project runner with Linux x86-64, CPython 3.12 and local Docker. Check the
original protected archive and signed evidence, install the exact wheel and
locked dependencies outside the checkout, and exercise the three consumers.
The [earlier handoff](BOUNDED_MODEL_APPLICATION_HANDOFF.md) remains available
for the engineering baseline. It cannot replace this run.

Acceptance requires all of the following in one review:

- Exact source and original protected wheel identity, matching the reviewed
  consumer/verifier/build inputs and actual command/run origin.
- Core numerical audit: three fixed contexts, eighteen scalar comparisons,
  four original rejection controls and the original record digest.
- Session observation: two builds, four invocations, three successes,
  sequences `[1,2,1]`, terminal overflow cleanup and closed-session rejection.
- CLI observation: installed execution outside the checkout, batch sequences
  `[1,2]`, single sequence `1`, three successful requests, seven rejection
  controls and clean workspaces.
- The project run, commit, job, retained data and checksums. Review the
  runtime and filter observations and record outstanding host findings.
  Verify execution origin separately from the numerical audit. Keep
  `external_origin_verified` and `independent_operator_acceptance` false.

A future claim of independent reproduction requires a separately controlled
host, operator identity and attributable fresh observations. That claim
remains optional for 0.2.0. M4 through M6 keep their original criteria.

Record discrepancies as reproducible findings. A pass covers the named source,
environment and corpus. A changed release candidate needs explicit scope and
identity review; an old receipt is not automatically evidence for a new source.

## M3 project review

Use the [installed kit](../integration/backend_author/README.md) on a
new project package motivated by a named workload. Follow the
[author record](../integration/backend_author/AUTHOR.md) to track design,
effort, help, limitations and failed attempts. Preserve the exact input,
receipt, verifier revision and environment identities. Require the original
wheel and no changes to TUC core.

Check the API and CLI, both negative diagnostic classes, all operation
and layout decisions, actual row-major assignments and rejection controls.
A second fresh installation outside the checkout must reproduce the exact
receipt and reject changed files. Resolve discrepancies before accepting
the normal evidence PR. Its merge records the project decision.

Keep `independent_authorship_verified` false. A future independent result
requires evidence of separate control, original design, attributable
history and review. M3 does not establish hardware execution or adoption.

## Release and larger goal

M2 used the reviewed publisher and its verified PyPI Trusted Publisher
binding. The protected environment approval covered the accepted candidate
after M0 and M1. The [release notes](release/release-notes.md)
identify the project as the operator, disclose the lack of independent
validation and link the exact M1 evidence. They keep
broader source support, executable plugin admission, physical cross-vendor
portability and performance tied to their separate evidence requirements.

The [master plan](../TUC_MASTER_PLAN.md) succeeds when an outside hardware
organization can integrate with less effort and risk than maintaining its own
stack. M3 tests the technical integration contract. Outside onboarding
cost and organizational acceptance remain unmeasured by a project run.
M4 tested one physical portability case. M5 must evaluate performance
under its own protocol. M6 records an outside
organization's actual workload, supported interface/platform agreement,
operation/recovery expectations, relevant security/admission review and
integration effort compared with its stated alternative. Its acceptance closes
the organizational-use obligation for that scope; it cannot grant unrestricted
source/plugin/native execution or universal hardware claims.
