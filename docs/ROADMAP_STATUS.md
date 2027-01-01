# Roadmap Status

## Current delivery assessment

**M0 through M4 are complete.** [TUC 0.2.0](https://pypi.org/project/tuc/0.2.0/)
delivers the bounded CPU model path. M3 uses project validation of the
installed integration contract under [RFC 0346](../rfcs/0346-project-controlled-backend-validation.md).
The [measurement package review](evidence/PROJECT_BACKEND_020.md) passed
in two clean installations. The protected merge of
[#159](https://github.com/kirchherr/TUC/pull/159) recorded M3 acceptance.
Independent backend authorship remains unverified and optional.
For M4, both native CPU runs matched the fixed projection and ReLU.
The [review and offline replay](evidence/CPU_ISA_0347.md) cover one
program and vector. M5 requires a separate performance protocol.

Reviewed engineering baseline: `3324f72390c3e5711f1be519fa400dfe906df621`,
merged through PR #140. The bounded model-to-CPU path is implemented, including
sessions and the installed CLI. [PR #150](https://github.com/kirchherr/TUC/pull/150)
merged the candidate evidence on December 15. The [completion plan](PROJECT_COMPLETION_PLAN.md)
applies [RFC0343](../rfcs/0343-acceptance-led-roadmap.md) with the
[0.2.0 amendment](../rfcs/0344-project-controlled-release-validation.md).
Project validation closed M1 in [#151](https://github.com/kirchherr/TUC/pull/151).
Independent reproduction remains unverified and optional. The
[procedure review](https://github.com/kirchherr/TUC/pull/152) merged on
December 16. [PR #153](https://github.com/kirchherr/TUC/pull/153) merged the
[host and image assessment](evidence/RELEASE_HOST_9FB35EF.md). The
[local rehearsal](release/review-rehearsal-153.json) verified the evidence
merges and package identities. After [#154](https://github.com/kirchherr/TUC/pull/154)
merged, [both transfer jobs](https://github.com/kirchherr/TUC/actions/runs/50071408123)
passed on protected `main`. The two files matched the original packages
byte for byte. The [publisher dry run](https://github.com/kirchherr/TUC/actions/runs/50260684585)
passed on protected main after [#155](https://github.com/kirchherr/TUC/pull/155).
The [owner decision](release/tuc-0.2.0-accepted.json) in
[#156](https://github.com/kirchherr/TUC/pull/156) covers the original
wheel and source distribution within the assessed CPU model scope.
The [publisher](https://github.com/kirchherr/TUC/actions/runs/50807286787)
ran on `2d75ca0` after the [final dry run](https://github.com/kirchherr/TUC/actions/runs/50806908118).
Both PyPI downloads matched the build at [v0.2.0](https://github.com/kirchherr/TUC/tree/v0.2.0)
byte for byte. The project verified the build and publication signatures
and tested the downloaded wheel in a fresh Linux environment.

### Candidate history

Update 2026-11-13: [#143's normally merged `8044760` dry-run](evidence/RESEARCH_CANDIDATE_8044760.md)
passed all 35 checks (33 success, two expected skips), built/attested 0.2.0 and
passed eight fresh signature/SBOM checks. Effective protections and the normal
Codeowner path are verified; the old publisher was disabled with owner
approval. The actual image review found available security corrections, so a
worker/build-tool refresh and new candidate pin are required before freeze.

December 9 update. The worker from merged main `1ce21db` passed the package
and isolation checks for the December 7 update. A fresh scan found 40 matches
with new Debian fixes across ten glibc and util-linux packages. This led to
review of the regenerated image and a protected candidate build.
[December 9 worker security review](evidence/RESEARCH_WORKER_SECURITY_20261209.md)

December 11 update. #149 merged the security refresh. The protected 0.2.0
candidate from `9fb35ef` passed its build, actual image scan, eight
attestation checks and the supplied-wheel Linux rehearsal. The exact
identities and original observations are available for the freeze review.
[Candidate evidence](evidence/RESEARCH_CANDIDATE_9FB35EF.md)

### Current milestones

| Milestone | Status |
| --- | --- |
| M0 candidate freeze | Reviewed in #150. Source `9fb35ef`, protected build 48736079581. |
| M1 project validation | Completed in #151 with the [Linux run and offline audits](evidence/PROJECT_REPRODUCTION_9FB35EF.md). |
| M2: accepted research release | Completed. [Release notes and verification commands](release/release-notes.md) · [Publication record](release/0.2.0/publication.json). |
| M3 project backend validation | Completed in #159. The [project review](evidence/PROJECT_BACKEND_020.md) reproduced both assignments on the unchanged wheel. |
| M4 distinct physical vendor or ISA | Completed under [RFC 0347](../rfcs/0347-cpu-isa-comparison.md). [x86-64 and AArch64 evidence](evidence/CPU_ISA_0347.md) covers exact bytes and logical copies on the two CPUs. |
| M5: performance | Next. Review the baseline, methodology, overhead and interpretation criteria before measurements. |
| M6: organizational pilot | Open long-term adoption goal; requires a real outside workload and attributable acceptance of declared integration/operation criteria. |

Both #140 full suites passed 7,768 tests and two skips. The merged installed
job passed 552 selected tests, three CLI requests, seven CLI controls and the
session lifecycle experiment. [Actual merged-source JSON observations](evidence/BOUNDED_MODEL_APPLICATION_3324F72.md)
are retained with source/wheel/artifact bindings and the unchanged numerical
auditor. These are project-controlled observations, not independent adoption.

## Implementation and evidence record

- [Portable model application CLI](BOUNDED_MODEL_APPLICATION_CLI.md), RFC0342,
  connects bounded data-only backend declarations to portable model bundles,
  exact requests and explicit single/batch CPU execution. Whole-batch admission
  precedes one reused build; cleanup precedes result publication. Installed
  validation passed in [PR #140](https://github.com/kirchherr/TUC/pull/140) and
  on merged main3324f72; independent acceptance remains open.

- [Reusable model application sessions](BOUNDED_MODEL_APPLICATION_SESSION.md),
  RFC0341, add lazy build reuse at the existing explicit C11 boundary for fixed
  portable model/bundle contexts. Every request is validated; cumulative
  budgets, concurrency rejection and terminal failure cleanup are enforced.
  [PR #139](https://github.com/kirchherr/TUC/pull/139) merged this API; the retained
  merged-source lifecycle observation passed. Independent acceptance remains open.

- [Bounded model application acceptance handoff](BOUNDED_MODEL_APPLICATION_HANDOFF.md)
  records the RFC0339/0340 merge through PR #136, both full 7,589-test
  validations and exact-head installed CPU observation. A standard-library/Git
  builder packages five committed source files plus generated metadata as an
  eight-member deterministic offline audit ZIP, including LICENSE and NOTICE.
  The read-only native workflow builds, extracts, checks and replays the
  kit before retaining it with a checksum. This closes distribution readiness;
  independent organizational reproduction is still a separate open acceptance.

- [Explicit Bounded Model Application Runtime](BOUNDED_MODEL_APPLICATION_RUNTIME.md),
  RFC 0340, adds exact-frame calls to the existing isolated C11 handle and an
  explicit original-context model adapter. Validation precedes build/run and
  resources close on failure. [Installed Linux evidence](https://github.com/kirchherr/TUC/actions/runs/38277950014/job/114907922282)
  passed at `59ad813`: three successful model calls, 18 bit-exact scalar
  comparisons by a separate standard-library auditor, four rejection controls
  and clean workspaces. The original receipt is retained and audited locally.
  Independent organizational reproduction remains open.

- [Bounded Model Application Protocol Bridge](BOUNDED_MODEL_APPLICATION.md),
  RFC 0339, connects validated model bundle/request data to the existing C11
  program and binary input frame. Checked responses produce canonical receipts
  binding original context and exact public output bits. CUDA/mixed plans,
  replay, failed responses and receipt tampering reject. The bridge is inert;
  its synthetic integration report makes no observed execution claim.

- [Portable Bounded Model Artifact Requests](BOUNDED_MODEL_ARTIFACT_REQUEST.md),
  RFC 0338, bind concrete variable inputs and fixed FP32 parameter bits to
  the exact portable model bundle. Requests enforce canonical encoding, exact
  tensor positions, 2 MiB and 65,536-element limits, and original-context
  validation. A closed consumer report covers CPU, CUDA and mixed plans;
  no persistence, compiler or runtime authority is introduced.

- [Portable Bounded Model Artifact Bundles](BOUNDED_MODEL_ARTIFACT_BUNDLE.md),
  RFC 0337, package the RFC 0336 result in a canonical JSON envelope capped at
  4 MiB. The envelope binds the model, capability set, FP32 parameter bits,
  public tensor positions, decision report and five inert artifact files.
  Independent inspection rejects malformed, duplicate-key, non-canonical,
  oversized or digest-drifted data; full validation recomputes the envelope
  from the original model and capabilities. No persistence or execution
  authority is introduced.

- [Capability-Planned Bounded Model Artifacts](BOUNDED_MODEL_ARTIFACTS.md), RFC
  0336, now bind existing fixed-parameter models to capability-selected
  C11/CUDA source artifacts, parameter and variable-input tensor positions,
  public outputs, and a deterministic model-compilation digest. The boundary is
  data-only and opens no native compiler, runtime, plugin, device, filesystem,
  network, subprocess, or generated-code execution surface.

- [Bounded Model Session Audit](BOUNDED_MODEL_SESSION_AUDIT.md), RFC 0335,
  commits the previously private audit as a Python-standard-library verifier.
  It recomputes three model digests, all 21 request digests and all 42 scalar
  values from the immutable 8,508-byte receipt without TUC, NumPy or native
  execution. The closed report and negative tests strengthen external
  reviewability while independent organizational reproduction remains open.

- [Python CPU model sessions](BOUNDED_CPU_MODEL_SESSION.md), RFC 0334, add an inert
  factory and lazy shared build for at most sixteen separately validated calls.
  Results retain existing model/program/request identities. Lifecycle and cumulative
  budgets are tested. [Installed CI](https://github.com/kirchherr/TUC/actions/runs/36570752112)
  passed at `f4dbcc9`: 239 tests, four sessions, 21 successful calls, 42 comparisons
  and 17 stable-context checks. Original evidence and independent NumPy audit are
  retained. [PR #131](https://github.com/kirchherr/TUC/pull/131) merged into
  `main` at `71a0d76` on 2026-09-29 after 55 successful checks and one expected
  skip; 7,383 tests passed and two skipped.

- [Reusable CPU models](BOUNDED_CPU_MODEL.md), RFC 0333, combines a bounded graph
  and fixed parameters in inspectable data-only JSON. Remaining inputs run through
  the existing single/batch CPU path without overrides. Parameter identities are
  separate from program identities.
  [Installed CI](https://github.com/kirchherr/TUC/actions/runs/35886433476) passed
  at `8e1484a`: 758 tests, seven packs, thirteen single runs, six two-request
  batches, 110 output comparisons, eight malformed-input and two arithmetic
  controls. Original evidence is retained and independently reconstructed.
  [PR #130](https://github.com/kirchherr/TUC/pull/130) merged into `main` at `a85e99a`
  on 2026-09-29; complete CI was still running when the merge was observed.

- [Bounded CPU Scaling](BOUNDED_CPU_SCALING.md), RFC 0332, supports a compact
  right `[1]` factor or right `[N]` feature vector for `[M,N]`. Scaled attention
  and affine calibration before classification compose through the source/CPU
  path and shared-input batches. Existing program identities and arithmetic
  contracts remain stable.
  [Installed/static/sanitizer CI](https://github.com/kirchherr/TUC/actions/runs/35826990657)
  passed at `d09d325`: 1,383 tests, six conversions, twelve single runs and one
  three-request batch, 82 output comparisons and twelve probability-row checks.
  Each native build passed 118 rejections and 677 unchanged-output checks.
  Original evidence is retained. [PR #129](https://github.com/kirchherr/TUC/pull/129)
  merged into `main` at `02e541a` after 51 successful checks and one expected skip.

- [Bounded CPU Softmax](BOUNDED_CPU_SOFTMAX.md), RFC 0331, adds rank-two,
  axis-one FP32 normalization to the native CPU path, including affine classifiers
  and small unscaled attention calculations. Existing graphs keep their program
  identities. The numerical contract checks shifts, exponentials, ordered sums
  and quotients; conformance uses explicit tolerances.
  [Installed/static/sanitizer CI](https://github.com/kirchherr/TUC/actions/runs/35694760750)
  passed at `a69b5fb`: 1,153 tests, six conversions, twelve single runs and one
  three-request batch, 106 numerical comparisons, 22 probability-row checks,
  eight source/JSON and four numeric rejections. Each native build passed 108
  rejections and 544 unchanged-output checks. Original observations are retained;
  [PR #128](https://github.com/kirchherr/TUC/pull/128) merged into `main` at
  `7501cb7` after 49 successful checks and one expected skip. The full suite
  passed 6,981 tests with two skips.

- [Bounded CPU Batch Applications](BOUNDED_CPU_BATCH.md), RFC 0330, adds a
  `run-batch` command with shared input tensors and up to sixteen ordered
  requests. Every expanded input and aggregate budget is checked before one
  build; results publish only after successful runs and cleanup. Native framing,
  arithmetic and fresh-container isolation remain unchanged.
  [Installed CI](https://github.com/kirchherr/TUC/actions/runs/35609641378) passed
  at `c82d48d`: 642 tests, seven batches, 21 results, 96 bitwise FP32 comparisons,
  six malformed-input controls and two later numeric rejections. Original
  observations are retained. [PR #127](https://github.com/kirchherr/TUC/pull/127)
  merged into `main` at `305ec88` after 47 successful checks and one expected skip;
  the complete test suite passed 6,762 tests with two skips.

- [Bounded CPU Gating](BOUNDED_CPU_GATING.md), RFC 0329, adds exact-shape
  rank-one/two FP32 products through source/JSON/IR and checked native CPU.
  ReLU-gated MLPs fit within the existing operation limit. Scalar operands,
  broadcasting and promotion remain unsupported.
  [Installed CI](https://github.com/kirchherr/TUC/actions/runs/35589963541) passed
  at `ce70446`: 251 tests, six conversions, twelve CPU calls, 56 scalar checks,
  ten source and three numeric rejections. Static and ASan/UBSan builds each
  passed 115 native boundary rejections and 459 unchanged-output checks.
  Original observations are retained; final CI and owner review remain required.

- [Bounded CPU Linear](BOUNDED_CPU_LINEAR.md), RFC 0328, carries an explicit
  right-transposed Matmul interpretation through source/JSON/IR to checked C11.
  Applications can supply `[N,K]` weights directly for affine and MLP graphs.
  Existing Add/Bias/ReLU/Sum composition and resource limits remain.
  [Installed CI](https://github.com/kirchherr/TUC/actions/runs/35569935472) passed
  at `b0085167`: 241 tests, six source conversions, twelve CPU calls, 60 scalar
  checks, ten source rejections and two numeric rejections. Static and ASan/UBSan
  builds each passed 116 native boundary rejections. Original observations are
  retained; owner review and final-revision CI remain required.

- [Bounded CPU Add/Bias](BOUNDED_CPU_ADD_BIAS.md), RFC 0327, implements
  hardware-neutral tensor addition with identical rank-one/two shapes or a
  right-hand row bias. The source/JSON/IR/native CPU path supports affine,
  residual and small MLP graphs; other broadcasts and native targets reject.
  [Installed CI](https://github.com/kirchherr/TUC/actions/runs/35349477030)
  passed at `f27e2c8`: 215 tests, eight source conversions, sixteen CPU calls,
  86 scalar checks, eight syntax/signature and two numeric rejections. Static
  and ASan/UBSan builds each passed 112 native boundary rejections. Original
  observations are retained; owner review and final-revision checks remain required.

- [Bounded Source-to-CPU Bridge](BOUNDED_CPU_SOURCE.md), RFC 0326, adds an
  explicit installed converter from supported source and a tensor signature to
  validated graph JSON. The fixed OCI parser runs outside the host process;
  the existing CPU CLI executes the graph. Independent installed conformance
  covers six source programs, twelve calls and malformed/malicious inputs.
  [Installed native CI](https://github.com/kirchherr/TUC/actions/runs/35346924415)
  passed at `1da2276`: 573 tests, six conversions, twelve CPU calls, 56 scalar
  checks and ten rejections. Final revision CI and owner review remain required;
  general default-source admission, original proof records and GPU scope are unchanged.

- [Bounded CPU JSON CLI](BOUNDED_CPU_JSON_CLI.md), RFC 0325, adds installed
  inspect/run commands over existing Source Intent graph data and versioned
  tensor inputs. Strict byte/structure/numeric limits and no-follow regular-file
  reads precede the existing CPU runtime. An independent installed consumer
  covers six branching/fanin/shape programs. Acceptance requires observed native
  CI and owner review; general source ingestion and CUDA admission are unchanged.

- [Bounded CPU Application](BOUNDED_CPU_APPLICATION.md), RFC 0324, adds explicit
  installed build/run APIs for caller-defined supported CPU graphs and input
  values. Inert preparation and bounded binary framing remain separate from
  native execution. The fixed local Docker operator owns immutable image handles,
  bounded pipes and cleanup; the integration checks two graphs, varying data,
  numeric rejection and a sanitizer parser corpus. Native acceptance requires
  the workflow's actual observations for the reviewed revision and owner review.
  This CPU application surface does not extend CUDA or general plugin admission.

- [Bounded C11 Graph Entrypoint](BOUNDED_C11_ENTRYPOINT.md), RFC 0323, adds a
  reusable source-only C ABI for complete bounded CPU graphs. Descriptor/range
  validation and checked FP32 intermediates precede output publication; returned
  errors preserve output bytes under the documented caller obligations. The
  installed client jointly links two graphs, with independent references and
  static/sanitized rejection controls. Acceptance requires observed CI and owner
  review; general native admission and CUDA execution are unchanged.

- [Installed Source Intent C11 Conformance](INSTALLED_SOURCE_C11_CONFORMANCE.md),
  RFC 0322, adds a fixed application execution test through the public compiler
  in an isolated installed wheel. Three input corpora, two replays, static and
  sanitizer builds, thirteen compiled faults and invalid-argument controls bind
  actual numerical checks to source and public I/O. Acceptance requires the
  workflow's observed receipt for the reviewed revision and owner review.
  No CUDA, remote-host execution or general native admission is introduced.

- [Public Bounded Source Intent Compiler](BOUNDED_SOURCE_COMPILER.md), RFC 0321,
  joins the existing frontend adapter, capability-based compiler and bounded DAG
  lowerer through one explicit installed API. Strict preflight, required terminal
  returns and complete result revalidation protect the narrower contract. A
  separate wheel consumer uses a new branching graph and three capability sets.
  Generated artifacts remain inert; the prior physical DAG evidence and normal
  runtime admission remain unchanged.

- [Bounded Native Fan-In](BOUNDED_NATIVE_FANIN.md), RFCs 0317/0318, defines
  a fixed two-producer Matmul join with six placements and identical HAC-IR.
  Metadata readiness requires both produced operands in the join's space.
  Pure tests cover source/plan drift, each missing producer/copy, swapped or raw
  operands, early joins and missing publication. The fixed numerical corpus
  has 265 oracle rounding witnesses and six first-case wrong-code witnesses.
  Nine bounded candidate fixtures remain unchanged and contain no observations.
  After separate approval and security review, RFC 0318 passed C11 and six
  same-image physical profiles on 2026-09-17. The matrix totals 2178 scalar
  checks, 1590 rounding witnesses, 132 CPU calls and 132 GPU calls. All 179 fault
  controls plus two invalid selectors reject; C11 ASan/UBSan and 16032 native
  contract-field bitflip rejections pass. Thirty-seven new bounded evidence
  files include `tests/golden/proofs/native_fanin_comparison.json`. This is the
  earlier accepted native experiment, with sequential producers, unchanged
  candidate/core/older evidence and no general admission or performance claim.

- [Bounded Native Fanout](BOUNDED_NATIVE_FANOUT.md), RFC 0316, passed C11 and
  three same-image physical matrix profiles on 2026-09-17. All profiles preserve
  the branched source/HAC-IR and require both outputs. Mixed gccc completes
  eleven projection downloads for twenty-two CPU consumer calls. Each profile
  passes 726 scalar checks; the matrix totals 2178 checks. All 84 negative
  controls reject, including missing second publication and clobbered shared
  contents. C11 ASan/UBSan and 8736 native schedule-field bitflip rejections
  pass. Accepted comparison: `tests/golden/proofs/native_fanout_comparison.json`,
  with twenty-one bounded metadata-only evidence files. Core defaults and prior
  evidence remain unchanged. Native fan-in under a separate source/numerical
  contract is now completed in RFC 0318. Performance and independent reproduction
  remain open.

- [Bounded Native Placement Matrix](BOUNDED_NATIVE_PLACEMENTS.md) passed all eight
  CPU/GPU placements of one fixed graph in one physical sm86 image on 2026-09-17.
  Existing typed overrides select placement while HAC-IR and arithmetic remain
  identical. The matrix completes 2904 scalar checks, 132 CPU calls, 132 GPU
  calls and 220 copies (110704 logical bytes). All 144 C11/matrix negative
  controls reject; C11 ASan/UBSan and 19840 native contract bitflip rejections
  pass. Accepted comparison: `tests/golden/proofs/native_placements_comparison.json`,
  with twenty-seven bounded metadata-only evidence files. RFC 0315. Core code,
  defaults, prior records and normal native admission remain unchanged. Next:
  native fanout and immutable copy reuse, now completed in RFC 0316.
  Performance and independent reproduction remain open.

- [Bounded Mixed Native Residency](BOUNDED_MIXED_NATIVE_RESIDENCY.md) passed
  all-C11 and physical GPU -> CPU -> GPU execution on 2026-09-15. An opt-in core
  planner now schedules external bindings, immutable resident copies, compute
  assignments and terminal publication. The mixed path completes 22 GPU calls,
  11 CPU calls, 33 uploads (18964 bytes), 22 downloads (8712 bytes) and 363 scalar
  checks. Six malformed schedules reject before calls/allocation; a missing
  projection download rejects before its CPU consumer. All fourteen CPU and
  fifteen mixed controls pass, as do C11 ASan/UBSan and the full core typecheck.
  Accepted comparison: `tests/golden/proofs/mixed_native_comparison.json`, with
  two records, two preflights, a sanitizer observation and twenty-nine rejections.
  RFC 0314. Prior records and default runtime admission remain unchanged.
  RFC 0315 now extends this to all eight placements under the same contract.

- [Bounded Native I/O Plan](BOUNDED_NATIVE_IO_PLAN.md) passed native C11 and
  physical sm86 CUDA on 2026-09-15. Both targets pass 363 scalar checks and
  twenty negative controls. C11 completes 33 zero-copy host bindings and passes
  ASan/UBSan; CUDA completes 22 uploads (11704 bytes) and 11 downloads (1452
  bytes). Skipped output completion fails despite all three kernels running.
  Twelve compute/I/O table faults reject before generated calls or copies.
  Accepted comparison: `tests/golden/proofs/native_io_comparison.json`, with
  two records, two preflights, one sanitizer observation and forty rejections.
  RFC 0313 separates address space from physical RAM technology and leaves
  latency/energy unknown. External I/O is planned by the bounded operator, not
  yet by the core partition planner. Next: shared boundary-residency planning
  toward bounded mixed native placement. General native admission stays closed.

- [Bounded Plan-to-Native Bridge](BOUNDED_PLAN_NATIVE_BRIDGE.md) passed native
  C11 and physical CUDA on 2026-09-15. The existing core compiler's assignments
  now derive the static native opcode/operand table. Both targets share HAC-IR,
  use distinct intermediate-buffer bindings, and pass 363 scalar checks and
  twelve negative controls each. Five schedule faults reject with zero generated
  calls. C11 ASan/UBSan passed. Accepted comparison:
  `tests/golden/proofs/plan_native_comparison.json`, two bound records, two
  preflights, one sanitizer observation and twenty-four rejections. RFC 0312.
  Normal-runtime registration is unchanged; external I/O copies remain explicit
  operator responsibilities outside core transfer accounting in RFC 0312;
  RFC 0313 adds the separately bound boundary plan above. PR #108 has integrated
  the original #101 through #107 commits into `main`.

- [Bounded Composed Chain](BOUNDED_COMPOSED_CHAIN.md) passed native C11 and
  physical sm86 CUDA execution on 2026-09-14: source-derived Matmul -> ReLU ->
  reduction, 33 generated calls and 363 scalar checks per target. All ten
  cases plus replay satisfy the exact nonlinear reference budget and the
  declared separate FP32 order. Seven controls were rejected, including
  bypassed/late ReLU and unwritten activation values. C11 passed ASan/UBSan.
  Accepted comparison: `tests/golden/proofs/composed_chain_comparison.json`,
  two records, two preflights, a sanitizer observation and fourteen rejected
  observations. Decision: RFC 0311. Existing prototype HAC-IR execution is
  separately regression-tested; the native operator is not core-plan-driven.

- [Bounded FMA Variant](REDUCTION_FMA_VARIANT.md) passed paired native C11
  and physical sm86 CUDA execution on 2026-09-14: 726 scalar checks and 61
  differing output pairs per target, all within unchanged RFC 0309 intervals.
  A distinct FMA execution policy preserves the old no-FMA contract rather
  than reinterpreting it. Both policies match their own ordered reference;
  both replay correctly. Six negative controls were rejected, including
  silent fallback; C11 passed ASan/UBSan and CUDA passed kernel-specific
  FFMA/no-FFMA SASS checks. Accepted comparison:
  `tests/golden/proofs/reduction_fma_comparison.json`, with two target records
  and twelve rejection observations. Decision: RFC 0310. This demonstrates
  bounded numerical implementation freedom, not general runtime admission.

- [Bounded FP32 Reduction Contract](REDUCTION_FP32_CONTRACT.md) passed native
  C11 and physical sm86 CUDA execution on 2026-09-14. Ten non-exact input cases
  plus replay produced 363 output checks and 298 rounding witnesses per
  target; all satisfy a predeclared gamma13 absolute-error budget against an
  exact rational reference. All five negative controls were rejected,
  including a finite over-budget output and infinity. C11 passed ASan/UBSan.
  Accepted comparison: `tests/golden/proofs/reduction_fp32_comparison.json`,
  two bound child records and ten negative observations. Decision: RFC 0309.
  This is numerical-contract agreement, not bitwise equivalence or arbitrary
  FP32 support. The generated code and previous proof records are unchanged.

- [Bounded Reduction Shapes](BOUNDED_REDUCTION_SHAPES.md) passed native C11
  and physical sm86 CUDA execution on 2026-09-14 for A[33,7], B[7,5], y[33].
  Fresh lowering covers six projection blocks and two reduction blocks;
  both targets passed twenty vectors plus replay (42 generated calls) and
  three wrong-code rejections. C11 also passed ASan/UBSan. Missing last-row
  computation and a one-block CUDA launch are rejected through poisoned
  logical outputs. Accepted aggregate:
  `tests/golden/proofs/reduction_shape_equivalence.json`, with two bound
  child records and two coverage rejection observations. Decision: RFC 0308.
  This broadens fixed-shape coverage, not dynamic shapes or native admission.

- [Reduction Input Portfolio](REDUCTION_INPUT_PORTFOLIO.md) passed native C11
  and physical sm86 CUDA execution on 2026-09-10: twenty fixed vectors plus a
  baseline replay, 42 generated calls per target, unchanged generated code,
  exact reference agreement and four wrong-code rejections. C11 also passed
  ASan/UBSan. The frozen-output control passes the old baseline but fails the
  next vector on both targets. Accepted evidence:
  `tests/golden/proofs/reduction_portfolio_equivalence.json`, with two bound
  child records and two recorded frozen-output rejections. Decision: RFC 0307.
  This broadens input coverage, not shape coverage, general native admission,
  arbitrary-FP32 correctness, performance or independent reproduction.

- [Bounded Reduction CUDA Proof](BOUNDED_REDUCTION_CUDA_PROOF.md) extends the
  second source case to actual physical sm86 execution. On 2026-09-10 the
  zero-call preflight, two generated kernel calls, exact reference agreement
  and three wrong-code rejections passed. The validated C11 and CUDA children
  share the same Source Intent, input vector and rank-changing output.
  Accepted evidence: `tests/golden/proofs/bounded_reduction_cuda_record.json`
  and `tests/golden/proofs/bounded_reduction_target_equivalence.json`.
  Decision: RFC 0306. This is same-maintainer fixed-vector evidence, not a
  general CUDA backend, GPU sanitizer result or performance claim.

- [Bounded Reduction C11 Proof](BOUNDED_REDUCTION_C11_PROOF.md) implements the
  next source-program dimension: the existing inert Matmul-plus-axis-1-Sum
  source becomes typed Source Intent and deterministic C11 with a rank-changing
  output. The dedicated native procedure checks an independent reference,
  ASan/UBSan execution and three actually compiled wrong-code variants. All
  passed in the dedicated native CI run on 2026-09-09; the accepted observation
  is `tests/golden/proofs/bounded_reduction_c11_observation.json`.
  Decision: `rfcs/0305-bounded-reduction-c11-proof.md`. RFC 0306 adds the
  second compiler target; independent reproduction remains open.

- [Bounded Source-To-Target Execution Proof](BOUNDED_SOURCE_TO_TARGET_EXECUTION_PROOF.md)
  now binds the accepted isolated OCI intake of one fixed, inert Triton-shaped
  module to the accepted CUDA/SASS and static C11 observations through the
  exact same canonical Source Intent digest. The closed aggregate validates
  both child reports and all current frontend provenance while keeping source
  execution, normal-runtime admission, raw values, generated code, commands,
  paths, and hardware identifiers outside public evidence. Schema:
  `schemas/bounded_source_to_target_execution_proof.v0.schema.json`; accepted
  evidence:
  `tests/golden/proofs/bounded_source_to_target_execution_proof.json`;
  decision: `rfcs/0304-bounded-source-to-target-execution-proof.md`. This is
  one same-maintainer research case, not a general parser, arbitrary-program,
  production, performance, universal-hardware, or independent proof.

- [Bounded Compiler Target Equivalence Proof](BOUNDED_COMPILER_TARGET_EQUIVALENCE_PROOF.md)
  now binds the exact RFC 0302 Source Intent and workload to two materially
  different compiler targets. The accepted CUDA path produced two AOT `sm_86`
  SASS kernels and ran on a physical GPU; the new non-CUDA path produced two
  C11 functions and ran as a static `x86_64` ELF in a hardened `scratch`
  container with no device access. Both passed separately implemented
  reference checks. The closed aggregate at
  `tests/golden/proofs/bounded_compiler_target_equivalence_proof.json` requires
  equal Source Intent and workload provenance and validates both child reports.
  Its C11 evidence is
  `tests/golden/proofs/bounded_compiler_emitted_c11_observation_report.json`;
  schemas are
  `schemas/bounded_compiler_emitted_c11_observation_report.v0.schema.json` and
  `schemas/bounded_compiler_target_equivalence_proof.v0.schema.json`; decision:
  `rfcs/0303-bounded-compiler-target-equivalence-proof.md`. This strengthens
  hardware-interface feasibility but is not a universal hardware, cross-ISA,
  cross-vendor, performance, production, or independent reproduction proof.

- [Bounded Compiler-Emitted GPU Proof](BOUNDED_COMPILER_EMITTED_GPU_PROOF.md)
  now connects one already admitted float32 Matmul-plus-ReLU Source Intent
  payload to deterministic reviewed CUDA emission and an accepted physical
  `sm_86` observation. Fresh emission must match the checked-in plan and two
  kernel definitions byte for byte; the separate harness contains no kernel
  definitions. The digest-pinned, SASS-only, PTX/JIT-free, single-device,
  networkless, non-root and resource-bounded run launched exactly two kernels,
  allocated 256 bytes, and matched an independent CPU reference. Its closed
  schema is
  `schemas/bounded_compiler_emitted_gpu_observation_report.v0.schema.json`, its
  accepted evidence is
  `tests/golden/proofs/bounded_compiler_emitted_gpu_observation_report.json`,
  and its decision is `rfcs/0302-bounded-compiler-emitted-gpu-proof.md`. The
  normal executor remains unchanged; arbitrary programs, a general CUDA
  backend, cross-vendor execution, native performance, production admission,
  and independent reproduction remain blocked.

- [Bounded Cross-Architecture GPU Proof](BOUNDED_CROSS_ARCHITECTURE_GPU_PROOF.md)
  now binds the same fixed Objective Delta workload to accepted physical
  `sm_70` and `sm_86` observations. The second profile is statically
  allowlisted, separately SASS-compiled, PTX/JIT-free, single-device,
  compute-only, networkless, non-root, resource-bounded, and schema-validated.
  Its accepted observation is
  `tests/golden/proofs/bounded_gpu_sm86_observation_report.json`; the aggregate
  is `tests/golden/proofs/bounded_cross_architecture_gpu_proof.json`, and the
  decision is `rfcs/0301-bounded-cross-architecture-gpu-proof.md`. Both reports
  bind one workload-manifest digest and passed the same CPU oracle. The
  aggregate records two architectures but only one vendor, same-maintainer
  ownership, and absent independent reproduction. It does not admit native TUC
  execution or support cross-vendor, arbitrary-program, performance, or
  universal-hardware claims.

- [Bounded GPU Observation Proof](BOUNDED_GPU_OBSERVATION_PROOF.md) now provides
  the first concrete, separate path from Objective Delta's fixed neutral
  workload to a physical NVIDIA `sm_70` device. The implementation uses two
  reviewed SASS-only kernels, an independent fixed CPU check, digest-pinned
  CUDA images, a single-device compute-only container, no network or repository
  mount, a read-only root filesystem, non-root execution, dropped capabilities,
  seccomp, bounded resources, sanitized output, and explicit driver/display
  operator acknowledgements. Its closed schema is
  `schemas/bounded_gpu_observation_report.v0.schema.json` and its decision is
  `rfcs/0300-bounded-gpu-observation-proof.md`. The normal executor and the
  existing Device Access and Native Backend gates remain unchanged. The first
  checked-in physical `PASS` observation is now recorded at
  `tests/golden/proofs/bounded_gpu_observation_report.json`: exactly two fixed
  kernels executed on one `sm_70` device and matched the CPU reference after a
  no-kernel preflight and explicit operator acknowledgements. Independent
  reproduction remains absent; no native-performance, general-backend, or
  portable-hardware claim is made.

- [Runtime Materialized Heterogeneous Storage](RUNTIME_MATERIALIZED_HETEROGENEOUS_STORAGE.md)
  now binds the canonical mixed-domain storage plan to a bounded opt-in trusted
  simulator arena. Eight produced, layout-staging, and transfer-target
  lifetimes execute through five private slots; blocked 3x3 values retain
  explicit 2x2 padding, and three second generations begin only after their
  predecessors are released. Both terminal outputs pass Reference Correctness
  and Backend Equivalence, with Materialized Layout Conversion and Materialized
  Transfer reconstructed as bound evidence. Its closed schema is
  `schemas/runtime_materialized_heterogeneous_storage_report.v0.schema.json`,
  its deterministic golden is
  `tests/golden/runtime_materialized_heterogeneous_storage/current_report.json`,
  and the accepted decision is
  `rfcs/0299-runtime-materialized-heterogeneous-storage.md`. The domains remain
  simulator labels; native allocation, physical residency, and performance are
  not claimed.

- [Runtime Heterogeneous Storage Plan](RUNTIME_HETEROGENEOUS_STORAGE_PLAN.md)
  now models produced buffers, layout-conversion staging, and transfer-target
  staging on one deterministic event timeline. The odd 3x3 proof records 2x2
  blocked padding, inclusive copy-boundary lifetimes, per-domain physical peaks,
  and three role-isolated reused slots. Its closed schema is
  `schemas/runtime_heterogeneous_storage_plan_report.v0.schema.json`, its
  deterministic golden is
  `tests/golden/runtime_heterogeneous_storage_plan/current_report.json`, and
  the accepted decision is `rfcs/0298-runtime-heterogeneous-storage-plan.md`.
  It allocates nothing, executes no backend, and makes no residency or
  performance claim.

- [Runtime Materialized Allocation](RUNTIME_MATERIALIZED_ALLOCATION.md) now
  turns the complete canonical memory-planning chain into a bounded opt-in
  persistent NumPy slot arena. The accepted proof preallocates three slots,
  writes four produced tensors, releases each value at its proven final use,
  and reuses `slot_001` for `left_tmp -> right_tmp` without serializing storage
  identity or values. The closed report binds planning, execution, output
  metadata, and Reference Correctness through
  `schemas/runtime_materialized_allocation_report.v0.schema.json`; its golden is
  `tests/golden/runtime_materialized_allocation/current_report.json` and its
  decision is `rfcs/0297-runtime-materialized-allocation.md`. Native allocators,
  device placement, kernel output buffers, and performance remain non-claims.

- [Runtime Materialized Transfer](RUNTIME_MATERIALIZED_TRANSFER.md) now turns
  the accepted systolic `device_sram -> host_ram` edge into a real opt-in
  trusted simulator buffer copy. The complete transfer and conversion plan is
  preflighted before kernels run; the target-ready value is copied into
  distinct read-only storage, checked for exact semantics and non-aliasing, and
  bound to Materialized Layout Conversion plus Backend Equivalence. Its closed
  schema is `schemas/runtime_materialized_transfer_report.v0.schema.json`, its
  deterministic golden is
  `tests/golden/runtime_materialized_transfer/current_report.json`, and the
  decision is `rfcs/0296-runtime-materialized-transfer.md`. Domain names remain
  simulator labels; physical residency, native transfer, and performance are
  not claimed.

- [Runtime Materialized Layout Conversion](RUNTIME_MATERIALIZED_LAYOUT_CONVERSION.md)
  now provides a separate opt-in trusted simulator execution path for the mixed
  `systolic-sim -> vector-sim` proof. It preflights all conversion edges before
  kernels run, materializes a padded `2 x 2` blocked buffer, converts it to
  read-only row-major storage, verifies exact logical values, and binds the
  result to passing Backend Equivalence. Its closed schema is
  `schemas/runtime_materialized_layout_conversion_report.v0.schema.json`, its
  deterministic golden is
  `tests/golden/runtime_materialized_layout_conversion/current_report.json`,
  and the decision is `rfcs/0295-runtime-materialized-layout-conversion.md`.
  Planned `float32` bytes and internal `float64` buffer bytes are reported
  separately. Legacy `execute_graph()` traces and their
  `conversion_not_materialized_as_runtime_step` claim remain unchanged.

- [Objective Delta Reduced-Dependency Audit Path](OBJECTIVE_DELTA_AUDIT_PATH.md)
  now reimplements the fixed external contract in one isolated Python
  standard-library script without importing TUC or NumPy. A public fixed-value
  conformance vector, closed report schema, deterministic golden, strict JSON
  bounds, and tamper tests make the placement, `blocked -> row_major`
  conversion, and `2 x 2` result directly auditable. This is same-project
  implementation-diversity evidence, not independent organizational
  reproduction. Decision:
  `rfcs/0294-objective-delta-reduced-dependency-audit-path.md`.

- [Plain-Language Glossary](GLOSSARY.md) and the README's concrete Objective
  Delta walkthrough now define the current `2 x 2` simulator experiment before
  introducing research terminology. They explicitly separate data-only kit
  safety from executable wheel trust, state that attestations prove provenance
  rather than benign behavior, recommend disposable reproduction environments,
  and explain why generic cloud-VM replay is expected but is not real-hardware
  portability evidence.

- [Independent Reproduction Outreach](INDEPENDENT_REPRODUCTION_OUTREACH.md)
  now turns Objective Delta's pending external-evidence requirement into a
  bounded fourteen-day recruitment and review protocol. It provides canonical
  public messages, prioritized compiler and research channels, independence
  disclosures, privacy limits, and PASS/FAIL evidence handling around
  [GitHub issue #85](https://github.com/kirchherr/TUC/issues/85). Its success
  metric is one qualified external reproduction; traffic, clones, stars, and
  reactions remain diagnostic only.

- [Objective Delta Reproduction Kit](OBJECTIVE_DELTA_REPRODUCTION_KIT.md) now
  packages the fixed installed portable-compute experiment as a deterministic
  data-only ZIP with a closed digest-bound manifest. The installed
  `tuc-reproduce-portable-compute` command validates the archive without
  extraction, reruns trusted heterogeneous execution, and requires the
  observed report to match expected evidence byte for byte. The release
  workflow builds, replays, attests, checksums and uploads the kit and receipt.
  Independent organizational reproduction remains explicitly unclaimed.
  Decision: `rfcs/0293-objective-delta-reproduction-kit.md`.

- [Objective Delta Installed Portable Compute](OBJECTIVE_DELTA_INSTALLED_PORTABLE_COMPUTE.md)
  now proves one bounded Source Intent through two external data-only backend
  packages, no-fallback heterogeneous planning, fixed trusted simulator
  projection, explicit layout conversion, controlled execution, independent
  reference correctness, and backend equivalence from a built TUC wheel. The
  standalone consumer and installed CLI must reproduce one closed digest-only
  report outside the source tree. Decision:
  `rfcs/0292-objective-delta-installed-portable-compute.md`. External code,
  native artifacts, devices, arbitrary source and tensors, and performance
  claims remain blocked.

- [Objective Gamma External Integration](OBJECTIVE_GAMMA_EXTERNAL_INTEGRATION.md)
  now proves the Backend Integration Package v0 through a built TUC wheel, a
  stable public `tuc.integration` API, the installed `tuc-backend-verify` CLI,
  and a standalone consumer copied outside the source tree. The standard CI-
  and release-required test suite strips import-path overrides, uses isolated
  Python, rejects any source-tree import, and requires API and CLI output to
  match one golden report byte for byte. Decision:
  `rfcs/0291-objective-gamma-external-integration.md`. Executable plugins,
  native code, devices, and performance claims remain blocked.

- [Source Intent Elementwise Semantics](SOURCE_INTENT_ELEMENTWISE_SEMANTICS.md)
  now preserves the fixed Triton research slice's value semantics from exact
  `tl.where` syntax through Source Intent `elementwise_kind`, Metadata and
  ComputeGraph `kernel`, trusted execution, and independent references. ReLU
  and exact identity forms are structurally recognized; every other `where`
  form fails closed. A negative-valued execution test prevents identity from
  satisfying the ReLU proof. Decision:
  `rfcs/0287-source-intent-elementwise-semantics.md`.

- [Triton Research Backend Package Portfolio](TRITON_RESEARCH_BACKEND_PACKAGE_PORTFOLIO.md)
  now provides the strongest joined live proof at
  `examples/triton_research_backend_package_portfolio.py`: bounded realistic
  Triton-like module text reaches Source Intent, HAC-IR, the exact external
  two-package plan, trusted heterogeneous execution, public-output closure,
  independent reference correctness, and backend equivalence without fallback.
  Its schema is
  `schemas/triton_research_backend_package_portfolio_report.v0.schema.json`,
  golden evidence is
  `tests/golden/frontend/triton_research_backend_package_portfolio_report.json`,
  and the decision is recorded in
  `rfcs/0286-triton-research-backend-package-portfolio.md`. Imports, decorators,
  JIT, package code, plugins, native artifacts, devices, and production source
  admission remain blocked.

- [Source Intent Backend Package Portfolio](SOURCE_INTENT_BACKEND_PACKAGE_PORTFOLIO.md)
  now joins the neutral frontend and external backend-author paths in one live
  no-fallback execution proof at
  `examples/source_intent_backend_package_portfolio.py`. Its fail-closed schema
  is `schemas/source_intent_backend_package_portfolio_report.v0.schema.json`,
  deterministic golden evidence is
  `tests/golden/frontend/source_intent_backend_package_portfolio_report.json`,
  and the decision is recorded in
  `rfcs/0285-source-intent-backend-package-portfolio.md`. The path preserves
  `external-systolic -> external-vector`, projects to
  `systolic-sim -> vector-sim`, retains `blocked -> row_major`, resolves the
  Source Intent public return, and requires reference correctness plus backend
  equivalence while source text, package code, plugins, native artifacts, and
  physical devices remain blocked.

- [Source Intent Mixed Runtime Public Proof Bundle](SOURCE_INTENT_MIXED_RUNTIME_PUBLIC_PROOF_BUNDLE.md)
  now provides the practical Source Intent to mixed-runtime proof at
  `examples/source_intent_mixed_runtime_public_proof_bundle.py`, with schema
  `schemas/source_intent_mixed_runtime_public_proof_bundle_report.v0.schema.json`
  and golden evidence at
  `tests/golden/frontend/source_intent_mixed_runtime_public_proof_bundle.json`,
  binding Source Intent plain data through `systolic-sim + vector-sim`, Runtime
  Public Output Bundle, Reference Correctness, and Backend Equivalence as one
  digest-only review artifact. Canonical doc path:
  `docs/SOURCE_INTENT_MIXED_RUNTIME_PUBLIC_PROOF_BUNDLE.md`.

This file tracks concrete progress against the roadmap. It is deliberately
shorter and more operational than `ROADMAP.md`.

## Strategic Priority

TUC is now led by [TUC Master Plan](../TUC_MASTER_PLAN.md). The project identity
is **The Universal Compute**: a proof that compute intent can flow through a
hardware-independent interface into capability-driven runtime planning.

## Completed

### Phase 0: Project Foundation

- Open-source repository structure.
- Docker development environment.
- Governance, contribution, security, issue, PR, and RFC scaffolding.
- Initial Python package under `src/tuc`.
- Prototype backend capability model.
- Linear algebra simulator backend.
- Rule-based runtime partitioning.
- Unit tests and Phase 0 vertical-slice example.
- Initial commit pushed to GitHub.
- Strategic master plan promoted as the top-level project guide.
- [External Review Triage 2026-06-22](EXTERNAL_REVIEW_TRIAGE_2026_06_22.md)
  records which external review suggestions are adopted now, adopted later, or
  rejected to avoid diluting the research claim.
- [Research Onboarding Slice](RESEARCH_ONBOARDING_SLICE.md) provides a short
  first-run path from the Universal Compute claim to Objective Alpha executable
  evidence.
- [Research Onboarding Evidence](RESEARCH_ONBOARDING_EVIDENCE.md) emits the
  first-run proof path as schema-versioned review evidence with blocked claims
  and blocked execution surfaces.
- [Minimal TUC Walkthrough](MINIMAL_TUC_WALKTHROUGH.md) gives reviewers the
  shortest current path through compute intent, trusted runtime execution,
  runtime evidence, replay verification, backend equivalence, and evidence
  gates without expanding the README.
- [Proof Of Backend Equivalence](PROOF_OF_BACKEND_EQUIVALENCE.md) promotes
  backend equivalence to an explicit proof type with required evidence, current
  artifacts, non-claims, and a secure review checklist.
- Proof Of Backend Equivalence now has a canonical entrypoint at
  `examples/proof_of_backend_equivalence.py`, schema at
  `schemas/proof_of_backend_equivalence_report.v0.schema.json`, and
  deterministic golden evidence at
  `tests/golden/proofs/proof_of_backend_equivalence.json`, binding the mixed
  `reference-cpu` versus `systolic-sim + vector-sim` equivalence report by
  digest without serializing tensor values or claiming native execution.
- [Runtime Transfer Evidence](RUNTIME_TRANSFER_EVIDENCE.md) records the current
  planned `device_sram -> host_ram` transfer from the systolic simulator proof
  as data-only evidence, with schema at
  `schemas/runtime_transfer_evidence_report.v0.schema.json`, example
  `examples/runtime_transfer_evidence.py`, and deterministic golden evidence at
  `tests/golden/runtime_transfer_evidence/current_report.json`. Transfer cost
  fields are deterministic planning estimates, not hardware measurements or
  native performance evidence.
- [Runtime Transfer Trace Index](RUNTIME_TRANSFER_TRACE_INDEX.md) binds that
  planned backend-equivalence transfer to concrete producer and consumer
  Runtime Execution Trace steps, with schema at
  `schemas/runtime_transfer_trace_index_report.v0.schema.json`, example
  `examples/runtime_transfer_trace_index.py`, and deterministic golden evidence
  at `tests/golden/runtime_transfer_trace_index/current_report.json`. The
  index is required by Runtime Evidence Matrix and Runtime Evidence Gate for
  the systolic backend-equivalence proof slice while preserving the
  `transfer_not_materialized_as_runtime_step` boundary and keeping residency,
  handles, raw values, and native performance claims blocked.
- [RFC 0212: Runtime Layout Conversion Evidence](../rfcs/0212-runtime-layout-conversion-evidence.md)
  defines the next optional data-only proof boundary for explicit planned layout
  transitions before any native converter, allocation handle, or real residency
  claim is accepted.
- Runtime Layout Conversion Evidence v0 records the current planned
  `blocked -> row_major` transition from the mixed backend-equivalence plan as
  data-only evidence at
  `schemas/runtime_layout_conversion_evidence_report.v0.schema.json`, with
  deterministic golden evidence at
  `tests/golden/runtime_layout_conversion_evidence/current_report.json`.
- Runtime Evidence Matrix now requires Runtime Layout Conversion Evidence as
  `runtime_layout_conversion_evidence_mixed` gate evidence for the mixed
  backend-equivalence graph.
- [Runtime Layout Conversion Gate Readiness](RUNTIME_LAYOUT_CONVERSION_GATE_READINESS.md)
  records the exact promotion prerequisites for making layout-conversion
  evidence gate-required, with schema at
  `schemas/runtime_layout_conversion_gate_readiness_report.v0.schema.json` and
  deterministic blocked golden evidence at
  `tests/golden/runtime_layout_conversion_gate_readiness/current_report.json`.
- Runtime Layout Conversion Evidence now has a second independent
  `runtime_layout_conversion_reduction_slice` proof fixture with deterministic
  golden evidence at
  `tests/golden/runtime_layout_conversion_evidence/second_slice_report.json`,
  clearing the Readiness blocker for `second_independent_layout_conversion_slice`.
- Runtime Layout Conversion Gate Readiness now verifies the exact Matrix graph,
  artifact kind, and `runtime_layout_conversion_evidence_mixed` artifact ID for
  the target evidence, clearing the `gate_exact_artifact_binding` blocker
  before gate enforcement was activated.
- [Runtime Layout Conversion Digest Binding](RUNTIME_LAYOUT_CONVERSION_DIGEST_BINDING.md)
  now binds Runtime Layout Conversion Evidence to Runtime HS-IR Plan Alignment
  and Runtime Tensor Store Evidence with schema at
  `schemas/runtime_layout_conversion_digest_binding_report.v0.schema.json` and
  deterministic golden evidence at
  `tests/golden/runtime_layout_conversion_digest_binding/current_report.json`,
  clearing the `hs_ir_and_tensor_store_digest_binding` readiness blocker.
- Runtime Layout Conversion Gate Readiness is now `ready` with all seven checks
  passed, and `runtime_layout_conversion_evidence` is now Runtime Evidence
  Gate-required for the mixed backend-equivalence graph.
- [Runtime Layout Conversion Gate Promotion Policy](RUNTIME_LAYOUT_CONVERSION_GATE_PROMOTION_POLICY.md)
  records the graph-scoped promotion candidate with schema at
  `schemas/runtime_layout_conversion_gate_promotion_policy_report.v0.schema.json`,
  deterministic golden evidence at
  `tests/golden/runtime_layout_conversion_gate_promotion_policy/current_report.json`,
  `promotion_ready: true`, and
  `enforcement_status: enforced_by_runtime_evidence_gate`.
- Runtime Evidence Gate now enforces Layout Conversion Evidence for
  `runtime_mixed_backend_equivalence`, binding the report to Mixed Backend
  Equivalence, Mixed Planning Explanation, HS-IR Plan Alignment,
  Mixed Tensor Store Evidence, Digest Binding, and Promotion Policy metadata.
- [Runtime Transfer Trace Replay Verifier](RUNTIME_TRANSFER_TRACE_REPLAY_VERIFIER.md)
  replay-checks serialized Transfer Evidence and Trace Index reports by metadata
  digest, with schema at
  `schemas/runtime_transfer_trace_replay_verifier_report.v0.schema.json`, example
  `examples/runtime_transfer_trace_replay_verifier.py`, and deterministic
  golden evidence at
  `tests/golden/runtime_transfer_trace_replay_verifier/current_report.json`.
- [Runtime Backend Equivalence Transfer Binding](RUNTIME_BACKEND_EQUIVALENCE_TRANSFER_BINDING.md)
  binds systolic Runtime Backend Equivalence to verified transfer trace replay
  by metadata digest, with schema at
  `schemas/runtime_backend_equivalence_transfer_binding_report.v0.schema.json`, example
  `examples/runtime_backend_equivalence_transfer_binding.py`, and deterministic
  golden evidence at
  `tests/golden/runtime_backend_equivalence_transfer_binding/current_report.json`.
- Runtime Evidence Matrix and Runtime Evidence Gate now require both
  `runtime_transfer_trace_replay_verifier_systolic` and
  `runtime_backend_equivalence_transfer_binding_systolic` for
  `runtime_backend_equivalence`, closing the graph-scoped chain from systolic
  terminal-output equivalence to transfer-boundary replay evidence.
- [Runtime Layout Conversion Trace Index](RUNTIME_LAYOUT_CONVERSION_TRACE_INDEX.md)
  now binds the mixed slice's planned `blocked -> row_major` conversion to
  producer and consumer Runtime Execution Trace step indexes, with schema at
  `schemas/runtime_layout_conversion_trace_index_report.v0.schema.json`, example
  `examples/runtime_layout_conversion_trace_index.py`, and deterministic golden
  evidence at
  `tests/golden/runtime_layout_conversion_trace_index/current_report.json`.
- Runtime Evidence Matrix and Runtime Evidence Gate now require
  `runtime_layout_conversion_trace_index_mixed` for
  `runtime_mixed_backend_equivalence`, binding the trace index to the same graph,
  partition-plan digest, layout-conversion evidence digest, conversion count,
  mixed candidate trace-step count, and exact Matrix artifact ID.
- Runtime Layout Conversion Trace Replay Verifier v0 replay-checks serialized
  Layout Conversion Evidence and Trace Index reports by metadata digest, with
  schema at
  `schemas/runtime_layout_conversion_trace_replay_verifier_report.v0.schema.json`,
  example `examples/runtime_layout_conversion_trace_replay_verifier.py`, and
  deterministic golden evidence at
  `tests/golden/runtime_layout_conversion_trace_replay_verifier/current_report.json`.
- [Runtime Backend Equivalence Layout Binding](RUNTIME_BACKEND_EQUIVALENCE_LAYOUT_BINDING.md)
  binds mixed Runtime Backend Equivalence to verified layout trace replay by
  metadata digest, with schema at
  `schemas/runtime_backend_equivalence_layout_binding_report.v0.schema.json`,
  example `examples/runtime_backend_equivalence_layout_binding.py`, and
  deterministic golden evidence at
  `tests/golden/runtime_backend_equivalence_layout_binding/current_report.json`.
- Runtime Evidence Matrix and Runtime Evidence Gate now require both
  `runtime_layout_conversion_trace_replay_verifier_mixed` and
  `runtime_backend_equivalence_layout_binding_mixed` for
  `runtime_mixed_backend_equivalence`, closing the graph-scoped chain from
  mixed terminal-output equivalence to layout-transition replay evidence.
- [Objective Alpha Public Proof Bundle](OBJECTIVE_ALPHA_PUBLIC_PROOF_BUNDLE.md)
  binds proof execution, runtime evidence matrix, runtime evidence gate, Proof
  Of Backend Equivalence, Runtime Execution Output Closure, transfer-boundary
  trace index, replay, and binding, layout-transition trace index, replay, and
  binding, allocation reconciliation, Runtime Memory Planning Gate, onboarding
  evidence, Source-To-Intent Research Proof Bundle, and Kernel Ingress Evidence
  Gate as one digest-only review artifact, with explicit `entry_count` and
  `entry_capacity` metadata showing the current 16-entry public proof surface is
  full and requires a deliberate capacity decision for future additions.
- [Objective Alpha Public Proof Bundle Gate](OBJECTIVE_ALPHA_PUBLIC_PROOF_BUNDLE_GATE.md) emits `examples/objective_alpha_public_proof_bundle_gate.py` with schema `schemas/objective_alpha_public_proof_bundle_gate_report.v0.schema.json`, proving the public bundle keeps fixed evidence IDs, fixed entry points, fixed artifact kinds, direct transfer/layout trace-index public entries, direct Source-To-Intent/Kernel Ingress public entries, fixed public entry capacity, digest-only policy, and blocked non-claims; canonical doc path: `docs/OBJECTIVE_ALPHA_PUBLIC_PROOF_BUNDLE_GATE.md`.
- [Objective Alpha Evidence Extension Policy](OBJECTIVE_ALPHA_EVIDENCE_EXTENSION_POLICY.md) emits `examples/objective_alpha_evidence_extension_policy.py` with schema `schemas/objective_alpha_evidence_extension_policy_report.v0.schema.json` and golden `tests/golden/proofs/objective_alpha_evidence_extension_policy.json`, proving the current 16-entry public bundle remains the stable first review entrypoint and future public evidence growth requires a deliberate RFC, separate public evidence catalog, or successor objective; canonical doc path: `docs/OBJECTIVE_ALPHA_EVIDENCE_EXTENSION_POLICY.md`.
- [Objective Alpha Public Evidence Catalog](OBJECTIVE_ALPHA_PUBLIC_EVIDENCE_CATALOG.md) emits `examples/objective_alpha_public_evidence_catalog.py` with schema `schemas/objective_alpha_public_evidence_catalog_report.v0.schema.json` and golden `tests/golden/proofs/objective_alpha_public_evidence_catalog.json`, binding the Extension Policy as the initial digest-only governance entry, Runtime Backend Equivalence Portfolio as the first digest-only `runtime_proof` entry, Source Intent mixed-runtime proof evidence, and First Real Triton Kernel Path evidence as digest-only `frontend_runtime_proof` entries while keeping the growth surface RFC-bound outside the fixed 16-entry Public Proof Bundle; canonical doc path: `docs/OBJECTIVE_ALPHA_PUBLIC_EVIDENCE_CATALOG.md`.
- [Objective Alpha Public Evidence Catalog Admission Gate](OBJECTIVE_ALPHA_PUBLIC_EVIDENCE_CATALOG_ADMISSION_GATE.md) emits `examples/objective_alpha_public_evidence_catalog_admission_gate.py` with schema `schemas/objective_alpha_public_evidence_catalog_admission_gate_report.v0.schema.json` and golden `tests/golden/proofs/objective_alpha_public_evidence_catalog_admission_gate.json`, machine-checking the catalog's append-only, RFC-bound, digest-only, source-free admission rules, binding the first runtime-proof, all frontend-runtime-proof catalog entries, and the claim-boundary entry, and preserving blocked claims and execution surfaces; canonical doc path: `docs/OBJECTIVE_ALPHA_PUBLIC_EVIDENCE_CATALOG_ADMISSION_GATE.md`.
- [Objective Alpha Catalog Acyclicity Gate](OBJECTIVE_ALPHA_CATALOG_ACYCLICITY_GATE.md) emits `examples/objective_alpha_catalog_acyclicity_gate.py` with schema `schemas/objective_alpha_catalog_acyclicity_gate_report.v0.schema.json` and golden `tests/golden/proofs/objective_alpha_catalog_acyclicity_gate.json`, scanning fixed catalog-entry evidence artifacts by digest and verifying they do not bind downstream catalog, catalog-admission, Objective Alpha research-claim, Objective Alpha research-claim-gate, or Research Scope claim-gate surfaces; canonical doc path: `docs/OBJECTIVE_ALPHA_CATALOG_ACYCLICITY_GATE.md`; RFC: `rfcs/0276-objective-alpha-catalog-acyclicity-gate.md`.
- [Objective Alpha Research Claim](OBJECTIVE_ALPHA_RESEARCH_CLAIM.md) emits `examples/objective_alpha_research_claim.py` with schema `schemas/objective_alpha_research_claim_report.v0.schema.json` and golden `tests/golden/proofs/objective_alpha_research_claim.json`, binding the public proof bundle, bundle gate, extension policy, public evidence catalog, catalog admission gate, and Source Intent mixed-runtime proof as one digest-only current research-claim snapshot while reporting 16 fixed bundle entries plus 9 catalog entries as 25 public evidence entries and keeping native performance, vendor replacement, broad source parsing, arbitrary third-party backend execution, device access, generated artifact execution, and production Triton integration blocked; canonical doc path: `docs/OBJECTIVE_ALPHA_RESEARCH_CLAIM.md`.
- [Objective Alpha Research Claim Gate](OBJECTIVE_ALPHA_RESEARCH_CLAIM_GATE.md) emits `examples/objective_alpha_research_claim_gate.py` with schema `schemas/objective_alpha_research_claim_gate_report.v0.schema.json` and golden `tests/golden/proofs/objective_alpha_research_claim_gate.json`, binding the Objective Alpha Research Claim digest, metadata digest, evidence IDs, public proof counts, supported claims, blocked claims, and required invariants into a CI-facing PASS/FAIL surface while preserving digest-only, source-free public evidence; canonical doc path: `docs/OBJECTIVE_ALPHA_RESEARCH_CLAIM_GATE.md`; RFC: `rfcs/0256-objective-alpha-research-claim-gate.md`.
- Objective Alpha Public Evidence Catalog Entry Admission Pattern now derives the catalog's expected evidence IDs, entry points, artifact kinds, extension tiers, digest source labels, and raw-output policies from typed data-only specs governed by `rfcs/0236-objective-alpha-catalog-entry-admission-pattern.md`, reducing review drift for future catalog additions without adding execution, plugin, path-resolution, device, source-ingress, or native-performance surfaces.
- Objective Alpha Public Evidence Catalog now includes `source_to_intent_research_kernel_ingress_proof_bundle` as a `frontend_runtime_proof` catalog entry, binding the Source-To-Intent Kernel Ingress Proof Bundle by SHA-256 metadata digest while keeping the fixed Public Proof Bundle unchanged and preserving source-free, digest-only public evidence.
- Objective Alpha Public Evidence Catalog now includes `source_intent_mixed_runtime_public_proof_bundle` as a second `frontend_runtime_proof` catalog entry, binding the Source Intent Mixed Runtime Public Proof Bundle by SHA-256 metadata digest while keeping Source Intent payload bodies, raw tensor values, runtime handles, device IDs, host paths, commands, generated code, backend artifacts, and native-performance claims out of public catalog evidence.
- Objective Alpha Public Evidence Catalog now includes `source_to_intent_research_capability_claim_gate` as the first `claim_boundary` catalog entry, binding the CI-facing Capability Claim Gate by SHA-256 metadata digest while keeping the fixed Public Proof Bundle unchanged and preserving source-free, digest-only public evidence.
- Objective Alpha Public Evidence Catalog now includes `first_real_triton_kernel_path` as a `frontend_runtime_proof` catalog entry, binding the compact First Real Triton Kernel Path proof by SHA-256 metadata digest while keeping arbitrary source ingestion, production parser readiness, native backend execution, and Triton JIT execution blocked.
- Objective Alpha Public Evidence Catalog now includes `real_triton_first_slice_evidence_portfolio` as a `frontend_runtime_proof` catalog entry, binding the catalog-safe first Real Triton slice portfolio by SHA-256 metadata digest while preserving the fail-closed source-ingestion boundary and avoiding a dependency cycle through Objective Alpha claim gates.
- Objective Alpha Public Evidence Catalog Extension-Tier Coverage now emits `catalog_required_extension_tiers`, `catalog_missing_extension_tiers`, and `catalog_extension_tier_coverage_status`, and the admission gate requires complete coverage for `governance`, `runtime_proof`, `frontend_runtime_proof`, and `claim_boundary` with no new source, execution, path-resolution, device, plugin, or native-performance surface.
- [Triton Integration Readiness](TRITON_INTEGRATION_READINESS.md) now turns the next Real Triton Integration milestone into data-only review evidence at `examples/triton_integration_readiness.py`, with schema at `schemas/triton_integration_readiness_report.v0.schema.json`, deterministic golden evidence at `tests/golden/frontend/triton_integration_readiness_report.json`, current `integration_status: not_ready`, and direct Triton source ingestion plus `@triton.jit` execution still blocked.
- [Source-To-Intent Next Syntax Slice](SOURCE_TO_INTENT_NEXT_SYNTAX_SLICE.md) now satisfies the broader parser RFC, semantic mapping corpus, Source Intent golden, and semantic mapping fuzz/property prerequisites for Triton Integration Readiness through `examples/source_to_intent_next_syntax_slice.py`, schema `schemas/source_to_intent_next_syntax_report.v0.schema.json`, report golden `tests/golden/frontend/source_to_intent_next_syntax_report.json`, and Source Intent golden `tests/golden/frontend/source_to_intent_next_syntax_source_intent.json`, while direct source ingestion and `@triton.jit` execution remain blocked.
- [External Frontend Package Conformance](EXTERNAL_FRONTEND_PACKAGE_CONFORMANCE.md) now satisfies the final Triton Integration Readiness prerequisite through `examples/external_frontend_package_conformance.py`, schema `schemas/external_frontend_package_conformance_report.v0.schema.json`, and golden `tests/golden/frontend/external_frontend_package_conformance_report.json`, proving package manifests and digest-only Source Intent fixtures can be reviewed without package import, plugin discovery, source ingestion, or JIT execution.
- [Real Triton Integration Admission Gate](REAL_TRITON_INTEGRATION_ADMISSION_GATE.md) now binds Triton Integration Readiness, External Frontend Package Conformance, and [Real Triton Integration Threat Model](REAL_TRITON_INTEGRATION_THREAT_MODEL.md) evidence by digest through `examples/real_triton_integration_admission_gate.py`, schema `schemas/real_triton_integration_admission_gate_report.v0.schema.json`, and golden `tests/golden/frontend/real_triton_integration_admission_gate_report.json`, canonical doc paths `docs/REAL_TRITON_INTEGRATION_ADMISSION_GATE.md` and `docs/REAL_TRITON_INTEGRATION_THREAT_MODEL.md`, while `admitted: false` keeps source ingestion, package import, plugin discovery, JIT, device access, generated artifact execution, and native backend execution blocked until dedicated surface gates exist.
- [Source Ingestion Quarantine Gate](SOURCE_INGESTION_QUARANTINE_GATE.md) is now the first dedicated Real Triton Integration surface gate through `examples/source_ingestion_quarantine_gate.py`, schema `schemas/source_ingestion_quarantine_gate_report.v0.schema.json`, golden `tests/golden/frontend/source_ingestion_quarantine_gate_report.json`, and canonical doc path `docs/SOURCE_INGESTION_QUARANTINE_GATE.md`, binding admission, parser-gate, preflight, and threat-model evidence by digest while source-to-ComputeGraph, source-to-HAC-IR, source-to-runtime-plan, import, function-object inspection, JIT, raw source serialization, and generated artifact execution remain blocked.
- [Package Import Sandbox Gate](PACKAGE_IMPORT_SANDBOX_GATE.md) is now the next dedicated Real Triton Integration surface gate through `examples/package_import_sandbox_gate.py`, schema `schemas/package_import_sandbox_gate_report.v0.schema.json`, golden `tests/golden/frontend/package_import_sandbox_gate_report.json`, and canonical doc path `docs/PACKAGE_IMPORT_SANDBOX_GATE.md`, binding admission, external frontend conformance, source-ingestion quarantine, and sandbox-model evidence by digest while frontend package import, Python import, package code execution, entrypoint discovery, network, filesystem, environment, subprocess, dynamic-library, plugin discovery, and Source Intent from import remain blocked.
- [Plugin Discovery Allowlist Gate](PLUGIN_DISCOVERY_ALLOWLIST_GATE.md) is now the third dedicated Real Triton Integration surface gate through `examples/plugin_discovery_allowlist_gate.py`, schema `schemas/plugin_discovery_allowlist_gate_report.v0.schema.json`, golden `tests/golden/frontend/plugin_discovery_allowlist_gate_report.json`, and canonical doc path `docs/PLUGIN_DISCOVERY_ALLOWLIST_GATE.md`, binding admission, external frontend conformance, package-import sandbox, and allowlist-model evidence by digest while plugin discovery, entrypoint discovery, registry scans, filesystem scans, frontend package import, Python import, plugin code execution, network, subprocess, dynamic-library, device access, and capability claims from code remain blocked.
- [Triton JIT Execution Sandbox Gate](TRITON_JIT_EXECUTION_SANDBOX_GATE.md) is now the fourth dedicated Real Triton Integration surface gate through `examples/triton_jit_execution_sandbox_gate.py`, schema `schemas/triton_jit_execution_sandbox_gate_report.v0.schema.json`, golden `tests/golden/frontend/triton_jit_execution_sandbox_gate_report.json`, and canonical doc path `docs/TRITON_JIT_EXECUTION_SANDBOX_GATE.md`, binding admission, source-ingestion quarantine, package-import sandbox, plugin-discovery allowlist, and sandbox-model evidence by digest while Triton JIT execution, kernel launch, generated artifact execution, device access, kernel-cache access, backend binary emission, frontend package import, Python import, plugin discovery, network, subprocess, and dynamic-library surfaces remain blocked.
- [Device Access Sandbox Gate](DEVICE_ACCESS_SANDBOX_GATE.md) is now the fifth dedicated Real Triton Integration surface gate through `examples/device_access_sandbox_gate.py`, schema `schemas/device_access_sandbox_gate_report.v0.schema.json`, golden `tests/golden/frontend/device_access_sandbox_gate_report.json`, and canonical doc path `docs/DEVICE_ACCESS_SANDBOX_GATE.md`, binding admission, Triton-JIT sandbox, and device sandbox-model evidence by digest while device discovery, enumeration, driver calls, device handles, device memory allocation, memory mapping, direct memory access, kernel launch, generated artifact execution, subprocess, and dynamic-library surfaces remain blocked.
- [Generated Artifact Quarantine Gate](GENERATED_ARTIFACT_QUARANTINE_GATE.md) is now the sixth dedicated Real Triton Integration surface gate through `examples/generated_artifact_quarantine_gate.py`, schema `schemas/generated_artifact_quarantine_gate_report.v0.schema.json`, golden `tests/golden/frontend/generated_artifact_quarantine_gate_report.json`, and canonical doc path `docs/GENERATED_ARTIFACT_QUARANTINE_GATE.md`, binding admission, Triton-JIT sandbox, device-access sandbox, and quarantine-model evidence by digest while artifact emission, artifact writes, artifact loading, executable permissions, artifact-cache access, backend binary emission, generated artifact execution, device access, kernel launch, subprocess, and dynamic-library surfaces remain blocked.
- [Native Backend Execution Security Gate](NATIVE_BACKEND_EXECUTION_SECURITY_GATE.md) is now the seventh dedicated Real Triton Integration surface gate through `examples/native_backend_execution_security_gate.py`, schema `schemas/native_backend_execution_security_gate_report.v0.schema.json`, golden `tests/golden/frontend/native_backend_execution_security_gate_report.json`, and canonical doc path `docs/NATIVE_BACKEND_EXECUTION_SECURITY_GATE.md`, binding admission, generated-artifact quarantine, device-access sandbox, backend-plugin lifecycle policy, and security-model evidence by digest while native backend execution, native plugin ABI loading, backend plugin execution, symbol resolution, FFI calls, unsafe memory access, dynamic-library loading, generated artifact execution, device access, kernel launch, and subprocess surfaces remain blocked.
- [Real Triton Surface Gate Completion](REAL_TRITON_SURFACE_GATE_COMPLETION.md) is now the compact full-perimeter Real Triton review artifact through `examples/real_triton_surface_gate_completion.py`, schema `schemas/real_triton_surface_gate_completion_report.v0.schema.json`, golden `tests/golden/frontend/real_triton_surface_gate_completion_report.json`, and canonical doc path `docs/REAL_TRITON_SURFACE_GATE_COMPLETION.md`, binding admission plus all seven dedicated surface-gate reports by digest while `admitted = false` and every surface gate remains non-admitting.
- [Real Triton First Slice Plan](REAL_TRITON_FIRST_SLICE_PLAN.md) now emits `examples/real_triton_first_slice_plan.py` with schema `schemas/real_triton_first_slice_plan_report.v0.schema.json` and golden `tests/golden/frontend/real_triton_first_slice_plan_report.json`, binding Admission, Surface Gate Completion, Source Ingestion Quarantine, Admitting Source Ingestion RFC, Bounded Source Buffer API, Source Ingestion Sandbox Implementation, Parser Fuzz Negative Corpus, Source-Free Diagnostics Admission Tests, Source-To-Intent Plain-Data Output Golden, CI Replay For Admitted Slice, Source Ingestion Approval Criteria, Source Runtime Smoke, and Kernel Ingress Proof Bundle evidence by digest while keeping `admitted = false`, marking `direct_source_ingestion` only as the first candidate target surface, and listing maintainer security review approval as the remaining evidence before any admitting source-ingestion slice can exist; downstream maintainer review, approval-artifact, and admission-gate reports bind this plan by digest instead of being bound back into it, keeping the evidence graph acyclic; canonical doc path: `docs/REAL_TRITON_FIRST_SLICE_PLAN.md`; RFC: `rfcs/0257-real-triton-first-slice-plan.md`.
- [Real Triton First Slice Admission Readiness Gate](REAL_TRITON_FIRST_SLICE_ADMISSION_READINESS_GATE.md) now emits `examples/real_triton_first_slice_admission_readiness_gate.py` with schema `schemas/real_triton_first_slice_admission_readiness_gate_report.v0.schema.json` and golden `tests/golden/frontend/real_triton_first_slice_admission_readiness_gate_report.json`, binding the first-slice plan, maintainer review packet, missing approval artifact, source-ingestion admission gate, First Real Triton Kernel Path, first-slice evidence portfolio, and Objective Alpha Catalog Acyclicity Gate by digest while keeping `gate_passed = false`, `admission_ready = false`, `admitted = false`, and `surface_opened = false` until external maintainer security review approval exists; canonical doc path: `docs/REAL_TRITON_FIRST_SLICE_ADMISSION_READINESS_GATE.md`; RFC: `rfcs/0277-real-triton-first-slice-admission-readiness-gate.md`.
- [Real Triton First Slice Maintainer Approval Request](REAL_TRITON_FIRST_SLICE_MAINTAINER_APPROVAL_REQUEST.md) now emits `examples/real_triton_first_slice_maintainer_approval_request.py` with schema `schemas/real_triton_first_slice_maintainer_approval_request_report.v0.schema.json` and golden `tests/golden/frontend/real_triton_first_slice_maintainer_approval_request_report.json`, packaging the readiness gate, maintainer review packet, missing approval artifact, and source-ingestion admission gate by digest for external maintainer review while keeping `approval_request_is_approval = false`, `approval_status = not_approved`, `admission_ready = false`, `admitted = false`, and `surface_opened = false`; canonical doc path: `docs/REAL_TRITON_FIRST_SLICE_MAINTAINER_APPROVAL_REQUEST.md`; RFC: `rfcs/0278-real-triton-first-slice-maintainer-approval-request.md`.
- [Objective Beta Research Claim](OBJECTIVE_BETA_RESEARCH_CLAIM.md) now emits `examples/objective_beta_research_claim.py` with schema `schemas/objective_beta_research_claim_report.v0.schema.json` and golden `tests/golden/proofs/objective_beta_research_claim.json`, binding Objective Alpha, Source-To-Intent Kernel Ingress Proof Bundle, First Real Triton Kernel Path, First Slice Evidence Portfolio, Admission Readiness, Maintainer Approval Request, Research Scope Gate, OCI Source Ingestion Research Proof, and OCI Source Worker Release Provenance Readiness evidence by digest while keeping source ingestion, production sandbox, external attestation, native performance, and vendor replacement claims blocked; canonical doc path: `docs/OBJECTIVE_BETA_RESEARCH_CLAIM.md`; RFC: `rfcs/0279-objective-beta-research-claim.md`.
- [Objective Beta Research Claim Gate](OBJECTIVE_BETA_RESEARCH_CLAIM_GATE.md) now emits `examples/objective_beta_research_claim_gate.py` with schema `schemas/objective_beta_research_claim_gate_report.v0.schema.json` and golden `tests/golden/proofs/objective_beta_research_claim_gate.json`, validating the Beta claim digest, evidence order, fail-closed source-ingestion state, and blocked product/performance claims; canonical doc path: `docs/OBJECTIVE_BETA_RESEARCH_CLAIM_GATE.md`; RFC: `rfcs/0280-objective-beta-research-claim-gate.md`.
- [Objective Beta Reproducibility Capsule](OBJECTIVE_BETA_REPRODUCIBILITY_CAPSULE.md) now emits `examples/objective_beta_reproducibility_capsule.py` with schema `schemas/objective_beta_reproducibility_capsule_report.v0.schema.json` and golden `tests/golden/proofs/objective_beta_reproducibility_capsule.json`, binding all nine Beta dependencies plus the Beta claim and claim gate as a fixed eleven-entry, path-free, source-free digest manifest; [Objective Beta Reproducibility Gate](OBJECTIVE_BETA_REPRODUCIBILITY_GATE.md) at `examples/objective_beta_reproducibility_gate.py`, schema `schemas/objective_beta_reproducibility_gate_report.v0.schema.json`, and golden `tests/golden/proofs/objective_beta_reproducibility_gate.json` independently replay those links from an internal allowlist without source, compiler, runtime, backend, plugin, device, subprocess, network, or generated-artifact execution; reproduction guide: `docs/REPRODUCING_OBJECTIVE_BETA.md`; RFC: `rfcs/0281-objective-beta-reproducibility-capsule.md`.
- [OCI Source Worker Release Provenance](OCI_SOURCE_WORKER_RELEASE_PROVENANCE.md) now builds and verifies a `linux/amd64` OCI Image Layout archive in `.github/workflows/release-artifacts.yml`, emits `examples/oci_source_worker_release_provenance_readiness.py` with schema `schemas/oci_source_worker_release_provenance_readiness_report.v0.schema.json` and golden `tests/golden/frontend/oci_source_worker_release_provenance_readiness_report.json`, generates a worker CycloneDX SBOM, configures GitHub OIDC provenance and SBOM attestations, policy-verifies provenance in the same GitHub-hosted run, and emits a bounded digest-bound receipt while executed-run evidence, external consumer verification, public registry publication, byte-identical reproducibility, production source ingestion, and production sandbox claims remain blocked; RFC: `rfcs/0290-oci-source-worker-release-provenance.md`.
- [Admitting Source Ingestion RFC](ADMITTING_SOURCE_INGESTION_RFC.md) now emits `examples/admitting_source_ingestion_rfc.py` with schema `schemas/admitting_source_ingestion_rfc_report.v0.schema.json` and golden `tests/golden/frontend/admitting_source_ingestion_rfc_report.json`, accepting only requirements for the first `direct_source_ingestion` slice while keeping `implementation_status = not_implemented`, `admitted = false`, and `source_ingestion_admission_ready = false`; canonical doc path: `docs/ADMITTING_SOURCE_INGESTION_RFC.md`; RFC: `rfcs/0258-admitting-source-ingestion-rfc.md`.
- [Bounded Source Buffer API](BOUNDED_SOURCE_BUFFER_API.md) now emits `examples/bounded_source_buffer_api.py` with schema `schemas/bounded_source_buffer_api_report.v0.schema.json` and golden `tests/golden/frontend/bounded_source_buffer_api_report.json`, backed by `src/tuc/frontend/bounded_source_buffer.py`, validating source text as untrusted bounded data and returning source-free metadata records while keeping `direct_source_ingestion = false`, `source_to_compute_graph = false`, `source_to_hac_ir = false`, and `source_to_runtime_plan = false`; canonical doc path: `docs/BOUNDED_SOURCE_BUFFER_API.md`; RFC: `rfcs/0259-bounded-source-buffer-api.md`.
- [Source Ingestion Sandbox Implementation](SOURCE_INGESTION_SANDBOX_IMPLEMENTATION.md) now emits `examples/source_ingestion_sandbox_implementation.py` with schema `schemas/source_ingestion_sandbox_implementation_report.v0.schema.json` and golden `tests/golden/frontend/source_ingestion_sandbox_implementation_report.json`, backed by `src/tuc/frontend/source_ingestion_sandbox.py`, wrapping the bounded source-buffer API as an execution-free non-admitting sandbox while keeping `direct_source_ingestion = false`, `source_to_intent_plain_data = false`, `source_to_compute_graph = false`, `source_to_hac_ir = false`, and `source_to_runtime_plan = false`; canonical doc path: `docs/SOURCE_INGESTION_SANDBOX_IMPLEMENTATION.md`; RFC: `rfcs/0260-source-ingestion-sandbox-implementation.md`.
- [Parser Fuzz Negative Corpus For Admitting Slice](PARSER_FUZZ_NEGATIVE_CORPUS_FOR_ADMITTING_SLICE.md) now emits `examples/parser_fuzz_negative_corpus_for_admitting_slice.py` with schema `schemas/parser_fuzz_negative_corpus_for_admitting_slice_report.v0.schema.json` and golden `tests/golden/frontend/parser_fuzz_negative_corpus_for_admitting_slice_report.json`, backed by `src/tuc/frontend/parser_fuzz_negative_corpus.py`, defining deterministic source-free negative/fuzz seeds for the future admitting parser path while keeping `source_to_intent_plain_data = false`, `source_to_compute_graph = false`, `source_to_hac_ir = false`, and `source_to_runtime_plan = false`; canonical doc path: `docs/PARSER_FUZZ_NEGATIVE_CORPUS_FOR_ADMITTING_SLICE.md`; RFC: `rfcs/0261-parser-fuzz-negative-corpus-for-admitting-slice.md`.
- [Source-Free Diagnostics Admission Tests](SOURCE_FREE_DIAGNOSTICS_ADMISSION_TESTS.md) now emits `examples/source_free_diagnostics_admission_tests.py` with schema `schemas/source_free_diagnostics_admission_tests_report.v0.schema.json` and golden `tests/golden/frontend/source_free_diagnostics_admission_tests_report.json`, backed by `src/tuc/frontend/source_free_diagnostics_admission.py`, proving public parser rejection diagnostics for the future admitting parser path stay digest-only, reason-code based, bounded, and non-admitting while `source_to_intent_plain_data = false`, `source_to_compute_graph = false`, `source_to_hac_ir = false`, and `source_to_runtime_plan = false`; canonical doc path: `docs/SOURCE_FREE_DIAGNOSTICS_ADMISSION_TESTS.md`; RFC: `rfcs/0262-source-free-diagnostics-admission-tests.md`.
- [Source-To-Intent Plain-Data Output Golden For Admitted Slice](SOURCE_TO_INTENT_PLAIN_DATA_OUTPUT_GOLDEN_FOR_ADMITTED_SLICE.md) now emits `examples/source_to_intent_plain_data_output_golden_for_admitted_slice.py` with schema `schemas/source_to_intent_plain_data_output_golden_for_admitted_slice_report.v0.schema.json`, report golden `tests/golden/frontend/source_to_intent_plain_data_output_golden_for_admitted_slice_report.json`, and Source Intent golden `tests/golden/frontend/source_to_intent_plain_data_output_golden_for_admitted_slice_source_intent.json`, backed by `src/tuc/frontend/source_to_intent_admitted_slice_golden.py`, proving the future admitting source slice has reviewable `source_intent.v0` plain-data goldens for `elementwise`, `matmul`, `reduction`, and `softmax` while `direct_source_ingestion = false`, `source_to_compute_graph = false`, `source_to_hac_ir = false`, and `source_to_runtime_plan = false`; canonical doc path: `docs/SOURCE_TO_INTENT_PLAIN_DATA_OUTPUT_GOLDEN_FOR_ADMITTED_SLICE.md`; RFC: `rfcs/0263-source-to-intent-plain-data-output-golden-for-admitted-slice.md`.
- [CI Replay For Admitted Slice](CI_REPLAY_FOR_ADMITTED_SLICE.md) now emits `examples/ci_replay_for_admitted_slice.py` with schema `schemas/ci_replay_for_admitted_slice_report.v0.schema.json`, golden `tests/golden/frontend/ci_replay_for_admitted_slice_report.json`, and module `src/tuc/frontend/admitted_slice_ci_replay.py`, binding bounded source buffer, source ingestion sandbox, parser fuzz negative corpus, source-free diagnostics, and Source-To-Intent plain-data golden evidence into read-only GitHub Actions replay while keeping `direct_source_ingestion = false`, `source_to_compute_graph = false`, `source_to_hac_ir = false`, `source_to_runtime_plan = false`, and leaving maintainer security review approval as the only remaining admission evidence; canonical doc path: `docs/CI_REPLAY_FOR_ADMITTED_SLICE.md`; RFC: `rfcs/0264-ci-replay-for-admitted-slice.md`.
- [Source Ingestion Approval Criteria](SOURCE_INGESTION_APPROVAL_CRITERIA.md) now emits `examples/source_ingestion_approval_criteria.py` with schema `schemas/source_ingestion_approval_criteria_report.v0.schema.json`, golden `tests/golden/frontend/source_ingestion_approval_criteria_report.json`, and module `src/tuc/frontend/source_ingestion_approval_criteria.py`, defining objective, data-only approval criteria while keeping `criteria_status = criteria_defined_not_approved`, `approval_status = not_approved`, `admitted = false`, `direct_source_ingestion = false`, and `source_ingestion_admission_ready = false`; canonical doc path: `docs/SOURCE_INGESTION_APPROVAL_CRITERIA.md`; RFC: `rfcs/0268-source-ingestion-approval-criteria.md`.
- [Source Ingestion Maintainer Security Review Packet](SOURCE_INGESTION_MAINTAINER_SECURITY_REVIEW_PACKET.md) now emits `examples/source_ingestion_maintainer_security_review_packet.py` with schema `schemas/source_ingestion_maintainer_security_review_packet_report.v0.schema.json`, golden `tests/golden/frontend/source_ingestion_maintainer_security_review_packet_report.json`, and module `src/tuc/frontend/source_ingestion_maintainer_review.py`, binding the admitted-slice RFC, bounded source buffer, sandbox, parser fuzz negative corpus, source-free diagnostics, Source-To-Intent plain-data golden, CI replay, approval criteria, and first-slice plan evidence by digest while keeping `approval_status = not_approved`, `direct_source_ingestion = false`, `source_ingestion_admission_ready = false`, `source_to_compute_graph = false`, `source_to_hac_ir = false`, and `source_to_runtime_plan = false`; maintainer security review approval remains the only external admission evidence; canonical doc path: `docs/SOURCE_INGESTION_MAINTAINER_SECURITY_REVIEW_PACKET.md`; RFC: `rfcs/0265-source-ingestion-maintainer-security-review-packet.md`.
- [Source Ingestion Maintainer Approval Artifact](SOURCE_INGESTION_MAINTAINER_APPROVAL_ARTIFACT.md) now emits `examples/source_ingestion_maintainer_approval_artifact.py` with schema `schemas/source_ingestion_maintainer_approval_artifact_report.v0.schema.json`, golden `tests/golden/frontend/source_ingestion_maintainer_approval_artifact_report.json`, and module `src/tuc/frontend/source_ingestion_maintainer_approval.py`, binding the maintainer-review packet and recording `status = external_approval_not_supplied`, `approval_artifact_present = false`, `approval_status = not_approved`, and `source_ingestion_admission_ready = false`; canonical doc path: `docs/SOURCE_INGESTION_MAINTAINER_APPROVAL_ARTIFACT.md`; RFC: `rfcs/0269-source-ingestion-maintainer-approval-artifact.md`.
- [Source Ingestion Admission Gate](SOURCE_INGESTION_ADMISSION_GATE.md) now emits `examples/source_ingestion_admission_gate.py` with schema `schemas/source_ingestion_admission_gate_report.v0.schema.json`, golden `tests/golden/frontend/source_ingestion_admission_gate_report.json`, and module `src/tuc/frontend/source_ingestion_admission_gate.py`, binding the maintainer-review packet, including approval criteria, and missing-approval artifact by digest into a fail-closed admission decision while keeping `admitted = false`, `approval_artifact_present = false`, `approval_status = not_approved`, `direct_source_ingestion = false`, `source_ingestion_admission_ready = false`, `source_to_compute_graph = false`, `source_to_hac_ir = false`, and `source_to_runtime_plan = false`; canonical doc path: `docs/SOURCE_INGESTION_ADMISSION_GATE.md`; RFC: `rfcs/0266-source-ingestion-admission-gate.md`.
- [Source Ingestion Pre-Claim Acyclicity Gate](SOURCE_INGESTION_PRECLAIM_ACYCLICITY_GATE.md) now emits `examples/source_ingestion_preclaim_acyclicity_gate.py` with schema `schemas/source_ingestion_preclaim_acyclicity_gate_report.v0.schema.json` and golden `tests/golden/frontend/source_ingestion_preclaim_acyclicity_gate_report.json`, proving the source-ingestion First-Slice -> Review -> Approval -> Admission digest graph has `cycle_count = 0` before Research Scope binds it, while explicitly excluding `research_scope_claim_gate`; canonical doc path: `docs/SOURCE_INGESTION_PRECLAIM_ACYCLICITY_GATE.md`; RFC: `rfcs/0271-source-ingestion-preclaim-acyclicity-gate.md`.
- [First Real Triton Kernel Path](FIRST_REAL_TRITON_KERNEL_PATH.md) now emits `examples/first_real_triton_kernel_path.py` with schema `schemas/first_real_triton_kernel_path_report.v0.schema.json` and golden `tests/golden/frontend/first_real_triton_kernel_path.json`, binding the single `mvp_pipeline` Kernel Ingress case through Source Intent re-intake, trusted runtime execution, backend-equivalence evidence, Kernel Ingress gates, Pre-Claim Acyclicity, and fail-closed Source Ingestion Admission while keeping arbitrary source ingestion, production parser, native backend execution, native performance parity, CUDA replacement, and runtime-handle residency blocked; canonical doc path: `docs/FIRST_REAL_TRITON_KERNEL_PATH.md`; RFC: `rfcs/0272-first-real-triton-kernel-path.md`.
- [Real Triton First Slice Evidence Portfolio](REAL_TRITON_FIRST_SLICE_EVIDENCE_PORTFOLIO.md) now emits `examples/real_triton_first_slice_evidence_portfolio.py` with schema `schemas/real_triton_first_slice_evidence_portfolio_report.v0.schema.json` and golden `tests/golden/frontend/real_triton_first_slice_evidence_portfolio_report.json`, binding Real Triton First Slice Plan, Source Ingestion Maintainer Security Review Packet, missing Maintainer Approval Artifact, Source Ingestion Admission Gate, Source Ingestion Pre-Claim Acyclicity Gate, and First Real Triton Kernel Path into one digest-only, catalog-safe research milestone while keeping `admitted = false`, `direct_source_ingestion = false`, `source_ingestion_admission_ready = false`, `surface_opened = false`, native performance claims false, and vendor replacement claims false; canonical doc path: `docs/REAL_TRITON_FIRST_SLICE_EVIDENCE_PORTFOLIO.md`; RFC: `rfcs/0274-real-triton-first-slice-evidence-portfolio.md`.
- [Evidence Graph Acyclicity Gate](EVIDENCE_GRAPH_ACYCLICITY_GATE.md) now emits `examples/evidence_graph_acyclicity_gate.py` with schema `schemas/evidence_graph_acyclicity_gate_report.v0.schema.json`, golden `tests/golden/frontend/evidence_graph_acyclicity_gate_report.json`, and module `src/tuc/evidence_graph_acyclicity.py`, proving the current source-ingestion First-Slice -> Review -> Approval -> Admission -> Pre-Claim Acyclicity -> Research-Scope digest graph has `cycle_count = 0`, source-free nodes, and edge-digest-only bindings; canonical doc path: `docs/EVIDENCE_GRAPH_ACYCLICITY_GATE.md`; RFC: `rfcs/0270-evidence-graph-acyclicity-gate.md`.
- [Research Scope Claim Gate](RESEARCH_SCOPE_CLAIM_GATE.md) now emits `examples/research_scope_claim_gate.py` with schema `schemas/research_scope_claim_gate_report.v0.schema.json`, golden `tests/golden/proofs/research_scope_claim_gate.json`, and module `src/tuc/research_scope_claim_gate.py`, binding Objective Alpha, Source-To-Intent capability, Performance Proof Interpretation, Source Ingestion Maintainer Approval Artifact, Source Ingestion Admission, and Source Ingestion Pre-Claim Acyclicity evidence by digest while keeping `source_ingestion_maintainer_approval_artifact_absent`, `production_compiler_claim = false`, vendor replacement claims false, `native_performance_claim = false`, `source_ingestion_admitted = false`, plugin execution false, generated artifact execution false, and `time_horizon_claim = no_timeline_claim`; canonical doc path: `docs/RESEARCH_SCOPE_CLAIM_GATE.md`; RFC: `rfcs/0267-research-scope-claim-gate.md`.
- Proof-of-abstraction example for Objective Alpha.
- Golden proof-of-abstraction output for reproducible Level 3 validation.
- Golden runtime-plan dump for proof-of-abstraction placement and transfer
  reasoning.
- Proof-of-reduction example for Objective Alpha's second graph family.
- Golden proof, HAC-IR, and runtime-plan dumps for proof-of-reduction
  validation.
- Proof-report metadata for proof version, graph family, and backend set.
- Proof artifact review checklist for proof examples, metadata, goldens, and
  proof documentation.
- Performance proof boundary for leaky abstraction and planner-overhead limits
  of the current correctness proof.
- Diagnostic performance-proof RFC report for future native performance claim
  proposals without benchmark execution or execution permission.
- Diagnostic performance claim threshold policy report for accepted,
  digest-pinned threshold metadata before "near native" claims can be reviewed.
- Diagnostic performance acceptance criteria report for accepted, digest-pinned
  pass/fail metadata before benchmark artifacts can count as passing evidence.
- Diagnostic Triton idiom coverage report for execution-free metadata examples
  and golden evidence, with direct source ingestion still blocked.
- Runtime Executor v0 for trusted in-process prototype backend execution of
  already-compiled graphs.
- Proof-of-execution example with deterministic proof and execution-trace
  goldens.
- Runtime Executor MVP-family execution trace for the Triton-like metadata graph.
- Trusted Runtime Backend Executor Contract v0 with deterministic golden
  evidence for the fixed in-process prototype executor registry.
- Runtime execution readiness report that gates proof execution against trusted
  backend executor contracts before kernels run.
- Triton metadata MVP-family runtime readiness golden before execution.
- Runtime Evidence Matrix v0 with schema-versioned proof inventory and
  deterministic golden at `tests/golden/proofs/runtime_evidence_matrix_report.json`.
- Runtime Evidence Matrix v0 is complete across current graph fixtures.
- Runtime Evidence Matrix now records graph-scoped required evidence kinds and
  inventories the systolic, vector, and mixed backend-equivalence fixtures under
  the scoped `backend_equivalence` requirement.
- Runtime Evidence Gate now binds each backend-equivalence report to its Runtime
  Evidence Matrix graph entry, verifying scoped `backend_equivalence` inventory
  coverage before the report can count as passing gate evidence.
- Runtime Backend Equivalence Portfolio v0 aggregates the systolic, vector, and
  mixed accelerator equivalence slices into one schema-versioned
  backend-diversity artifact at
  `schemas/runtime_backend_equivalence_portfolio_report.v0.schema.json`, with
  deterministic golden evidence at
  `tests/golden/runtime_backend_equivalence/portfolio_report.json`.
- Runtime Evidence Gate now binds the Backend Equivalence Portfolio back to the
  exact three equivalence reports checked during the same gate invocation,
  verifying slice IDs, run IDs, backend sequences, comparison metadata digests,
  backend families, pass status, and raw-value omission policy.
- Runtime Evidence Matrix now inventories the Backend Equivalence Portfolio as
  its own scoped graph with `backend_equivalence_portfolio` and
  `backend_equivalence_portfolio_policy` requirements, and Runtime Evidence
  Gate verifies that Matrix coverage before portfolio evidence can count as
  passing merge evidence.
- Runtime Backend Equivalence Portfolio Policy v0 declares the accepted
  backend-diversity slice membership, backend sequences, minimum comparison
  counts, and backend-family coverage at
  `schemas/runtime_backend_equivalence_portfolio_policy_report.v0.schema.json`,
  with deterministic golden evidence at
  `tests/golden/runtime_backend_equivalence/portfolio_policy_report.json`.
- Runtime Evidence Gate now binds the Backend Equivalence Portfolio Policy to
  the checked portfolio before portfolio evidence can count as passing merge
  evidence.
- Runtime Evidence Gate now binds backend-equivalence and portfolio Matrix
  coverage to exact artifact IDs, preventing kind-only Matrix coverage from
  accepting the wrong concrete evidence artifact.
- Runtime Evidence Gate Matrix Coverage v0 emits the exact gate-required
  backend-equivalence and portfolio Matrix bindings as schema-versioned JSON
  at `schemas/runtime_evidence_gate_matrix_coverage_report.v0.schema.json`,
  with deterministic golden evidence at
  `tests/golden/proofs/runtime_evidence_gate_matrix_coverage_report.json`, and
  Runtime Evidence Gate requires that audit to pass.
- Runtime HS-IR Plan Alignment v0 binds HS-IR backend/layout decisions to the
  accepted `PartitionPlan` and observed `RuntimeExecutionTrace` for the mixed
  accelerator proof slice, with schema at
  `schemas/runtime_hs_ir_plan_alignment_report.v0.schema.json` and
  deterministic golden evidence at
  `tests/golden/runtime_hs_ir_plan_alignment/mixed_report.json`.
- Runtime Evidence Matrix now inventories Runtime HS-IR Plan Alignment as
  required scoped evidence for `runtime_mixed_backend_equivalence`, and Runtime
  Evidence Gate verifies the report, backend-sequence binding, and exact
  `runtime_hs_ir_plan_alignment_mixed` artifact ID before the mixed
  accelerator slice can count as passing gate evidence.
- Runtime Executor Conformance v0 with schema-versioned trusted registry
  conformance at `schemas/runtime_executor_conformance_report.v0.schema.json`
  and deterministic golden at
  `tests/golden/runtime_executor_conformance/trusted_runtime_executor_registry.json`,
  now including `vector-sim` support/rejection behavior.
- Runtime Evidence Gate v0 with deterministic golden at
  `tests/golden/proofs/runtime_evidence_gate.txt` and CI coverage in the
  `python` workflow job.
- Runtime Candidate Score Evidence v0 with schema at
  `schemas/runtime_candidate_score_evidence_report.v0.schema.json`,
  deterministic golden at
  `tests/golden/runtime_candidate_score_evidence/profiled_candidate_score_report.json`,
  and CI coverage in the `python` workflow job.
- Runtime Planning Explanation v0 with schema at
  `schemas/runtime_planning_explanation_report.v0.schema.json`,
  deterministic goldens at
  `tests/golden/runtime_planning_explanation/systolic_report.json` and
  `tests/golden/runtime_planning_explanation/mixed_backend_equivalence_report.json`,
  and data-only explanation of accepted systolic and mixed placement,
  fallback/no-fallback behavior, backend sequence, candidate-score visibility,
  and movement bytes.
- Runtime Evidence Matrix and Runtime Evidence Gate now require and bind
  Runtime Planning Explanation for `runtime_backend_equivalence` and
  `runtime_mixed_backend_equivalence`, including exact
  `runtime_planning_explanation_systolic` and
  `runtime_planning_explanation_mixed` Matrix artifact IDs and gate output
  lines for backend sequence, selection kinds, and movement bytes.
- Runtime Candidate Scoring Policy v0 with schema at
  `schemas/runtime_candidate_scoring_policy.v0.schema.json` and deterministic
  golden at
  `tests/golden/runtime_candidate_scoring_policy/current_policy_report.json`.
- Runtime Candidate Scoring Conformance v0 with schema at
  `schemas/runtime_candidate_scoring_conformance_report.v0.schema.json` and
  deterministic golden at
  `tests/golden/runtime_candidate_scoring_conformance/current_conformance_report.json`.
- Runtime Candidate Scoring Gate v0 with deterministic golden evidence at
  `tests/golden/runtime_candidate_scoring_gate/current_gate.txt` and CI coverage
  in the `python` workflow job.
- Runtime Buffer Lifetime v0 with schema at
  `schemas/runtime_buffer_lifetime_report.v0.schema.json` and deterministic
  golden at `tests/golden/runtime_buffer_lifetime/current_report.json`,
  exposing `lifetime_metadata_digest` for downstream allocation binding.
- Runtime Allocation Plan v0 with schema at
  `schemas/runtime_allocation_plan_report.v0.schema.json`, deterministic
  golden at `tests/golden/runtime_allocation_plan/current_report.json`, and a
  source lifetime metadata digest plus allocation metadata digest for
  downstream budget binding.
- Runtime Memory Budget v0 with schema at
  `schemas/runtime_memory_budget_report.v0.schema.json`, deterministic golden
  at `tests/golden/runtime_memory_budget/current_report.json`, and source
  allocation metadata digest binding.
- Runtime Allocation Request Manifest v0 with schema at
  `schemas/runtime_allocation_request_manifest_report.v0.schema.json`,
  deterministic golden at
  `tests/golden/runtime_allocation_request_manifest/current_report.json`, and
  no-runtime-handles future allocator admission requests bound to Allocation
  Plan and Memory Budget metadata.
- Runtime Allocation Admission v0 with schema at
  `schemas/runtime_allocation_admission_report.v0.schema.json`,
  deterministic golden at
  `tests/golden/runtime_allocation_admission/current_report.json`, and
  data-only allocator-admission decisions bound to Allocation Request Manifest
  and Memory Budget evidence before any allocator behavior exists.
- Runtime Allocation Receipt v0 with schema at
  `schemas/runtime_allocation_receipt_report.v0.schema.json`, deterministic
  golden at `tests/golden/runtime_allocation_receipt/current_report.json`, and
  dry-run allocation ledger entries bound to Allocation Admission evidence
  without pointers, handles, memory pools, or device access.
- Runtime Memory Planning Gate v0 with deterministic golden evidence at
  `tests/golden/runtime_memory_planning_gate/current_gate.txt` and CI coverage
  in the `python` workflow job, now verifying Allocation Plan binding to Buffer
  Lifetime, Memory Budget binding to Allocation Plan, Allocation Request
  Manifest binding to Allocation Plan and Memory Budget, Allocation Admission
  binding to Request Manifest and Memory Budget, and Allocation Receipt binding
  to Allocation Admission in the same gate invocation.
- Systolic simulator proof with `systolic-sim` placement, `device_sram`
  memory-domain evidence, `blocked -> row_major` layout-conversion evidence,
  deterministic proof/HAC-IR/runtime-plan/compiler-decision/readiness/trace/
  tensor-store-evidence goldens, and Runtime Evidence Matrix coverage.
- Systolic capability manifest path proving that `systolic-sim` can enter TUC
  as explicit JSON capability data for planning while execution remains gated
  by the trusted Runtime Executor registry.
- Manifest Claim Review report for accepted and intentionally blocked backend
  capability manifests, with schema at
  `schemas/manifest_claim_review_report.v0.schema.json` and deterministic
  golden evidence at
  `tests/golden/backend_claim_review/manifest_claim_review_report.json`.
- Backend author path now runs Manifest Claim Review before registry loading,
  compiler planning, conformance, or trusted lowering, with golden evidence at
  `tests/golden/backend_claim_review/external_vector_author_report.json`.
- Backend Author Readiness report that summarizes claim review, registry
  loading, compiler assignment, conformance, and assigned-subgraph lowering,
  with schema at `schemas/backend_author_readiness_report.v0.schema.json` and
  deterministic golden evidence at
  `tests/golden/backend_author_readiness/external_vector_readiness_report.json`.
- Backend Author Evidence Gate with deterministic golden evidence at
  `tests/golden/backend_author_readiness/backend_author_evidence_gate.txt` and
  CI coverage in the `python` workflow job.
- [Backend Plugin Lifecycle Policy](BACKEND_PLUGIN_LIFECYCLE_POLICY.md) records
  the current blocking policy for future executable backend plugins, with schema
  at `schemas/backend_plugin_lifecycle_policy_report.v0.schema.json`, golden
  evidence at `tests/golden/backend_plugin_lifecycle_policy/current_report.json`,
  and RFC [0217](../rfcs/0217-backend-plugin-lifecycle-policy.md). It keeps
  plugin discovery, artifact execution, and native plugin ABI loading disabled
  even though the data-only lifecycle evidence gate is complete.
- [Backend Plugin Sandbox Model](BACKEND_PLUGIN_SANDBOX_MODEL.md) now satisfies
  the Lifecycle Policy `sandbox_model` requirement with data-only evidence at
  `schemas/backend_plugin_sandbox_model_report.v0.schema.json`, deterministic
  golden evidence at `tests/golden/backend_plugin_sandbox_model/current_report.json`,
  and RFC [0218](../rfcs/0218-backend-plugin-sandbox-model.md), while keeping
  `execution_allowed: false` and `execution_permission: not_granted`.
- [Backend Plugin Artifact Provenance](BACKEND_PLUGIN_ARTIFACT_PROVENANCE.md)
  now satisfies the Lifecycle Policy `artifact_provenance` requirement with
  digest-bound data-only evidence at
  `schemas/backend_plugin_artifact_provenance_report.v0.schema.json`,
  deterministic golden evidence at
  `tests/golden/backend_plugin_artifact_provenance/current_report.json`, and
  RFC [0219](../rfcs/0219-backend-plugin-artifact-provenance.md), while
  keeping `execution_allowed: false` and `execution_permission: not_granted`.
- [Backend Plugin Resource Budget](BACKEND_PLUGIN_RESOURCE_BUDGET.md) now
  satisfies the Lifecycle Policy `resource_budget` requirement with static
  data-only budget evidence at
  `schemas/backend_plugin_resource_budget_report.v0.schema.json`, deterministic
  golden evidence at `tests/golden/backend_plugin_resource_budget/current_report.json`,
  and RFC [0220](../rfcs/0220-backend-plugin-resource-budget.md), while
  keeping `execution_allowed: false` and `execution_permission: not_granted`.
- [Backend Plugin Fuzz Negative Tests](BACKEND_PLUGIN_FUZZ_NEGATIVE_TESTS.md)
  now satisfies the Lifecycle Policy `fuzz_negative_tests` requirement with
  deterministic data-only rejection evidence at
  `schemas/backend_plugin_fuzz_negative_tests_report.v0.schema.json`,
  deterministic golden evidence at
  `tests/golden/backend_plugin_fuzz_negative_tests/current_report.json`, and
  RFC [0221](../rfcs/0221-backend-plugin-fuzz-negative-tests.md), while
  keeping `execution_allowed: false` and `execution_permission: not_granted`.
- [Backend Plugin Maintainer Approval](BACKEND_PLUGIN_MAINTAINER_APPROVAL.md)
  now satisfies the Lifecycle Policy `maintainer_approval` requirement with
  data-only approval evidence at
  `schemas/backend_plugin_maintainer_approval_report.v0.schema.json`,
  deterministic golden evidence at
  `tests/golden/backend_plugin_maintainer_approval/current_report.json`, and
  RFC [0222](../rfcs/0222-backend-plugin-maintainer-approval.md), while
  keeping `execution_allowed: false` and `execution_permission: not_granted`.
- Backend Capability Coverage v0 with schema at
  `schemas/backend_capability_coverage_report.v0.schema.json`, deterministic
  golden evidence at
  `tests/golden/backend_capability_coverage/current_report.json`, and
  execution-free coverage for `matmul`, `elementwise`, `reduction`, and
  `softmax` across current simulator capability data.
- Runtime readiness and execution-trace goldens for `proof_of_abstraction`,
  `proof_of_reduction`, and `proof_of_softmax`.
- Separate `proof_of_execution` HAC-IR, runtime-plan, and compiler-decision
  goldens.
- Runtime operation semantic contract checks for MVP operation shapes, axes,
  scalar-output rejection, and supported elementwise kernels.
- Runtime graph topology contract checks for unique tensor producers,
  topological operation order, and external-input overwrite rejection before
  trusted kernels run.
- Runtime tensor value contract checks for declared shapes, `float64` dtype,
  and finite values at input and output boundaries.
- Runtime Tensor Store v0 with internal read-only `RuntimeValueRecord` objects
  for accepted input and computed runtime values, including data-only producer
  provenance for external inputs and operation-produced values plus planned
  backend, memory-domain, layout, and placement-source metadata.
- Runtime Tensor Store Evidence v0 with schema at
  `schemas/runtime_tensor_store_evidence_report.v0.schema.json`, deterministic
  golden evidence at
  `tests/golden/runtime_tensor_store_evidence/proof_of_execution.json`, and
  Runtime Evidence Gate coverage with raw tensor values omitted by policy and
  placement metadata checked against the accepted `PartitionPlan`.
- Systolic Runtime Tensor Store Evidence with deterministic golden evidence at
  `tests/golden/runtime_tensor_store_evidence/proof_of_systolic_execution.json`,
  showing planned `systolic-sim`, `device_sram`, and `blocked` value-record
  metadata without raw tensor values.
- Mixed Runtime Tensor Store Evidence with deterministic golden evidence at
  `tests/golden/runtime_tensor_store_evidence/runtime_mixed_backend_equivalence.json`,
  showing the accepted `systolic-sim -> vector-sim -> vector-sim -> vector-sim`
  plan as read-only value-record placement metadata without raw tensor values.
- Runtime Backend Equivalence v0 with schema at
  `schemas/runtime_backend_equivalence_report.v0.schema.json`, deterministic
  golden evidence at
  `tests/golden/runtime_backend_equivalence/current_report.json`, and a
  practical `reference-cpu` versus `systolic-sim` placement comparison for the
  same neutral graph without serialized tensor values.
- Runtime Vector Backend Equivalence evidence at
  `examples/runtime_vector_backend_equivalence.py` with deterministic golden
  evidence at `tests/golden/runtime_backend_equivalence/vector_sim_report.json`,
  proving a `reference-cpu` baseline and `vector-sim` candidate preserve
  terminal output semantics for `softmax -> reduction -> elementwise` without
  serialized tensor values.
- Runtime Evidence Gate now requires and binds Runtime Vector Backend
  Equivalence evidence, verifying the expected `reference-cpu` versus
  `vector-sim` placement sequence and raw-value omission policy in CI-facing
  output.
- Runtime Mixed Backend Equivalence evidence at
  `examples/runtime_mixed_backend_equivalence.py` with deterministic golden
  evidence at
  `tests/golden/runtime_backend_equivalence/mixed_accelerators.json`, proving a
  `reference-cpu` baseline and a `systolic-sim` plus `vector-sim` candidate
  compose in one graph while preserving terminal output semantics without
  serialized tensor values.
- Runtime Evidence Gate now requires and binds Runtime Mixed Backend
  Equivalence evidence, verifying the expected heterogeneous accelerator
  sequence and raw-value omission policy in CI-facing output.
- Runtime Backend Equivalence Portfolio aggregates the systolic, vector, and
  mixed equivalence reports into one backend-diversity evidence artifact and is
  itself bound by Runtime Evidence Gate.
- Runtime Evidence Matrix now includes the Backend Equivalence Portfolio as
  scoped proof-inventory evidence, so backend diversity is visible in the
  matrix rather than only in gate-local checks.
- Runtime Backend Equivalence Portfolio Policy makes the current accepted
  portfolio membership explicit and schema-versioned, preventing silent changes
  to the backend-diversity proof set.
- Runtime Evidence Flow documentation at `docs/RUNTIME_EVIDENCE_FLOW.md`,
  explaining what runs, what is stored, what is public, what is hashed, what is
  never serialized, and which runtime gates must pass.
- Runtime Input Manifest v0 with schema at
  `schemas/runtime_input_manifest_report.v0.schema.json`, deterministic golden
  evidence at `tests/golden/runtime_input_manifest/proof_of_execution.json`,
  and Runtime Evidence Gate coverage for accepted graph external inputs without
  raw tensor values.
- Runtime Output Manifest v0 with schema at
  `schemas/runtime_output_manifest_report.v0.schema.json`, deterministic golden
  evidence at `tests/golden/runtime_output_manifest/proof_of_execution.json`,
  and Runtime Evidence Gate coverage for terminal graph outputs without raw
  tensor values.
- Runtime Reference Correctness v0 with schema at
  `schemas/runtime_reference_correctness_report.v0.schema.json`, deterministic
  golden evidence at
  `tests/golden/runtime_reference_correctness/proof_of_execution.json`, Runtime
  Evidence Gate coverage, and proof-of-execution reporting without raw
  result/reference tensor values.
- Runtime Execution Receipt v0 with schema at
  `schemas/runtime_execution_receipt_report.v0.schema.json`, deterministic
  golden evidence at
  `tests/golden/runtime_execution_receipt/proof_of_execution.json`, linking
  tensor-store, input-manifest, output-manifest, output-contract,
  public-output-bundle, and reference-correctness evidence by metadata digest
  without raw tensor values.
- Runtime Execution Evidence Bundle v0 with schema at
  `schemas/runtime_execution_evidence_bundle_report.v0.schema.json`,
  deterministic golden evidence at
  `tests/golden/runtime_execution_evidence_bundle/proof_of_execution.json`,
  packaging tensor-store, input-manifest, output-manifest, output-contract,
  public-output-bundle, reference-correctness, and execution-receipt reports
  into one metadata-only review artifact.
- Runtime Execution Evidence Bundle Binding in Runtime Evidence Gate, rejecting
  stale or forged bundles whose embedded graph names, contracts, metadata
  digests, item counts, pass status, or raw-value policy do not match the
  evidence reports evaluated by the same gate invocation, with the decision
  captured in
  `rfcs/0130-runtime-evidence-gate-execution-bundle-binding.md`.
- Runtime Execution Output Closure v0 binds proof-of-execution Output Contract
  and Runtime Public Output Bundle evidence into Runtime Execution Receipt and
  Runtime Execution Evidence Bundle, with the decision captured in
  `rfcs/0204-runtime-execution-output-closure.md`.
- Runtime Execution Output Closure Report v0 with schema at
  `schemas/runtime_execution_output_closure_report.v0.schema.json`,
  deterministic golden evidence at
  `tests/golden/runtime_execution_output_closure/proof_of_execution.json`,
  multi-output closure evidence at
  `tests/golden/runtime_execution_output_closure/multi_output_execution.json`,
  softmax closure evidence at
  `tests/golden/runtime_execution_output_closure/proof_of_softmax.json`,
  and Runtime Evidence Gate binding, with the decisions captured in
  `rfcs/0205-runtime-execution-output-closure-report.md`,
  `rfcs/0207-runtime-multi-output-execution-output-closure.md`, and
  `rfcs/0208-runtime-softmax-execution-output-closure.md`.
- Runtime Evidence Replay Verifier v0 with schema at
  `schemas/runtime_evidence_replay_verifier_report.v0.schema.json`, example at
  `examples/runtime_evidence_replay_verifier.py`, deterministic golden evidence
  at `tests/golden/runtime_evidence_replay_verifier/proof_of_execution.json`,
  and RFC at `rfcs/0210-runtime-evidence-replay-verifier.md`.
- Runtime Execution Receipt Binding in Runtime Evidence Gate, rejecting receipts
  whose graph names, contracts, metadata digests, item counts, pass status, or
  raw-value policy do not match the evidence reports evaluated by the same gate
  invocation, with the decision captured in
  `rfcs/0128-runtime-execution-receipt-gate-binding.md`.
- Runtime Multi-Output Evidence fixture with deterministic golden evidence at
  `tests/golden/runtime_multi_output_evidence/current_report.json`, proving
  Runtime Output Manifest and Runtime Reference Correctness across two terminal
  graph outputs without raw tensor values.
- Runtime Output Contract v0 with schema at
  `schemas/runtime_output_contract_report.v0.schema.json`, deterministic golden
  evidence at `tests/golden/runtime_output_contract/current_report.json`, and
  explicit public output aliases for terminal graph tensors without raw tensor
  values.
- Runtime Public Output Bundle v0 with schema at
  `schemas/runtime_public_output_bundle_report.v0.schema.json`, deterministic
  golden evidence at
  `tests/golden/runtime_public_output_bundle/current_report.json`, and
  read-only public-name-to-runtime-value mapping while review evidence remains
  metadata-only.
- Runtime Evidence Gate now requires Runtime Input Manifest, Runtime Execution
  Receipt, Runtime Execution Evidence Bundle, Runtime Output Contract, and
  Runtime Public Output Bundle evidence in addition to Runtime Evidence Matrix,
  Runtime Executor Conformance, Runtime Tensor Store Evidence, Runtime Output
  Manifest, and Runtime Reference Correctness.
- Runtime Evidence Matrix now treats `output_contract` as required graph
  evidence, aligning the curated proof inventory with the Runtime Evidence Gate
  contract, with the decision captured in
  `rfcs/0113-runtime-evidence-matrix-output-contract.md`.
- Runtime Evidence Matrix now treats `public_output_bundle` as required graph
  evidence, aligning curated proof inventory with the read-only public runtime
  return boundary, with the decision captured in
  `rfcs/0115-runtime-evidence-public-output-bundle.md`.
- Runtime Evidence Matrix now treats `input_manifest` as required graph
  evidence, aligning accepted external runtime inputs with Runtime Evidence
  Gate coverage and `schemas/runtime_input_manifest_report.v0.schema.json`,
  with the decision captured in
  `rfcs/0125-runtime-evidence-matrix-input-manifest.md`.
- Runtime Evidence Matrix now treats `tensor_store_evidence` as required graph
  evidence, aligning planned runtime value-record placement metadata with graph
  evidence completeness and
  `schemas/runtime_tensor_store_evidence_report.v0.schema.json`, with the
  decision captured in
  `rfcs/0135-runtime-evidence-matrix-tensor-store-evidence.md`.
- Runtime Evidence Matrix now treats `execution_receipt` as required graph
  evidence, aligning linked runtime execution evidence with Runtime Evidence
  Gate coverage and
  `schemas/runtime_execution_receipt_report.v0.schema.json`, with the decision
  captured in `rfcs/0127-runtime-evidence-matrix-execution-receipt.md`.
- Source Intent Return Semantics v0 with optional `returns` in
  `schemas/source_intent.v0.schema.json`, deterministic golden evidence at
  `tests/golden/frontend/source_intent_return_semantics_report.txt`, and
  execution-free public-name-to-terminal-tensor intent before Runtime Output
  Contract evidence is built, documented in
  `docs/SOURCE_INTENT_RETURN_SEMANTICS.md`.
- Source Intent Runtime Returns v0 with schema at
  `schemas/source_intent_runtime_returns_report.v0.schema.json`, deterministic
  golden evidence at
  `tests/golden/frontend/source_intent_runtime_returns_report.json`, and
  explicit proof that frontend return intent resolves through Runtime Output
  Contract and Runtime Public Output Bundle after trusted prototype execution,
  documented in `docs/SOURCE_INTENT_RUNTIME_RETURNS.md`.
- Runtime Evidence Matrix now inventories `source_intent_return_mlp` as a
  complete Source Intent metadata graph with Source Intent return semantics and
  Source Intent Runtime Returns evidence.
- Runtime Evidence Gate now requires Source Intent Runtime Returns evidence in
  addition to matrix, executor conformance, tensor store, input manifest,
  output manifest, output contract, public output bundle, reference correctness,
  and execution receipt evidence.
- Runtime Evidence Gate now binds Source Intent Runtime Returns to the curated
  `source_intent_return_mlp` Runtime Evidence Matrix graph, failing closed when
  the matrix graph, source boundary, required Source Intent artifacts, or report
  graph name drift.
- Runtime Evidence Gate now requires Runtime Backend Equivalence evidence and
  binds it to the expected `reference_cpu` baseline versus `systolic_sim`
  candidate placement, failing closed on graph, run ID, backend-sequence,
  comparison-status, or raw-value-policy drift.
- Source Intent Frontend Conformance now includes explicit public-return
  fixtures, return-alias preservation checks, and fail-closed rejected cases for
  unknown, intermediate, and duplicate public returns.
- Source Intent Frontend Conformance Gate now enforces the conformance suite and
  required public-return coverage as CI-facing merge evidence, with deterministic
  golden output at
  `tests/golden/frontend/source_intent_frontend_conformance_gate.txt`.
- Source-To-Intent Readiness now requires
  `source_intent_frontend_conformance_gate`, keeping future parser proposals
  blocked unless frontend conformance and public-return coverage pass the
  merge-facing gate.
- Source-To-Intent Parser Block Gate now asserts in CI that the default
  source-to-intent parser path remains blocked, with deterministic golden
  output at `tests/golden/frontend/source_to_intent_parser_block_gate.txt`.
- Source-To-Intent Research Readiness now tracks the first narrow parser
  research proposal separately from the default block gate, showing current
  proposal evidence complete while keeping the default parser path blocked.
- Source-To-Intent Corpus Evidence now adds accepted and rejected source-buffer


  in accepted cases while keeping source text disconnected from Source Intent
  IR and compiler artifacts.
- Source-To-Intent Property Corpus now binds fuzz/property obligations to the
  source corpus report digest, marking `source_fuzz_or_property_corpus` present
  while default parser intake remains blocked.
- Source-To-Intent Parser Report now adds the proposal-only parser report
  golden, completing research-readiness evidence while explicitly keeping
  `parser_enabled = false` and implementation status `not_implemented`.
- Source-To-Intent Research Parser now adds the first explicit source-buffer to
  `source_intent.v0` implementation slice for a tiny Triton-like subset, with a
  schema-versioned metadata-only report and deterministic golden evidence while
  keeping metadata, `ComputeGraph`, IR, runtime-plan, and backend-decision
  outputs blocked.
- Source-To-Intent Research Parser Conformance Gate now binds the
  `matmul -> elementwise` parser output slice to Source Intent Frontend
  Conformance, with deterministic golden evidence at
  `tests/golden/frontend/source_to_intent_research_parser_conformance_gate.txt`
  and CI coverage in the `python` workflow job.
- Source Intent axis attributes now carry neutral `axis` semantics for
  `softmax` and `reduction` through Source Intent Intake, Metadata Conversion,
  and Research Parser Conformance Gate evidence without introducing backend,
  device, or placement facts.
- Source Intent Axis Attributes are documented at
  `docs/SOURCE_INTENT_AXIS_ATTRIBUTES.md` and accepted by
  `rfcs/0157-source-intent-axis-attributes.md`.
- Source-To-Intent Research Diagnostics now checks the accepted research parser


  reason IDs, deterministic golden evidence, and CI coverage.
- Source-To-Intent Research Evidence Gate now binds Research Readiness,
  Research Parser Conformance Gate, and Research Diagnostics by SHA-256 digest,
  making the accepted parser proof scope CI-facing and drift-resistant.
- Source-To-Intent Research Execution Bridge now proves accepted parser output
  can re-enter Source Intent Intake and reach controlled Runtime Executor plus
  Runtime Reference Correctness evidence without parser compiler shortcuts or
  raw tensor values.

## In Progress

### Phase Alpha: Smallest Unarguable Proof

Current slice:

- Explicit `tlir`, `hac-ir`, and `hs-ir` module stages.
- TLIR -> HAC-IR lowering.
- HAC-IR -> HS-IR lowering with backend assignments.
- Stable text dumps for debugging and tests.
- Early TLIR/HAC-IR/HS-IR vertical-slice example.
- MVP kernel family definition.
- Triton compatibility matrix.
- Data-movement-aware HAC-IR annotations for MVP kernels.
- HS-IR movement summaries for future runtime planning.
- Secure IR validation and immutable metadata baseline.
- Backend capability validation and memory-domain metadata.
- Transfer-byte-aware partition plan diagnostics.
- Apache-2.0 license and initial supply-chain security workflows.
- Explicit runtime transfer-edge objects.
- Runtime layout-conversion costing.
- Backend layout capability schema.
- Runtime transfer bandwidth, latency, and energy estimates.
- Stable runtime plan dump.
- Backend produced-layout schema.
- Validated in-memory transfer-cost profiles.
- Runtime plan golden dumps.
- Schema-versioned backend manifest files.
- Calibrated transfer-cost profile files.
- Golden-kernel correctness suite.
- Prototype frontend adapter for Triton-like kernel metadata.
- Schema-versioned Triton metadata intake contract with execution-surface
  rejection and deterministic intake reports.
- Triton metadata frontend golden artifacts for intake report, HAC-IR,
  runtime-plan, and compiler decision-report review.
- Triton metadata MVP family coverage for `matmul`, `softmax`, `reduction`,
  and `elementwise` in one execution-free frontend-originated graph.
- Machine-readable Triton idiom coverage report at
  `schemas/triton_idiom_coverage_report.v0.schema.json` for tracking metadata
  examples, intake goldens, HAC-IR goldens, runtime-plan goldens, and compiler
  decision goldens without source parsing.
- Deterministic Triton idiom coverage golden at
  `tests/golden/frontend/triton_idiom_coverage_report.json`.
- Runtime Executor v0 with contract `runtime_executor.trusted_backend.v0`,
  fixed trusted registry `trusted_runtime_executor_registry.v0`, plain-mapping
  input validation, partition-plan matching, graph-topology checks,
  output-shape checks, unsupported executor rejection, internal
  `RuntimeValueRecord` storage, and deterministic execution traces.
- Runtime Tensor Store Evidence at `examples/runtime_tensor_store_evidence.py`,
  with golden evidence at
  `tests/golden/runtime_tensor_store_evidence/proof_of_execution.json`,
  including producer-kind, producer-id, and planned placement metadata without
  tensor values.
- Systolic Runtime Tensor Store Evidence at
  `examples/runtime_systolic_tensor_store_evidence.py`, with golden evidence at
  `tests/golden/runtime_tensor_store_evidence/proof_of_systolic_execution.json`.
- Runtime Backend Equivalence at `examples/runtime_backend_equivalence.py`,
  with golden evidence at
  `tests/golden/runtime_backend_equivalence/current_report.json`.
- Runtime Vector Backend Equivalence at
  `examples/runtime_vector_backend_equivalence.py`, with golden evidence at
  `tests/golden/runtime_backend_equivalence/vector_sim_report.json`.
- Runtime Mixed Backend Equivalence at
  `examples/runtime_mixed_backend_equivalence.py`, with golden evidence at
  `tests/golden/runtime_backend_equivalence/mixed_accelerators.json`.
- Mixed Runtime Tensor Store Evidence at
  `examples/runtime_mixed_tensor_store_evidence.py`, with golden evidence at
  `tests/golden/runtime_tensor_store_evidence/runtime_mixed_backend_equivalence.json`.
- Runtime Input Manifest at `examples/runtime_input_manifest.py`, with golden
  evidence at `tests/golden/runtime_input_manifest/proof_of_execution.json`,
  including accepted external-input metadata without tensor values.
- Runtime Output Manifest at `examples/runtime_output_manifest.py`, with golden
  evidence at `tests/golden/runtime_output_manifest/proof_of_execution.json`,
  including terminal-output producer metadata without tensor values.
- Runtime Reference Correctness at `examples/runtime_reference_correctness.py`,
  with golden evidence at
  `tests/golden/runtime_reference_correctness/proof_of_execution.json`,
  including output/reference comparison status without tensor values.
- Runtime Execution Receipt at `examples/runtime_execution_receipt.py`, with
  golden evidence at
  `tests/golden/runtime_execution_receipt/proof_of_execution.json`, linking
  runtime evidence digests, public output metadata, and operation trace metadata
  without tensor values.
- Runtime Execution Evidence Bundle at
  `examples/runtime_execution_evidence_bundle.py`, with golden evidence at
  `tests/golden/runtime_execution_evidence_bundle/proof_of_execution.json`,
  embedding the receipt, public output reports, and runtime evidence reports as
  one metadata-only review package.
- Runtime Multi-Output Evidence at `examples/runtime_multi_output_evidence.py`,
  with golden evidence at
  `tests/golden/runtime_multi_output_evidence/current_report.json`, covering
  branched terminal outputs without tensor values.
- Runtime Output Contract at `examples/runtime_output_contract.py`, with golden
  evidence at `tests/golden/runtime_output_contract/current_report.json`,
  separating public output aliases from terminal graph tensor names.
- Runtime Public Output Bundle at `examples/runtime_public_output_bundle.py`,
  with golden evidence at
  `tests/golden/runtime_public_output_bundle/current_report.json`, resolving
  public aliases to read-only runtime values without serializing tensor values
  into review artifacts.
- Source Intent Return Semantics at
  `examples/source_intent_return_semantics.py`, with golden evidence at
  `tests/golden/frontend/source_intent_return_semantics_report.txt`, connecting
  frontend public output intent to Runtime Output Contract aliases
  without source parsing or runtime execution.
- Source Intent Runtime Returns at `examples/source_intent_runtime_returns.py`,
  with golden evidence at
  `tests/golden/frontend/source_intent_runtime_returns_report.json`, proving
  explicit frontend return aliases resolve through Runtime Output Contract and
  Runtime Public Output Bundle after trusted prototype execution.
- Proof-of-execution golden at `tests/golden/proofs/proof_of_execution.txt` and
  execution-trace golden at
  `tests/golden/execution_traces/proof_of_execution.txt`.
- Triton metadata MVP-family execution trace golden at
  `tests/golden/execution_traces/triton_metadata_mvp_families.txt`.
- Trusted runtime backend contract golden at
  `tests/golden/runtime_backend_contracts/trusted_runtime_executor_registry.txt`.
- Runtime execution readiness golden at
  `tests/golden/execution_readiness/proof_of_execution.txt`.
- Triton metadata MVP-family readiness golden at
  `tests/golden/execution_readiness/triton_metadata_mvp_families.txt`.
- Runtime Evidence Matrix report at
  `schemas/runtime_evidence_matrix_report.v0.schema.json`, with golden evidence
  at `tests/golden/proofs/runtime_evidence_matrix_report.json`, now including
  scoped backend-equivalence graph entries.
- Runtime Executor Conformance report at
  `schemas/runtime_executor_conformance_report.v0.schema.json`, with golden
  evidence at
  `tests/golden/runtime_executor_conformance/trusted_runtime_executor_registry.json`.
- Runtime Evidence Gate at `examples/runtime_evidence_gate.py`, with golden
  evidence at `tests/golden/proofs/runtime_evidence_gate.txt`, now composing
  Runtime Evidence Matrix, Runtime Executor Conformance, Runtime Backend
  Equivalence, Runtime Planning Explanation, Runtime Vector Backend
  Equivalence, Runtime Mixed Backend Equivalence, Runtime Tensor Store
  Evidence, Runtime Input Manifest, Runtime Output Manifest, Runtime Output
  Contract, Runtime Public Output Bundle,
  Runtime Reference Correctness, Runtime Execution Receipt, Runtime Execution
  Evidence Bundle, Runtime Execution Output Closure,
  proof-of-execution public-output closure, and Source Intent Runtime Returns,
  with binding checks for
  the backend-equivalence fixture and the `source_intent_return_mlp` frontend
  fixture.
- Runtime Candidate Score Evidence at
  `examples/runtime_candidate_score_evidence.py`, with golden evidence at
  `tests/golden/runtime_candidate_score_evidence/profiled_candidate_score_report.json`.
- Runtime Planning Explanation at
  `examples/runtime_planning_explanation.py` and
  `examples/runtime_mixed_planning_explanation.py`, with golden evidence at
  `tests/golden/runtime_planning_explanation/systolic_report.json` and
  `tests/golden/runtime_planning_explanation/mixed_backend_equivalence_report.json`,
  plus Runtime Evidence Gate binding for the backend-equivalence planning
  slices.
- Runtime Candidate Scoring Policy at
  `examples/runtime_candidate_scoring_policy.py`, with golden evidence at
  `tests/golden/runtime_candidate_scoring_policy/current_policy_report.json`.
- Runtime Candidate Scoring Conformance at
  `examples/runtime_candidate_scoring_conformance.py`, with golden evidence at
  `tests/golden/runtime_candidate_scoring_conformance/current_conformance_report.json`.
- Runtime Candidate Scoring Gate at `examples/runtime_candidate_scoring_gate.py`,
  with golden evidence at
  `tests/golden/runtime_candidate_scoring_gate/current_gate.txt`.
- Runtime Buffer Lifetime at `examples/runtime_buffer_lifetime.py`, with golden
  evidence at `tests/golden/runtime_buffer_lifetime/current_report.json`,
  exposing `lifetime_metadata_digest`.
- Runtime Allocation Plan at `examples/runtime_allocation_plan.py`, with golden
  evidence at `tests/golden/runtime_allocation_plan/current_report.json`,
  bound to the source Buffer Lifetime metadata digest and exposing
  `allocation_metadata_digest` for downstream binding.
- Runtime Memory Budget at `examples/runtime_memory_budget.py`, with golden
  evidence at `tests/golden/runtime_memory_budget/current_report.json`, bound
  to the source Allocation Plan metadata digest.
- Runtime Allocation Request Manifest at
  `examples/runtime_allocation_request_manifest.py`, with golden evidence at
  `tests/golden/runtime_allocation_request_manifest/current_report.json`,
  exposing bounded future allocator requests without runtime handles.
- Runtime Allocation Admission at `examples/runtime_allocation_admission.py`,
  with schema at `schemas/runtime_allocation_admission_report.v0.schema.json`
  and golden evidence at
  `tests/golden/runtime_allocation_admission/current_report.json`, admitting
  only requests that match current Memory Budget evidence without runtime
  handles.
- Runtime Allocation Receipt at `examples/runtime_allocation_receipt.py`, with
  schema at `schemas/runtime_allocation_receipt_report.v0.schema.json` and
  golden evidence at
  `tests/golden/runtime_allocation_receipt/current_report.json`, recording
  deterministic dry-run allocation ledger entries without pointers or handles.
- Runtime Memory Planning Gate at `examples/runtime_memory_planning_gate.py`,
  with golden evidence at
  `tests/golden/runtime_memory_planning_gate/current_gate.txt`, rejecting stale
  Allocation Plan evidence whose source Buffer Lifetime digest does not match,
  stale Memory Budget evidence whose source Allocation Plan digest does not
  match, stale Allocation Request Manifest evidence whose source Allocation
  Plan or Memory Budget binding does not match, stale Allocation Admission
  evidence whose Request Manifest or Memory Budget binding does not match, and
  stale Allocation Receipt evidence whose Allocation Admission binding does not
  match.
- Systolic simulator proof at `examples/proof_of_systolic_execution.py`, with
  evidence goldens under `tests/golden/proofs/`,
  `tests/golden/hac_ir/`, `tests/golden/runtime_plans/`,
  `tests/golden/compiler_decisions/`, `tests/golden/execution_readiness/`, and
  `tests/golden/execution_traces/`.
- Systolic capability manifest at
  `examples/manifests/systolic_sim_backend.json` and manifest-loaded proof at
  `examples/systolic_manifest_path.py`, with deterministic golden evidence at
  `tests/golden/proofs/systolic_manifest_path.txt`.
- Proof-of-execution independent evidence goldens at
  `tests/golden/hac_ir/proof_of_execution.txt`,
  `tests/golden/runtime_plans/proof_of_execution.txt`, and
  `tests/golden/compiler_decisions/proof_of_execution.txt`.
- Objective Alpha proof readiness goldens at
  `tests/golden/execution_readiness/proof_of_abstraction.txt`,
  `tests/golden/execution_readiness/proof_of_reduction.txt`, and
  `tests/golden/execution_readiness/proof_of_softmax.txt`.
- Objective Alpha proof execution-trace goldens at
  `tests/golden/execution_traces/proof_of_abstraction.txt`,
  `tests/golden/execution_traces/proof_of_reduction.txt`, and
  `tests/golden/execution_traces/proof_of_softmax.txt`.
- Runtime Executor negative tests for input shape mismatch, non-`float64`
  inputs, non-finite inputs, and non-finite outputs.
- Runtime Executor negative tests for non-topological graph order, duplicate
  output tensor definitions, and external-input overwrite attempts.
- Runtime Executor negative tests for matmul dimension mismatch, elementwise
  output mismatch, unsupported elementwise kernels, reduction axis/output
  errors, scalar reduction output, and softmax axis/output errors.
- Triton source threat model that blocks direct source parsing and `@triton.jit`
  handling until parser budgets, negative tests, fuzzing, diagnostics, and
  sandboxing gates exist.
- Triton source preflight v0 with execution-free source budgets, negative
  tests, deterministic report golden, and no source-to-IR conversion.
- Triton source preflight fuzz/property corpus for arbitrary decoded bytes,
  invalid Unicode, seed combinations, bounded diagnostics, and known malicious
  source surfaces.
- Canonical Source Intent IR v0 as a data-only frontend contract with
  deterministic dump, negative hardware-leakage tests, and no metadata or
  compiler-lowering exit.
- Source Intent Intake v0 for schema-versioned plain-data construction of
  `SourceIntentModule`, with fail-closed unknown-key and source-text rejection
  plus deterministic frontend goldens.
- Machine-readable Source Intent JSON Schema at
  `schemas/source_intent.v0.schema.json` for external frontend authors.
- Source Intent Frontend Conformance fixtures with deterministic JSON report
  artifacts for external frontend authors that emit `source_intent.v0` plain
  data, including explicit public-return fixtures and rejected malformed return
  cases.
- Source Intent Frontend Conformance Gate at
  `examples/source_intent_frontend_conformance_gate.py`, with golden evidence at
  `tests/golden/frontend/source_intent_frontend_conformance_gate.txt` and CI
  coverage in the `python` workflow job.
- Machine-readable Source Intent Frontend Conformance report JSON Schema at
  `schemas/source_intent_frontend_conformance_report.v0.schema.json`.
- Source-To-Intent Parser Gate defining the required future parser RFC,
  budgets, accepted/rejected corpus, deterministic diagnostics, goldens,
  HAC-IR neutrality review, and conformance evidence before source text may
  create `source_intent.v0` plain data.
- Source-To-Intent Readiness report with deterministic blocked golden evidence
  for future parser proposals, now requiring Source Intent Frontend Conformance
  Gate evidence before source text can influence compiler artifacts.
- Source-To-Intent Parser Block Gate at
  `examples/source_to_intent_parser_block_gate.py`, with golden evidence at
  `tests/golden/frontend/source_to_intent_parser_block_gate.txt` and CI
  coverage in the `python` workflow job.
- Source-To-Intent Research Readiness at
  `examples/source_to_intent_research_readiness.py`, with golden evidence at
  `tests/golden/frontend/source_to_intent_research_readiness.json`, tracking
  complete proposal-readiness evidence while the default parser path remains
  blocked.
- Source-To-Intent Corpus Evidence at `examples/source_to_intent_corpus.py`,
  with fixtures under `tests/corpus/source_to_intent_parser/` and golden
  evidence at `tests/golden/frontend/source_to_intent_corpus_report.json`.
- Source-To-Intent Property Corpus at
  `examples/source_to_intent_property_corpus.py`, with golden evidence at
  `tests/golden/frontend/source_to_intent_property_corpus_report.json`.
- Source-To-Intent Parser Report at `examples/source_to_intent_parser_report.py`,
  with golden evidence at
  `tests/golden/frontend/source_to_intent_parser_report.json`.
- Source-To-Intent Research Parser at
  `examples/source_to_intent_research_parser.py`, with schema at
  `schemas/source_to_intent_research_parser_report.v0.schema.json`,
  deterministic golden evidence at
  `tests/golden/frontend/source_to_intent_research_parser.json`, and


  unsupported assignments, shape mismatches, and unknown shape manifest entries.
- Source-To-Intent Research Parser Conformance Gate at
  `examples/source_to_intent_research_parser_conformance_gate.py`, with golden
  evidence at
  `tests/golden/frontend/source_to_intent_research_parser_conformance_gate.txt`.
- Source-To-Intent Research Diagnostics at
  `examples/source_to_intent_research_diagnostics.py`, with schema at
  `schemas/source_to_intent_research_diagnostics_report.v0.schema.json`,
  deterministic golden evidence at
  `tests/golden/frontend/source_to_intent_research_diagnostics_report.json`,
  and source-free rejection reason IDs for accepted/rejected parser cases, including annotated-signature rejection.
- Source-To-Intent Research Preflight Bridge at
  `examples/source_to_intent_research_preflight_bridge.py`, with schema at
  `schemas/source_to_intent_research_preflight_bridge_report.v0.schema.json`,
  deterministic golden evidence at
  `tests/golden/frontend/source_to_intent_research_preflight_bridge.json`, and
  digest binding through Source-To-Intent Research Evidence Gate.
- Source-To-Intent Research Evidence Gate at
  `examples/source_to_intent_research_evidence_gate.py`, with deterministic
  golden evidence at
  `tests/golden/frontend/source_to_intent_research_evidence_gate.txt`, binding
  readiness, conformance, and diagnostics by SHA-256 digest.
- Source-To-Intent Research Execution Bridge at
  `examples/source_to_intent_research_execution_bridge.py`, with schema at
  `schemas/source_to_intent_research_execution_bridge_report.v0.schema.json`,
  deterministic golden evidence at
  `tests/golden/frontend/source_to_intent_research_execution_bridge.json`, and
  digest binding through Source-To-Intent Research Evidence Gate.
- Source-To-Intent Research Idiom Alignment at
  `examples/source_to_intent_research_idiom_alignment.py`, with schema at
  `schemas/source_to_intent_research_idiom_alignment_report.v0.schema.json`,
  deterministic golden evidence at
  `tests/golden/frontend/source_to_intent_research_idiom_alignment.json`, and
  digest binding through Source-To-Intent Research Evidence Gate.
- Source-To-Intent Research Proof Bundle at
  `examples/source_to_intent_research_proof_bundle.py`, with schema at
  `schemas/source_to_intent_research_proof_bundle_report.v0.schema.json`,
  deterministic golden evidence at
  `tests/golden/frontend/source_to_intent_research_proof_bundle.json`, and
  digest-only review binding for the current source-to-runtime research proof.
- Source-To-Intent Research Capability Claim at
  `examples/source_to_intent_research_capability_claim.py`, with schema at
  `schemas/source_to_intent_research_capability_claim_report.v0.schema.json`,
  deterministic golden evidence at
  `tests/golden/frontend/source_to_intent_research_capability_claim.json`, and
  a digest-only supported-claim boundary for the current bounded Universal
  Compute research slice.
- Source-To-Intent Research Capability Claim Gate at
  `examples/source_to_intent_research_capability_claim_gate.py`, with
  deterministic golden evidence at
  `tests/golden/frontend/source_to_intent_research_capability_claim_gate.txt`,
  exact evidence-ID binding for the thirteen claim-supporting artifacts, and
  CI-facing binding for the current supported claim boundary.
- Source-To-Intent Research Source Runtime Smoke at
  `examples/source_to_intent_research_source_runtime_smoke.py`, with schema at
  `schemas/source_to_intent_research_source_runtime_smoke_report.v0.schema.json`,
  deterministic golden evidence at
  `tests/golden/frontend/source_to_intent_research_source_runtime_smoke.json`,
  and digest binding through Source-To-Intent Research Evidence Gate and Proof
  Bundle.
- Source-To-Intent Research Kernel Ingress at
  `examples/source_to_intent_research_kernel_ingress.py`, with frontend API at
  `src/tuc/frontend/source_to_intent_research_kernel_ingress.py`, schema at
  `schemas/source_to_intent_research_kernel_ingress_e2e_report.v0.schema.json`,
  deterministic golden evidence at
  `tests/golden/frontend/source_to_intent_research_kernel_ingress.json`, and
  digest binding through Source-To-Intent Research Evidence Gate and Proof
  Bundle for realistic Triton module-shaped source buffers.
- Source-To-Intent Research Kernel Ingress Fixture Expansion adds
  `matmul_reduction` as a third accepted module-shaped case, with coverage in
  runtime matrix, runtime coverage policy, backend alignment, diagnostics,
  conformance, proof bundle, and evidence gates.
- Source-To-Intent Research Kernel Ingress Combined MVP Pipeline adds
  `mvp_pipeline` as a fourth accepted module-shaped case covering
  `matmul -> softmax -> reduction -> elementwise`, with a four-step trusted
  runtime sequence and coverage in runtime matrix, runtime coverage policy,
  backend alignment, diagnostics, conformance, proof bundle, and evidence
  gates.
- Source-To-Intent Research Kernel Ingress Runtime Matrix at
  `examples/source_to_intent_research_kernel_ingress_runtime_matrix.py`, with
  schema at
  `schemas/source_to_intent_research_kernel_ingress_runtime_matrix_report.v0.schema.json`,
  deterministic golden evidence at
  `tests/golden/frontend/source_to_intent_research_kernel_ingress_runtime_matrix.json`,
  backend-sequence and trace-step inventory for accepted Kernel Ingress cases,
  and binding through the Kernel Ingress Proof Bundle and focused Evidence
  Gate.
- Source-To-Intent Research Kernel Ingress Runtime Step Trace at
  `examples/source_to_intent_research_kernel_ingress_runtime_step_trace.py`,
  with schema at
  `schemas/source_to_intent_research_kernel_ingress_runtime_step_trace_report.v0.schema.json`,
  deterministic golden evidence at
  `tests/golden/frontend/source_to_intent_research_kernel_ingress_runtime_step_trace.json`,
  operation-level planned/executed backend trace metadata for accepted Kernel
  Ingress cases, and binding through the Kernel Ingress Proof Bundle, focused
  Evidence Gate, and Capability Claim.
- Source-To-Intent Research Kernel Ingress Runtime Evidence Bundle Index at
  `examples/source_to_intent_research_kernel_ingress_runtime_evidence_bundle_index.py`,
  with schema at
  `schemas/source_to_intent_research_kernel_ingress_runtime_evidence_bundle_index_report.v0.schema.json`,
  deterministic golden evidence at
  `tests/golden/frontend/source_to_intent_research_kernel_ingress_runtime_evidence_bundle_index.json`,
  digest-only bindings from accepted Kernel Ingress cases to standard Runtime
  Execution Evidence Bundle sections, and binding through the Kernel Ingress
  Proof Bundle, focused Evidence Gate, and Capability Claim.
- Source-To-Intent Research Kernel Ingress Runtime Output Closure Index at
  `examples/source_to_intent_research_kernel_ingress_runtime_output_closure_index.py`,
  with schema at
  `schemas/source_to_intent_research_kernel_ingress_runtime_output_closure_index_report.v0.schema.json`,
  deterministic golden evidence at
  `tests/golden/frontend/source_to_intent_research_kernel_ingress_runtime_output_closure_index.json`,
  digest-only bindings from accepted Kernel Ingress cases to Runtime Execution
  Output Closure, and binding through the Kernel Ingress Proof Bundle, focused
  Evidence Gate, and Capability Claim.
- Source-To-Intent Research Kernel Ingress Runtime Replay Verifier Index at
  `examples/source_to_intent_research_kernel_ingress_runtime_replay_verifier_index.py`,
  with schema at
  `schemas/source_to_intent_research_kernel_ingress_runtime_replay_verifier_index_report.v0.schema.json`,
  deterministic golden evidence at
  `tests/golden/frontend/source_to_intent_research_kernel_ingress_runtime_replay_verifier_index.json`,
  digest-only replay bindings from serialized Runtime Evidence Bundle and
  Output Closure reports, and binding through the Kernel Ingress Proof Bundle,
  focused Evidence Gate, and Capability Claim.
- Source-To-Intent Research Kernel Ingress Backend Equivalence at
  `examples/source_to_intent_research_kernel_ingress_backend_equivalence.py`,
  with schema at
  `schemas/source_to_intent_research_kernel_ingress_backend_equivalence_report.v0.schema.json`,
  deterministic golden evidence at
  `tests/golden/frontend/source_to_intent_research_kernel_ingress_backend_equivalence.json`,
  metadata-only `reference-cpu` baseline versus capability-selected
  `linear-sim`/`vector-sim` runtime equivalence evidence, and binding through
  the Kernel Ingress Proof Bundle, focused Evidence Gate, and Capability
  Claim.
- Source-To-Intent Research Kernel Ingress Backend Equivalence Shape Profiles
  at
  `examples/source_to_intent_research_kernel_ingress_backend_equivalence_shape_profiles.py`,
  with schema at
  `schemas/source_to_intent_research_kernel_ingress_backend_equivalence_shape_profiles_report.v0.schema.json`,
  deterministic golden evidence at
  `tests/golden/frontend/source_to_intent_research_kernel_ingress_backend_equivalence_shape_profiles.json`,
  metadata-only `reference-cpu` baseline versus capability-selected
  `linear-sim`/`vector-sim` equivalence evidence across `base` and
  `alternate` declared tensor shape profiles, reference-correctness digests
  for both placements, and binding through the Kernel Ingress Proof Bundle,
  focused Evidence Gate, and Capability Claim.
- Source-To-Intent Research Kernel Ingress Workload Scope at
  `examples/source_to_intent_research_kernel_ingress_workload_scope.py`,
  with schema at
  `schemas/source_to_intent_research_kernel_ingress_workload_scope_report.v0.schema.json`,
  deterministic golden evidence at
  `tests/golden/frontend/source_to_intent_research_kernel_ingress_workload_scope.json`,
  a digest-bound bridge from Kernel Ingress shape-profile evidence to
  diagnostic `workload_scope_report.v0` data, 20 bounded workload scopes, and
  native performance claims still blocked.
- Performance Proof Readiness now derives `performance_proof_rfc`,
  `performance_claim_threshold_policy`, and
  `performance_acceptance_criteria` from accepted, digest-pinned governance
  reports for every accepted Kernel Ingress workload scope, while benchmark
  artifacts, executable-surface review, and native performance claims remain
  separate gates.
- Performance Proof Readiness now derives current `workload_scope` and
  `planner_overhead_report` evidence from Kernel Ingress contracts: the
  shape-profile-derived workload scope must pass its contract, and the accepted
  MVP pipeline graph must produce a bounded planner-overhead report that keeps
  execution timing and break-even evidence blocked.
- Performance Proof Readiness now also derives `correctness_goldens`,
  `runtime_plan_goldens`, and `compiler_decision_report_goldens` from the
  deterministic Kernel Ingress golden, requiring the generated report to match
  the golden and each accepted case to expose the matching SHA-256 digest field.
- Performance Proof Readiness now derives `benchmark_report_schema` from the
  baseline benchmark report schema contract, requiring the schema to remain
  fail-closed, diagnostic-only, native-claim-blocked, and bound to the
  performance proof boundary.
- Performance Proof Readiness now derives `benchmark_report_artifacts` from a
  complete Benchmark Artifact Manifest over digest-pinned repository-golden
  descriptors for every required artifact kind, while artifact loading, timing
  validation, and native performance claims remain blocked.
- Performance Proof Readiness now derives `benchmark_methodology` from accepted
  Kernel Ingress workload scopes, requiring bounded measurement-policy entries
  while benchmark execution, raw timing samples, and benchmark artifacts remain
  missing.
- Performance Proof Readiness now derives `versioned_toolchain_environment`
  from a bounded Toolchain Environment Report over repository-controlled CI,
  dependency, Docker, compiler, and compose declarations with SHA-256 digests;
  host discovery, environment capture, and device inspection remain blocked.
- Performance Proof Readiness now derives `native_baseline_provenance` from
  bounded native baseline candidates for every accepted Kernel Ingress workload
  scope, while native reproduction, artifact digests, comparison evidence, and
  native performance claims remain blocked.
- Performance Proof Readiness now derives `native_baseline_comparison` from
  bounded comparison references for every accepted Kernel Ingress workload
  scope, while benchmark artifact loading, digest validation, timing
  comparison, and native performance claims remain blocked.
- Performance Proof Readiness now derives `break_even_workload_size` from
  bounded `estimated_not_validated` amortization entries for every accepted
  Kernel Ingress workload scope, while CI validation, evidence digests,
  benchmark artifact loading, timing comparison, and planner-benefit claims
  remain blocked.
- Performance Proof Readiness now derives `leaky_abstraction_report` from the
  accepted Kernel Ingress MVP pipeline, requiring contract-valid HAC-IR, no
  forbidden hardware-specific HAC-IR attributes, and performance facts assigned
  outside HAC-IR.
- Performance Proof Readiness now derives `executable_backend_security_review`
  from a complete Executable Backend Security Review Report over every tracked
  executable surface, with digest-bound threat-model, sandbox, budget,
  provenance, and negative-test metadata while execution permission and native
  performance claims remain blocked.
- Performance Proof Interpretation now records the post-readiness gate: current
  Kernel Ingress readiness is metadata-complete, but measurement interpretation
  artifacts are not supplied and native performance claims remain blocked.
- Planner Overhead Portfolio at `examples/planner_overhead_portfolio.py`, with
  schema at `schemas/planner_overhead_portfolio_report.v0.schema.json`,
  deterministic golden evidence at
  `tests/golden/proofs/planner_overhead_portfolio_report.json`, and
  documentation at `docs/PLANNER_OVERHEAD_PORTFOLIO.md`, now binds the
  diagnostic planner-overhead phase contract to all accepted Kernel Ingress
  research cases while omitting raw duration values and keeping execution,
  break-even, and native performance claims blocked.
- Source-To-Intent Research Kernel Ingress Runtime Coverage Policy at
  `examples/source_to_intent_research_kernel_ingress_runtime_coverage_policy.py`,
  with schema at
  `schemas/source_to_intent_research_kernel_ingress_runtime_coverage_policy_report.v0.schema.json`,
  deterministic golden evidence at
  `tests/golden/frontend/source_to_intent_research_kernel_ingress_runtime_coverage_policy.json`,
  required backend-sequence, terminal-output, trace-step, and runtime-digest
  coverage for accepted Kernel Ingress cases, and binding through the Kernel
  Ingress Proof Bundle and focused Evidence Gate.
- Source-To-Intent Research Kernel Ingress Runtime Backend Alignment at
  `examples/source_to_intent_research_kernel_ingress_runtime_backend_alignment.py`,
  with schema at
  `schemas/source_to_intent_research_kernel_ingress_runtime_backend_alignment_report.v0.schema.json`,
  deterministic golden evidence at
  `tests/golden/frontend/source_to_intent_research_kernel_ingress_runtime_backend_alignment.json`,
  trusted Runtime Executor conformance binding for `linear-sim` and
  `vector-sim`, and binding through the Kernel Ingress Proof Bundle and
  focused Evidence Gate.
- Source-To-Intent Research Kernel Ingress Boundary Budget at
  `examples/source_to_intent_research_kernel_ingress_boundary_budget.py`, with
  schema at
  `schemas/source_to_intent_research_kernel_ingress_boundary_budget_report.v0.schema.json`,
  deterministic golden evidence at
  `tests/golden/frontend/source_to_intent_research_kernel_ingress_boundary_budget.json`,
  budget overflow rejection evidence, and binding through the Kernel Ingress
  Proof Bundle for resource-exhaustion review.
- Source-To-Intent Research Kernel Ingress Rejection Coverage at
  `examples/source_to_intent_research_kernel_ingress_rejection_coverage.py`,
  with schema at
  `schemas/source_to_intent_research_kernel_ingress_rejection_coverage_report.v0.schema.json`,
  deterministic golden evidence at
  `tests/golden/frontend/source_to_intent_research_kernel_ingress_rejection_coverage.json`,
  diagnostics plus boundary-budget rejection coverage, including fail-closed
  import-preamble drift and annotated-signature coverage, and binding through the Kernel Ingress Proof
  Bundle.
- Source-To-Intent Research Kernel Ingress Conformance Gate at
  `examples/source_to_intent_research_kernel_ingress_conformance_gate.py`,
  with deterministic golden evidence at
  `tests/golden/frontend/source_to_intent_research_kernel_ingress_conformance_gate.txt`,
  reusable Source Intent Frontend Conformance coverage for accepted Kernel
  Ingress outputs and rejected Source Intent escape cases, and digest binding
  through Source-To-Intent Research Evidence Gate and Proof Bundle.
- Source-To-Intent Research Kernel Ingress Diagnostics at
  `examples/source_to_intent_research_kernel_ingress_diagnostics.py`, with
  frontend API at
  `src/tuc/frontend/source_to_intent_research_kernel_ingress_diagnostics.py`,
  schema at
  `schemas/source_to_intent_research_kernel_ingress_diagnostics_report.v0.schema.json`,
  deterministic golden evidence at
  `tests/golden/frontend/source_to_intent_research_kernel_ingress_diagnostics_report.json`,
  and digest binding through Source-To-Intent Research Evidence Gate and Proof
  Bundle for accepted/rejected module-shaped source diagnostics, including
  imports-after-kernel and annotated-signature rejection evidence.
- Source-To-Intent Research Kernel Ingress Idiom Alignment at
  `examples/source_to_intent_research_kernel_ingress_idiom_alignment.py`,
  with schema at
  `schemas/source_to_intent_research_kernel_ingress_idiom_alignment_report.v0.schema.json`,
  deterministic golden evidence at
  `tests/golden/frontend/source_to_intent_research_kernel_ingress_idiom_alignment.json`,
  digest binding through Source-To-Intent Research Evidence Gate and Proof
  Bundle, and scope binding from accepted Kernel Ingress outputs to covered
  Triton MVP idioms.
- Source-To-Intent Research Kernel Ingress Proof Bundle at
  `examples/source_to_intent_research_kernel_ingress_proof_bundle.py`, with
  schema at
  `schemas/source_to_intent_research_kernel_ingress_proof_bundle_report.v0.schema.json`,
  deterministic golden evidence at
  `tests/golden/frontend/source_to_intent_research_kernel_ingress_proof_bundle.json`,
  digest binding through Source-To-Intent Research Evidence Gate and global
  Proof Bundle, and one source-free review index for Kernel Ingress E2E,
  runtime-matrix, runtime-coverage-policy, runtime-backend-alignment,
  boundary-budget, rejection-coverage, diagnostics, conformance, and
  idiom-alignment evidence.
- Source-To-Intent Research Kernel Ingress Evidence Gate at
  `examples/source_to_intent_research_kernel_ingress_evidence_gate.py`, with
  deterministic golden evidence at
  `tests/golden/frontend/source_to_intent_research_kernel_ingress_evidence_gate.txt`,
  exact Kernel Ingress Proof Bundle digest binding, runtime-matrix binding,
  runtime-coverage-policy binding, runtime-backend-alignment binding, and
  digest binding through Source-To-Intent Research Evidence Gate and global
  Proof Bundle.
- Source Intent Intake fuzz/property corpus for arbitrary JSON-like values,
  unsupported schema versions, source-text escape attempts, backend hint
  escapes, and unknown tensor references.
- Source Intent Intake end-to-end frontend goldens proving schema-versioned
  plain data can flow through Source Intent IR, metadata intake, HAC-IR,
  runtime planning, and compiler decision reports without source parsing.
- Source Intent Metadata Conversion v0 for execution-free conversion from an
  already constructed `SourceIntentModule` into schema-versioned metadata, with
  frontend, HAC-IR, runtime-plan, and compiler decision-report goldens.
- Baseline benchmark harness that can run with or without CUDA.
- Schema-versioned diagnostic baseline benchmark report contract with explicit
  non-performance-proof markers.
- Diagnostic Planner Overhead Report for compiler/planner phase separation
  with execution timing and break-even claims still blocked.
- Diagnostic Break-Even Workload Size Report for planning-amortization metadata
  without raw timing samples or benchmark artifact loading.
- Diagnostic Leaky Abstraction Report for HAC-IR boundary review with
  hardware-specific performance facts assigned outside HAC-IR.
- Diagnostic Native Baseline Provenance Report for bounded native comparison
  candidate review without native execution or performance claims.
- Diagnostic Native Baseline Comparison Report for bounded comparison metadata
  between baseline and native benchmark artifacts without loading raw outputs.
- Diagnostic Benchmark Artifact Manifest Report for benchmark report inventory
  through bounded IDs, schema versions, digest status, and storage scopes.
- Diagnostic Workload Scope Report for operation-family, shape-profile,
  dtype-policy, problem-size, and correctness-reference boundaries.
- Diagnostic Benchmark Methodology Report for measurement clocks, warmup and
  iteration policy, statistic policy, isolation, outlier handling, and
  reproducibility policy.
- Diagnostic Toolchain Environment Report for versioned runtime, package,
  compiler, driver, container, and OS component inventory without host
  discovery.
- Diagnostic Executable Backend Security Review Report for future executable
  surfaces without approving execution.
- Diagnostic Performance Proof RFC Report for future native performance claim
  proposals, acceptance status, evidence links, security review IDs, and
  digests while keeping native performance claims blocked.
- Diagnostic Performance Claim Threshold Policy Report for future native
  performance threshold metadata while keeping measured performance claims
  blocked.
- Diagnostic Performance Acceptance Criteria Report for future native
  performance pass/fail metadata while keeping measured performance claims
  blocked.
- Performance Proof Boundary documenting that benchmarks are diagnostic until
  native baseline provenance, native baseline comparison, leaky-abstraction
  evidence, planner-overhead evidence, correctness goldens, and executable
  backend security review exist.
- Performance Proof Readiness report with deterministic metadata-complete golden
  evidence for the current Kernel Ingress proof slice, marking accepted
  governance metadata, workload scope, methodology, toolchain environment,
  native-baseline provenance/comparison metadata, leaky-abstraction,
  planner-overhead, break-even, correctness/runtime-plan/compiler-decision
  goldens, benchmark schema/artifact inventory, and executable backend security
  review evidence present while native performance claims remain blocked.
- Performance Proof Interpretation report with deterministic blocked golden
  evidence for the current post-readiness state, linking readiness to a separate
  measurement-interpretation gate.
- First native MLIR design spike.
- HAC-IR v0 dialect contracts for MVP operations and compiler attributes.
- HAC-IR semantic charter for compute intent, compiler facts, planning
  constraints, and forbidden backend details.
- HS-IR v0 contracts for backend assignments, produced layouts, and runtime-transfer summaries.
- Backend API v0.1 authoring guide for external prototype backends.
- Backend author certification checklist and negative-test template.
- Backend conformance fixtures for prototype operation semantics and diagnostics.
- External-style backend author path covering manifest loading, registry
  diagnostics, compiler planning, conformance, and trusted lowering.
- Specialized accelerator manifest path showing `device_sram` and `blocked`
  layout capability self-description without backend code execution.
- Manifest Claim Review for syntactically valid but overreaching specialized
  accelerator claims, including universal operation-family claims and
  noise/calibration claims without explicit error-budget boundaries.
- External backend author path gate that blocks manifests failing Manifest
  Claim Review before they can reach registry diagnostics or lowering.
- Backend Author Readiness report for a single pass/fail external-backend
  onboarding artifact built from bounded review evidence.
- Backend Author Evidence Gate for CI-facing manifest claim review and backend
  author readiness enforcement.
- Deterministic backend conformance report artifacts for reviewable backend
  author evidence.
- Backend capability schema guidance for error-budget, latency, energy,
  calibration, and noise assumptions.
- Capability-schema negative examples for invalid or misleading backend claims.
- Branch protection policy for `main` and expanded required CI smoke surface.
- Release artifact workflow with CycloneDX SBOM, SHA-256 checksums, wheel import
  and external-consumer checks, plus GitHub provenance/SBOM attestations.
- Deterministic Objective Delta data-only reproduction kit, installed-wheel
  replay receipt, release attestations, and explicit separation between
  maintainer self-reproduction and future independent evidence.
- Release governance policy with SHA-pinned release actions, release-action pin
  tests, and required GitHub/PyPI publishing controls.
- PyPI Trusted Publishing for 0.2.0 through protected `main`, the verified
  source tag, the original signed build and a separate `pypi` approval.
- CODEOWNERS-backed review policy for compiler, runtime, backend, governance,
  and release trust boundaries.
- Explicit backend capability registry for manifest-loaded planning
  data without plugin discovery or backend code execution.
- Pure-data backend support diagnostics that explain accepted and rejected
  operation/backend matches before partitioning.
- Compiler-level decision reports that connect backend support diagnostics to
  final runtime assignments.
- Golden compiler decision-report fixtures for proof and MVP graphs.
- Masterplan-aligned roadmap organized around proof phases instead of a
  compiler-centric implementation timeline.
- Proof-of-abstraction runtime plan is golden-tested independently from the
  full proof report.
- HAC-IR neutrality checklist and executable hardware-leakage guard.
- HAC-IR golden dump fixtures for proof and MVP graphs.
- Second Objective Alpha proof graph with `matmul -> reduction -> elementwise`
  correctness validation.
- Third Objective Alpha proof graph with `matmul -> softmax`, explicit axis
  validation, fallback planning, and correctness validation.
- Deterministic proof-report metadata visible in golden proof reports.
- Reviewer-facing proof artifact checklist and golden-file merge gate.
- Runtime manual override policy for future placement constraints before
  automatic global optimization.
- Schema-versioned runtime manual override v0 with fail-closed negative tests,
  compiler decision-report goldens, and runtime-plan goldens.
- Opt-in runtime candidate score diagnostics with runtime-plan and compiler
  decision-report goldens.
- Softmax operation-family planning contract for future nonlinear proof graphs,
  softmax HAC-IR goldens, runtime-plan goldens, and decision-report goldens.
- Softmax proof graph fixtures with full proof output, HAC-IR dump,
  runtime-plan dump, and compiler decision-report goldens.

### Phase Beta: HAC-IR Contract

Current focus:

- Preserve HAC-IR as the hardware-neutral compute-intent layer.
- Keep vendor-specific assumptions out of HAC-IR semantics.
- Use the HAC-IR semantic charter when deciding whether new facts belong in
  HAC-IR, HS-IR, capabilities, runtime plans, or backend contracts.
- Maintain deterministic HAC-IR proof and MVP dumps.
- Maintain negative tests for hardware-specific leakage into reserved `tuc.*`
  attributes.
- Use the reviewer-facing HAC-IR neutrality checklist for every attribute
  change.
- Use [Softmax operation-family planning](SOFTMAX_OPERATION_PLANNING.md) before
  accepting further softmax-specific HAC-IR changes or decomposition claims.

### Phase Gamma: Capability Framework

Current focus:

- Keep the portable Backend Integration Package v0 passing as the external
  author boundary: `docs/BACKEND_INTEGRATION_PACKAGE.md`,
  `examples/backend_integration_package.py`,
  `examples/backend_packages/external_vector.v0.json`,
  `schemas/backend_integration_package.v0.schema.json`,
  `schemas/backend_integration_package_report.v0.schema.json`,
  `tests/golden/backend_integration_package/external_vector_report.json`, and
  `rfcs/0282-backend-integration-package.md`.
- Keep Objective Gamma's installed-wheel boundary passing through
  `docs/OBJECTIVE_GAMMA_EXTERNAL_INTEGRATION.md`, `tuc.integration`,
  `tuc-backend-verify`, `integration/objective_gamma`, and
  `scripts/verify_external_backend_consumer.py`. The copied consumer must not
  import from repository source, examples, tests, or internal TUC modules.
- Keep Objective Delta's installed semantic boundary passing through
  `docs/OBJECTIVE_DELTA_INSTALLED_PORTABLE_COMPUTE.md`,
  `tuc.portable_compute`, `tuc-prove-portable-compute`,
  `integration/objective_delta`, and
  `scripts/verify_external_portable_compute_consumer.py`. The external source
  and package inputs must retain exact bounded identities, and API plus CLI
  reports must remain byte-identical.
- Preserve Objective Delta's separation between the external package source
  plan and fixed trusted simulator projection. A PASS must continue to require
  zero fallback, explicit layout conversion, independent reference
  correctness, and backend equivalence.
- Treat this as proof of capability and planning portability only; executable
  backend admission remains a separate blocked trust decision. Objective Delta
  adds trusted semantic execution evidence, not external package execution.

- Keep Backend Package Execution Admission passing as the only bridge from an
  external package plan to runtime execution. Its complete evidence set is
  `docs/BACKEND_PACKAGE_EXECUTION_ADMISSION.md`,
  `examples/backend_package_execution_proof.py`,
  `schemas/backend_package_execution_admission_report.v0.schema.json`,
  `schemas/backend_package_execution_proof_report.v0.schema.json`,
  `tests/golden/backend_package_execution/admission_report.json`,
  `tests/golden/backend_package_execution/proof_report.json`, and
  `rfcs/0283-backend-package-execution-admission.md`.
- Preserve both source and projected plan identities; do not describe trusted
  reference projection as external plugin, native, or physical execution.
- Keep Backend Package Execution Portfolio passing as the no-fallback,
  multi-package composition proof. Its complete evidence set is
  `docs/BACKEND_PACKAGE_EXECUTION_PORTFOLIO.md`,
  `examples/backend_package_execution_portfolio.py`,
  `examples/backend_packages/external_systolic.v0.json`,
  `schemas/backend_package_execution_portfolio_report.v0.schema.json`,
  `tests/golden/backend_integration_package/external_systolic_report.json`,
  `tests/golden/backend_package_execution_portfolio/proof_report.json`, and
  `rfcs/0284-multi-package-execution-portfolio.md`.
- Preserve exact package-set admission, disjoint operation authority, explicit
  layout conversion, and zero fallback assignments in this v0 proof.
- Keep Source Intent Backend Package Portfolio passing as the first joined
  frontend-to-external-capability proof. Its complete evidence set is
  `docs/SOURCE_INTENT_BACKEND_PACKAGE_PORTFOLIO.md`,
  `examples/source_intent_backend_package_portfolio.py`,
  `schemas/source_intent_backend_package_portfolio_report.v0.schema.json`,
  `tests/golden/frontend/source_intent_backend_package_portfolio_report.json`,
  and `rfcs/0285-source-intent-backend-package-portfolio.md`.
- Keep Triton Research Backend Package Portfolio passing as the fixed
  syntax-to-external-capability proof. Its complete evidence set is
  `docs/TRITON_RESEARCH_BACKEND_PACKAGE_PORTFOLIO.md`,
  `examples/triton_research_backend_package_portfolio.py`,
  `schemas/triton_research_backend_package_portfolio_report.v0.schema.json`,
  `tests/golden/frontend/triton_research_backend_package_portfolio_report.json`,
  and `rfcs/0286-triton-research-backend-package-portfolio.md`.

- Strengthen backend manifests, registry, diagnostics, and conformance fixtures.
- Keep backend onboarding capability-first and execution-free.
- Use the external-style backend author path as the reference for toy backend
  proposals.
- Store backend conformance evidence as deterministic review artifacts.
- Use compiler decision reports to inspect accepted and rejected backend
  candidates next to final assignments.
- Treat compiler decision-report fixtures as reviewable backend selection
  evidence.
- Keep capability-schema assumptions documented separately from HAC-IR and
  executable backend behavior.
- Keep invalid or misleading capability claims covered by examples and negative
  tests.
- Use Manifest Claim Review before accepting specialized accelerator manifests
  as planning evidence.
- Use Backend Author Readiness before treating an external backend author path
  as complete.
- Keep Backend Author Evidence Gate passing in CI before accepting backend
  onboarding changes.

### Phase Delta: Runtime Planning

Current focus:

- Keep operation placement explainable.
- Golden-test proof runtime plans independently from full proof reports.
- Use compiler decision reports as the bridge between support diagnostics and
  runtime placement.
- Golden-test compiler decision reports for proof and MVP graphs.
- Use [Runtime manual override policy](RUNTIME_OVERRIDE_POLICY.md) as the gate
  before schema-versioned placement overrides, candidate scoring, or automatic
  global optimization.
- Keep `RuntimeOverrideSet` operation-scoped, capability-bounded, inspectable,
  and separate from HAC-IR semantics.
- Use `CandidateScore` diagnostics as the review surface before adding richer
  transfer/noise-aware candidate scoring.
- Keep Runtime Candidate Score Evidence passing before accepting richer scoring
  components or changing candidate score semantics.
- Use Runtime Candidate Scoring Policy before changing comparator order or
  enabling noise, error-budget, calibration, or benchmark score inputs.
- Keep Runtime Candidate Scoring Conformance passing before changing runtime
  candidate comparator behavior.
- Keep Runtime Candidate Scoring Gate passing in CI before accepting richer
  candidate scoring behavior.
- Keep Runtime Planning Explanation and its Runtime Evidence Gate bindings
  passing before accepting new placement reasons, fallback/no-fallback
  semantics, movement-accounting fields, or planning-explanation artifact IDs.
- Use Runtime Buffer Lifetime before adding explicit buffer allocation plans,
  memory-pool behavior, or buffer-reuse claims.
- Use Runtime Allocation Plan before adding memory pools, device allocation,
  aliasing, or real allocator behavior.
- Use Runtime Memory Budget before accepting memory pools, device allocation,
  aliasing, or allocator behavior that can reserve runtime memory.
- Use Runtime Allocation Request Manifest before accepting memory pools, device
  allocation, aliasing, runtime handles, or allocator behavior that can reserve
  runtime memory.
- Use Runtime Allocation Admission before accepting memory pools, device
  allocation, aliasing, runtime handles, or allocator behavior that can admit
  runtime memory requests.
- Use Runtime Allocation Receipt before accepting memory pools, device
  allocation, aliasing, runtime handles, or allocator behavior that can record
  runtime allocation outcomes.
- Keep Runtime Memory Planning Gate and its Runtime Evidence Gate matrix
  binding passing in CI before accepting allocator,
  memory-pool, device-allocation, or aliasing changes.
- Keep Memory Budget reports bound to the Allocation Plan evaluated by the same
  gate invocation before accepting allocator, memory-pool, device-allocation, or
  aliasing changes.
- Keep Allocation Request Manifest reports bound to the Allocation Plan and
  Memory Budget evaluated by the same gate invocation before accepting
  allocator, memory-pool, device-allocation, runtime-handle, or aliasing
  changes.
- Keep Allocation Admission reports bound to the Request Manifest and Memory
  Budget evaluated by the same gate invocation before accepting allocator,
  memory-pool, device-allocation, runtime-handle, or aliasing changes.
- Keep Allocation Receipt reports bound to the Allocation Admission evaluated by
  the same gate invocation before accepting allocator, memory-pool,
  device-allocation, runtime-handle, or aliasing changes.
- Keep Allocation Plan reports bound to the Buffer Lifetime report evaluated by
  the same gate invocation before accepting allocator, memory-pool,
  device-allocation, or aliasing changes.
- Use Runtime HS-IR Plan Alignment before treating backend-specific HS-IR facts
  as practical execution evidence.
- Treat softmax decomposition as runtime/HS-IR planning evidence, not HAC-IR
  semantics.
- Use RFC 0212 before accepting runtime layout conversion behavior, hidden
  backend-local layout transitions, native layout converters, or real
  device-residency claims.

## Next

- RFCs 0313 through 0318 now cover bounded external I/O, core residency planning,
  eight placements of the fixed chain, native immutable fanout and fan-in. The
  fanout/fan-in stack is merged through PR #112. The RFC 0317 candidate
  and RFC 0318 native acceptance preserve distinct producer placements under
  a separately reviewed source and numerical contract. Preserve numerical,
  wrong-code, coverage and FMA
  evidence; keep default native admission blocked. Independent reproduction
  remains open.
- RFC 0319 adds a reusable bounded DAG artifact compiler and a separate
  twelve-case isolated C11 conformance workflow. Its PR #115 CPU conformance
  and full CI passed. Preserve previous native observations under their original
  source bindings. RFC 0320 implements the concrete shared CPU/CUDA wrapper,
  independent native validator and 36-profile corpus. Its CPU conformance and
  explicitly authorized physical matrix passed at source `cdb67d5`; see the
  [observed evidence](BOUNDED_DAG_NATIVE_EVIDENCE.md). All 36 profiles and 132
  exact fault controls passed, with original source/image binding preserved. General
  execution, dynamic shapes and performance remain closed.
- Preserve the RFC 0302 through RFC 0304 vertical slice as a fixed
  source-to-two-target proof. Its next generalization must contribute a new
  evidentiary dimension: independent provenance, a separately reviewed source
  program, another ISA, or another vendor. Syntax-only expansion does not
  strengthen the hardware-independent-interface claim.
- Preserve both checked-in physical observations and the bounded
  cross-architecture aggregate under RFCs 0300 and 0301. Seek an independently
  provenanced reproduction next. Any cross-vendor target, dynamic input,
  compiler-emitted kernel, normal-runtime integration, or performance
  experiment requires a successor decision; these results must not open
  `execute_graph()`, general native backends, runtime-generated artifacts, or
  performance claims.
- Runtime Materialized Heterogeneous Storage is implemented as an opt-in
  trusted simulator proof under RFC 0299. It must not be silently promoted into
  `execute_graph()` or used to reinterpret planning-only evidence as native
  memory behavior. Default-path or Runtime Evidence Gate promotion requires a
  separate migration decision, stable independent reproduction, and unchanged
  non-residency, non-native, and non-performance boundaries.
- Runtime Materialized Transfer is implemented as an opt-in trusted simulator
  proof. Do not reinterpret the accepted Transfer Evidence, Trace Index,
  Replay Verifier, or general Runtime Evidence Gate as materialized execution.
  Default-path or gate promotion requires a separate migration decision and
  must preserve the simulator-only, non-residency, and non-performance claim
  boundary.
- Runtime Materialized Layout Conversion is implemented as an opt-in trusted
  simulator proof. Do not silently promote it into `execute_graph()` or replace
  the accepted legacy Layout Conversion Trace artifacts. Default-path or
  Runtime Evidence Gate promotion requires a separate migration decision and
  must preserve the simulator-only, non-residency, and non-performance claim
  boundary.
- The isolated Source Ingestion Research Worker is complete as a non-admitting
  Linux prototype. A bounded realistic module now crosses a fixed `-I` worker
  with CPU, address-space, file-size, open-file, core-dump, request, response,
  and wall-clock controls; the parent revalidates Source Intent and completes
  the external Systolic/Vector package proof with reference correctness and
  backend equivalence. Evidence:
  `examples/isolated_source_ingestion_research_proof.py`,
  `schemas/isolated_source_ingestion_research_proof_report.v0.schema.json`, and
  `tests/golden/frontend/isolated_source_ingestion_research_proof_report.json`.
  Production admission remains closed; the next security escalation would be
  OS-level filesystem/network namespaces plus syscall filtering, not broader
  parser syntax.
- The OCI Source Ingestion Research Worker now completes that next isolation
  escalation for the current narrow research slice. Its dedicated container
  proves network and mount namespace isolation, no repository mount, read-only
  RootFS, zero capabilities, no-new-privileges, seccomp, non-root identity, and
  CPU/memory/PID/tmpfs bounds from observed runtime facts. The returned Source
  Intent digest matches the existing no-fallback Systolic/Vector vertical proof
  with reference correctness and backend equivalence. Dedicated read-only CI
  rebuilds and replays the proof. Published image provenance, independent
  security review, broader parser coverage, and production admission remain
  open.

- Real Triton integration remains the next credibility milestone. The current
  [Triton Integration Readiness](TRITON_INTEGRATION_READINESS.md) report at `examples/triton_integration_readiness.py` is now `ready` as data-only review evidence, [Real Triton Integration Admission Gate](REAL_TRITON_INTEGRATION_ADMISSION_GATE.md) at `examples/real_triton_integration_admission_gate.py` now binds readiness, external package conformance, and [Real Triton Integration Threat Model](REAL_TRITON_INTEGRATION_THREAT_MODEL.md) evidence by digest with schema `schemas/real_triton_integration_admission_gate_report.v0.schema.json`, [Source Ingestion Quarantine Gate](SOURCE_INGESTION_QUARANTINE_GATE.md) at `examples/source_ingestion_quarantine_gate.py` establishes the first dedicated surface gate with schema `schemas/source_ingestion_quarantine_gate_report.v0.schema.json`, [Package Import Sandbox Gate](PACKAGE_IMPORT_SANDBOX_GATE.md) at `examples/package_import_sandbox_gate.py` establishes the second dedicated surface gate with schema `schemas/package_import_sandbox_gate_report.v0.schema.json`, [Plugin Discovery Allowlist Gate](PLUGIN_DISCOVERY_ALLOWLIST_GATE.md) at `examples/plugin_discovery_allowlist_gate.py` establishes the third dedicated surface gate with schema `schemas/plugin_discovery_allowlist_gate_report.v0.schema.json`, [Triton JIT Execution Sandbox Gate](TRITON_JIT_EXECUTION_SANDBOX_GATE.md) at `examples/triton_jit_execution_sandbox_gate.py` establishes the fourth dedicated surface gate with schema `schemas/triton_jit_execution_sandbox_gate_report.v0.schema.json`, [Device Access Sandbox Gate](DEVICE_ACCESS_SANDBOX_GATE.md) at `examples/device_access_sandbox_gate.py` establishes the fifth dedicated surface gate with schema `schemas/device_access_sandbox_gate_report.v0.schema.json`, [Generated Artifact Quarantine Gate](GENERATED_ARTIFACT_QUARANTINE_GATE.md) at `examples/generated_artifact_quarantine_gate.py` establishes the sixth dedicated surface gate with schema `schemas/generated_artifact_quarantine_gate_report.v0.schema.json`, [Native Backend Execution Security Gate](NATIVE_BACKEND_EXECUTION_SECURITY_GATE.md) at `examples/native_backend_execution_security_gate.py` establishes the seventh dedicated surface gate with schema `schemas/native_backend_execution_security_gate_report.v0.schema.json`, and [Real Triton Surface Gate Completion](REAL_TRITON_SURFACE_GATE_COMPLETION.md) at `examples/real_triton_surface_gate_completion.py` binds the full perimeter with schema `schemas/real_triton_surface_gate_completion_report.v0.schema.json`; admission remains blocked because every current surface gate is non-admitting and still requirements-only: source ingestion remains quarantine-only, package import remains sandbox-requirements-only, plugin discovery remains allowlist-requirements-only, Triton JIT remains sandbox-requirements-only, device access remains sandbox-requirements-only, generated artifacts remain quarantine-requirements-only, and native backend execution remains security-requirements-only.
- Future Triton idiom coverage should enter through the schema-versioned
  metadata intake contract and
  [Triton Idiom Coverage Report](TRITON_IDIOM_COVERAGE_REPORT.md) before any
  source parser or `@triton.jit` handling is accepted.
- General source parser work must satisfy
  [Triton Source Threat Model](TRITON_SOURCE_THREAT_MODEL.md) before it can
  produce metadata, HAC-IR, runtime-plan, or decision-report artifacts.
- Source preflight is allowed only as a diagnostic boundary; future canonical
  source-intent IR must remain disconnected from lowering until fuzzing and
  golden review evidence exist.
- Source preflight fuzzing is now the baseline seed set; Source Intent IR v0
  can be built from schema-versioned plain data and can convert to metadata
  only through separate reviewed adapters. The explicit research parser may
  emit `source_intent.v0` plain data for its narrow accepted subset, but any
  broader source-text-to-intent work must add its own corpus, source-intent
  goldens, deterministic diagnostics, and security review before expansion.
- External frontend proposals should provide a Source Intent Frontend
  Conformance report matching the report schema and pass Source Intent Frontend
  Conformance Gate before maintainers consider any source-text parser or
  frontend package integration.
- Default source-to-intent parser intake remains blocked by
  [Source-To-Intent Parser Gate](SOURCE_TO_INTENT_PARSER_GATE.md); the accepted
  research parser is explicit-only and must not become a compiler shortcut.
- Add future parser syntax only after each new Source Intent semantic attribute
  has its own intake, metadata-conversion, conformance, and golden evidence.
- Extend Source-To-Intent Research Diagnostics with source-free accepted and
  rejected cases before any parser syntax expands beyond the current research
  subset.
- Future parser proposals must pass
  [Source-To-Intent Readiness Report](SOURCE_TO_INTENT_READINESS.md) before
  source text can influence compiler artifacts.
- Future softmax decomposition only after runtime/HS-IR planning evidence,
  capability diagnostics, and proof goldens stay inspectable.
- Candidate scoring only after transfer/noise-aware models are stable and its
  decisions can be explained next to manual override effects.
- Native performance claims remain blocked until a separate performance proof
  proposal interprets accepted measurement artifacts under the
  [Performance Proof Boundary](PERFORMANCE_PROOF_BOUNDARY.md); a passing
  [Performance Proof Readiness Report](PERFORMANCE_PROOF_READINESS.md) and
  [Performance Proof Interpretation Report](PERFORMANCE_PROOF_INTERPRETATION.md)
  are necessary metadata, not the proof itself.
- Noise/error-budget score components only after those models are documented
  outside HAC-IR semantics and covered by goldens.
- Maintainer teams or organization-backed owner groups before broad external
  contribution.
- Backend Plugin Lifecycle Policy now supplies the plugin lifecycle RFC and
  blocking policy. Backend Plugin Sandbox Model supplies the accepted
  data-only sandbox model, Backend Plugin Artifact Provenance supplies accepted
  digest-bound provenance, and Backend Plugin Resource Budget supplies accepted
  static budget evidence, and Backend Plugin Fuzz Negative Tests supplies
  accepted deterministic rejection evidence, and Backend Plugin Maintainer
  Approval supplies accepted proposal-gate evidence. Executable backend
  discovery, artifact execution, or native plugin ABI still require a separate
  implementation RFC and policy change.
- Runtime Layout Conversion Evidence is now graph-scoped required Runtime
  Evidence Matrix and Runtime Evidence Gate evidence for
  `runtime_mixed_backend_equivalence`, backed by Gate Readiness, Digest
  Binding, and Gate Promotion Policy artifacts.

## Runtime Allocation Reconciliation

- Runtime Allocation Reconciliation at `examples/runtime_allocation_reconciliation.py`, schema at `schemas/runtime_allocation_reconciliation_report.v0.schema.json`, and golden at `tests/golden/runtime_allocation_reconciliation/current_report.json` now reconcile Admission and Receipt before any allocator handle or memory address surface exists.
