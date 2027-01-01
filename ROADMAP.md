# TUC Roadmap

## Strategic Priority

The [TUC Master Plan](TUC_MASTER_PLAN.md) leads this roadmap.

**M0–M4 are complete.** M0–M3 cover [TUC 0.2.0](https://pypi.org/project/tuc/0.2.0/).
In [#159](https://github.com/kirchherr/TUC/pull/159), the project
validated a new backend package and reproduced its compiler assignments
using the installed wheel without changing TUC core.
[RFC 0346](rfcs/0346-project-controlled-backend-validation.md) sets
the acceptance criteria. The [author kit](integration/backend_author/README.md)
from [#158](https://github.com/kirchherr/TUC/pull/158) records
[two planning limits](docs/evidence/BACKEND_AUTHOR_020.md).
The [project review](docs/evidence/PROJECT_BACKEND_020.md) records two
clean installations. Independent authorship remains unverified and optional.

For M4, the [two CPU runs](docs/evidence/CPU_ISA_0347.md) matched the same
32 projection bytes and 32 ReLU bytes on x86-64 and AArch64.
[RFC 0347](rfcs/0347-cpu-isa-comparison.md) limits this result to one
fixed C11 workload. The installed runtime still targets Linux x86-64.
M5 is next. Agree on a benchmark protocol before collecting timings.

[PR #150](https://github.com/kirchherr/TUC/pull/150) recorded the reviewed
[0.2.0 candidate](docs/evidence/RESEARCH_CANDIDATE_9FB35EF.md) from protected
source `9fb35ef`. [PR #151](https://github.com/kirchherr/TUC/pull/151)
completed [project-controlled Linux validation](docs/evidence/PROJECT_REPRODUCTION_9FB35EF.md).
[PR #152](https://github.com/kirchherr/TUC/pull/152) recorded the release
procedure. [PR #153](https://github.com/kirchherr/TUC/pull/153) restricted the
[host and image scope](docs/evidence/RELEASE_HOST_9FB35EF.md) to the tested
CPU model path. [PR #154](https://github.com/kirchherr/TUC/pull/154) enabled
the [verified transfer on protected main](https://github.com/kirchherr/TUC/actions/runs/50071408123).
The [publisher dry run](https://github.com/kirchherr/TUC/actions/runs/50260684585)
passed after [PR #155](https://github.com/kirchherr/TUC/pull/155). The owner
accepted the [original distributions](docs/release/release-notes.md) in
[PR #156](https://github.com/kirchherr/TUC/pull/156). The
[protected deployment](https://github.com/kirchherr/TUC/actions/runs/50807286787)
published the two files from [v0.2.0](https://github.com/kirchherr/TUC/tree/v0.2.0).
TUC [verified both PyPI downloads and their signatures](docs/release/release-notes.md#publication-and-verification).
No independent reproduction is claimed. The [completion plan](docs/PROJECT_COMPLETION_PLAN.md)
applies [RFC0343](rfcs/0343-acceptance-led-roadmap.md) with the 0.2.0
amendment in [RFC0344](rfcs/0344-project-controlled-release-validation.md).

| Order | Milestone | Exit requirement |
| --- | --- | --- |
| M0 | Prepare and freeze the candidate | Resolve findings, verify actual CI/review/publishing controls, record exact candidate/artifact identities and passing required checks. |
| M1 | Project validation for 0.2.0 | Review a fresh project run of the supplied wheel, host observations, core/session/CLI results, offline audits and limitations. |
| M2 | Reviewed research release | Publish the accepted candidate with protected release approval, checksums, SBOM, verified provenance and explicit scope. |
| M3 | Project backend integration for 0.2.0 | Review a new data-only package, its negative cases, compiler assignments, effort and byte-identical replay in a second clean installation. No core changes. |
| M4 | Distinct physical portability | A dedicated reviewed experiment proves one bounded neutral workload on another vendor or ISA. |
| M5 | Performance evidence | Existing performance gates accept methodology, overhead, native comparison and interpreted measurements. |
| M6 | Organizational pilot | An outside organization accepts a real declared workload, supported interfaces, operation/admission criteria and recorded integration effort. |

M5 and M6 remain open. New feature proposals must identify
what evidence of hardware independence they will supply.

## Implemented model path and evidence

The following increments record implementation and their original claim
boundaries. The milestone table above sets current priorities.

Merged implementation: [portable model application CLI](docs/BOUNDED_MODEL_APPLICATION_CLI.md),
RFC0342, exposes capability declarations, portable bundle/request creation and
explicit single/batch CPU execution through one installed command. Complete
batch validation precedes build reuse; results publish after cleanup.
[PR #140](https://github.com/kirchherr/TUC/pull/140) and the
[retained merged-source observations](docs/evidence/BOUNDED_MODEL_APPLICATION_3324F72.md)
record installed execution, numerical audit and clean workspaces.

Merged implementation: [reusable model application sessions](docs/BOUNDED_MODEL_APPLICATION_SESSION.md),
RFC0341, reuses one explicit CPU build for bounded requests against a fixed
portable model context. Per-request validation, cumulative budgets and terminal
failure cleanup remain explicit. [PR #139](https://github.com/kirchherr/TUC/pull/139)
and the retained session observation establish project-controlled validation;
independent acceptance remains open.

The [bounded model application acceptance handoff](docs/BOUNDED_MODEL_APPLICATION_HANDOFF.md)
records the merged model-to-CPU path and provides a deterministic offline
audit distribution with CI verification. For 0.2.0, M1 uses the exact
supplied package and records the project as the operator.

Current implementation: [Explicit Bounded Model Application Runtime](docs/BOUNDED_MODEL_APPLICATION_RUNTIME.md),
RFC 0340, executes fully validated model requests through the existing isolated
Linux C11 boundary, retaining request-bound checked output data. The frame
method shares all named-input runtime controls. The installed Linux job
and separate standard-library audit passed at `59ad813` for three contexts,
18 bit-exact scalar comparisons and four rejection controls. Original evidence
is retained; independent organizational reproduction remains open.

Current implementation: [Bounded Model Application Protocol Bridge](docs/BOUNDED_MODEL_APPLICATION.md),
RFC 0339, admits fully validated portable requests to the existing C11 binary
application protocol and binds checked responses/public output bits back to
model, bundle and request identities. CUDA/mixed plans reject. All operations
remain inert; synthetic consumer responses prove protocol consistency only.
Native execution provenance and independent numerical comparison remain a
separate runtime evidence obligation.

Current implementation: [Portable Bounded Model Artifact Requests](docs/BOUNDED_MODEL_ARTIFACT_REQUEST.md),
RFC 0338, bind concrete variable FP32 inputs and fixed parameters to the exact
model bundle and capability plan. Canonical requests preserve tensor positions
and bits, enforce byte and combined-element budgets, and support independent
inspection plus full original-context validation. CPU, CUDA and mixed-plan
consumer evidence remains data-only. The next application boundary must bind
execution outputs to these request identities under explicit runtime authority.

Current implementation: [Portable Bounded Model Artifact Bundles](docs/BOUNDED_MODEL_ARTIFACT_BUNDLE.md),
RFC 0337, serialize the existing fixed-parameter model, capability-selected
inert artifacts, public bindings and decision evidence into one canonical,
bounded JSON envelope. Independent inspection checks structure and hashes;
validation binds the envelope back to the original model and capabilities.
The API grants no filesystem, compiler, runtime, plugin, device, network,
subprocess or generated-code execution authority.

Current implementation: [Capability-Planned Bounded Model Artifacts](docs/BOUNDED_MODEL_ARTIFACTS.md),
RFC 0336, carries an existing fixed-parameter model into the bounded Source
Intent compiler. It binds parameters, variable inputs, public outputs,
capability-driven placement and inert C11/CUDA artifact identities without
compiling or executing generated code.

Current implementation: [Python CPU model sessions](docs/BOUNDED_CPU_MODEL_SESSION.md),
RFC 0334, reuse one explicit build for later validated inputs with per-call results.
Sessions enforce request and cumulative element budgets, close on execution failure,
and retain the existing per-request native isolation.
[Installed CI](https://github.com/kirchherr/TUC/actions/runs/36570752112) passed at
`f4dbcc9`: 239 tests, four sessions, 21 successful calls, 42 output comparisons
and 17 stable-context checks. Original evidence and independent NumPy audit are
retained. [PR #131](https://github.com/kirchherr/TUC/pull/131) merged into
`main` at `71a0d76` on 2026-09-29 after 55 successful checks and one expected
skip; no performance or resident-weight claim is made.

Current evidence work: [Bounded Model Session Audit](docs/BOUNDED_MODEL_SESSION_AUDIT.md),
RFC 0335, replaces the private one-off audit with a committed standard-library-only
reimplementation. It recomputes three model identities, 21 request identities and
42 scalar results from the immutable receipt without importing TUC or NumPy and
without native execution. This improves external reviewability but is still
same-maintainer evidence, not independent organizational reproduction.

Current implementation: [Reusable CPU models](docs/BOUNDED_CPU_MODEL.md), RFC 0333,
packages an existing neutral graph and fixed FP32 parameters as bounded data.
Single and batch commands accept only remaining inputs; model identities bind
parameters while expanded requests retain the original program/request/batch
identities. [Installed CI](https://github.com/kirchherr/TUC/actions/runs/35886433476)
passed at `8e1484a`: 758 tests, seven model packs, thirteen single runs, six
two-request batches and 110 output checks. Original observations and independent
audit details are retained. [PR #130](https://github.com/kirchherr/TUC/pull/130)
merged into `main` at `a85e99a` on 2026-09-29; complete CI was still running when
the merge was observed.

Current implementation: [Bounded CPU Scaling](docs/BOUNDED_CPU_SCALING.md),
RFC 0332, admits compact right-hand factors for vector/matrix multiplication
and per-column feature calibration. Scaled attention and calibrated classifiers
compose through source conversion, checked C11 and the existing batch CLI.
Equal-shape graphs retain their original program identities.
[Installed/static/sanitizer CI](https://github.com/kirchherr/TUC/actions/runs/35826990657)
passed at `d09d325`: 1,383 tests, six conversions, fifteen individual/batch results,
82 output comparisons and 118 native rejections per build. Original evidence is
retained. [PR #129](https://github.com/kirchherr/TUC/pull/129) merged into `main`
at `02e541a` after 51 successful checks and one expected skip.

Current implementation: [Bounded CPU Softmax](docs/BOUNDED_CPU_SOFTMAX.md),
RFC 0331, carries existing row-Softmax intent through the bounded CPU path.
Affine classifiers and unscaled Matmul/Softmax/Matmul attention graphs compose
with existing operations and batch execution. A separate numerical contract
checks every rounded intermediate and defines fixed-corpus comparison tolerances.
[Installed/static/sanitizer CI](https://github.com/kirchherr/TUC/actions/runs/35694760750)
passed at `a69b5fb`: 1,153 tests, six conversions, fifteen individual/batch results,
106 numerical comparisons and 108 native rejections per build. Original evidence
is retained. [PR #128](https://github.com/kirchherr/TUC/pull/128) merged into
`main` at `7501cb7` after 49 successful checks and one expected skip; the complete
test suite passed 6,981 tests with two skips.

Current implementation: [Bounded CPU Batch Applications](docs/BOUNDED_CPU_BATCH.md),
RFC 0330, reuses one explicit CPU build for up to sixteen validated input sets.
Shared weights, ordered request identities and bounded result publication make
the existing Linear/Gating graph path useful for multiple datasets. The native
protocol and per-request isolation remain unchanged.
[Installed validation](https://github.com/kirchherr/TUC/actions/runs/35609641378)
passed at `c82d48d`: seven batches, 21 ordered results, 96 FP32 checks and eight
rejection controls. [PR #127](https://github.com/kirchherr/TUC/pull/127) merged
into `main` at `305ec88` after final CI passed with 6,762 tests and two skips.

Current implementation: [Bounded CPU Gating](docs/BOUNDED_CPU_GATING.md),
RFC 0329, adds exact-shape elementwise products to the existing CPU path.
Seven/eight-operation ReLU-gated MLPs combine two Linear branches and an output
projection. [Installed FP32 and ASan/UBSan validation](https://github.com/kirchherr/TUC/actions/runs/35589963541)
passed at `ce70446`; final CI and owner review remain required.

Underlying implementation: [Bounded CPU Linear](docs/BOUNDED_CPU_LINEAR.md),
RFC 0328, accepts row-major `[N,K]` weights directly through a neutral
right-transposed Matmul mode. Affine and MLP graphs keep their physical input
arrays unchanged. [Installed FP32 and ASan/UBSan validation](https://github.com/kirchherr/TUC/actions/runs/35569935472)
passed at `b0085167`; final-revision CI and owner review remain required.

Underlying implementation: [Bounded CPU Add/Bias](docs/BOUNDED_CPU_ADD_BIAS.md),
RFC 0327, extends source/JSON-to-CPU with same-shape addition and right-hand
row bias for affine projections, residual sums and a small MLP. Installed
FP32 conformance and ASan/UBSan validation are required before acceptance.

Underlying source interface: [Bounded Source-to-CPU Bridge](docs/BOUNDED_CPU_SOURCE.md),
RFC 0326, converts supported caller-owned source through the isolated parser
worker to checked graph JSON for the existing CPU application. Installed native
execution is observed at `1da2276`; acceptance still requires final revision CI
and owner review. General source/default
parser admission and CUDA execution remain separate.

Underlying interface: [Bounded CPU JSON CLI](docs/BOUNDED_CPU_JSON_CLI.md),
RFC 0325, accepts caller-owned graph and tensor JSON through installed inspect/run
commands. It validates bounded data before delegating to the
[CPU application API](docs/BOUNDED_CPU_APPLICATION.md), RFC 0324. Installed native
conformance covers branching/fanin graphs and shape variants with independent
references. Acceptance requires observed CI and owner review for the revision.

Underlying implementation: [Bounded C11 Graph Entrypoint](docs/BOUNDED_C11_ENTRYPOINT.md),
RFC 0323, emits one reusable checked C function for a complete bounded CPU graph.
It owns intermediate storage and scheduling, validates caller buffers and checks
each rounded FP32 operation before publishing outputs. An installed-wheel client
links two emitted graphs and exercises static/sanitized calls and rejection paths.
Acceptance requires observed conformance CI and owner review for the exact revision.

Underlying validation slice: [Installed Source Intent C11 Conformance](docs/INSTALLED_SOURCE_C11_CONFORMANCE.md),
RFC 0322, carries RFC 0321's application through an externally installed wheel
into an isolated static/sanitized CPU test. The fixed corpus, all public returns
and thirteen fault variants are bound to the emitted context and wheel digest.
Acceptance requires observed conformance CI and owner review; general runtime
admission and earlier CPU/GPU evidence are unchanged.

Current implementation: [Public Bounded Source Intent Compiler](docs/BOUNDED_SOURCE_COMPILER.md),
RFC 0321, gives installed applications one bounded data-only API for their own
Source Intent graphs, capability-based planning and C11/CUDA source artifacts.
Explicit public I/O and full-result revalidation preserve source and backend
bindings. A standalone wheel consumer exercises a new branching graph without
granting native execution admission.

Underlying [Bounded DAG Artifact Compiler](docs/BOUNDED_DAG_COMPILER.md),
RFC 0319, replaces topology-specific source emission with a shared bounded
HAC-IR/partition-to-C11/CUDA API. Four graph families and three static shapes
exercise it, including a DAG with two Matmul joins and two public outputs.
An isolated twelve-case C11 conformance workflow complements independent
Python reference tests. Physical execution uses the separately reviewed
RFC 0320 boundary below; ordinary runtime admission remains closed.

[RFC 0320's shared native worker](docs/BOUNDED_DAG_NATIVE_WORKER.md) now validates
36 fixed CPU/GPU/mixed profiles from these artifacts, with one event validator,
owned slot management and separate planned/validation transfer accounting.
Its CPU sanitizer/mutation workflow and the separately authorized physical
matrix passed. [Observed evidence](docs/BOUNDED_DAG_NATIVE_EVIDENCE.md) binds all
36 profiles and 132 fault controls to the exact executed source and image.
Changed payloads still require fresh source-bound authorization.

Earlier completed experiment: [Bounded Native Fan-In](docs/BOUNDED_NATIVE_FANIN.md),
RFC 0318, passes C11 and six same-image physical CPU/GPU profiles on 2026-09-17.
Two separately placed ReLU producers feed a Matmul join and row Sum, preserving
the RFC 0317 source, numerical contract and HAC-IR. Each profile passes 363
scalar checks; the matrix totals 2178 checks, 132 CPU calls and 132 GPU calls.
All 179 fault controls and two invalid selectors reject. C11 ASan/UBSan and
16032 native contract-field bitflip rejections pass. Thirty-seven new bounded
metadata files retain the actual receipts. Prior fanout/placement evidence and
candidate fixtures remain intact; core code/defaults are unchanged.
Independent reproduction remains open. Dynamic shapes, arbitrary-input
correctness, general native admission and performance stay blocked.
Producers execute sequentially; concurrent scheduling is not established.

TUC is **The Universal Compute**. The compiler pipeline is an implementation
tool inside TUC, not the project's identity.

The roadmap answers one question:

```text
How do we prove that compute intent can flow through a hardware-independent
interface into capability-driven runtime planning and correct execution?
```

Roadmap items are accepted when they strengthen at least one of the strategic
assets:

- HAC-IR as hardware-neutral compute intent.
- Backend capability descriptions as hardware self-description.
- Runtime planning as explainable placement and movement reasoning.
- Open integration as the path for future hardware vendors.

## Roadmap Rules

Before any roadmap item is accepted, ask:

1. Does this increase hardware independence?
2. Does this strengthen or protect HAC-IR?
3. Would a future hardware vendor benefit from this without changing TUC core?
4. Can the result be inspected, tested, and reproduced?
5. Does it avoid new compiler attack surfaces such as plugin discovery, dynamic
   imports, subprocess execution, or generated-artifact execution?

If the answer to the first question is no, the item is not core roadmap work.

## Non-Goals For Version 1

- No complete Triton fork.
- No production CUDA, HIP, photonic, or neuromorphic backend.
- No performance-parity claim against vendor libraries.
- No native performance parity claim before
  [Performance Proof Boundary](docs/PERFORMANCE_PROOF_BOUNDARY.md) is
  satisfied and
  [Performance Proof Readiness Report](docs/PERFORMANCE_PROOF_READINESS.md)
  passes.
- No auto-discovery or execution of third-party backend plugins.
- No arbitrary PyTorch model support.
- No native parser, native MLIR dialect, or executable artifact path without a
  dedicated security RFC, fuzzing plan, and sandboxing model.

## Proof Ladder

Each phase maps to the proof ladder from the master plan.

| Level | Meaning | TUC Evidence |
| --- | --- | --- |
| 0 | Architecture | Master plan, RFCs, documented boundaries |
| 1 | Prototype | In-repository Python implementation |
| 2 | Proof | Working example with correct result |
| 3 | Validation | Reproducible tests and separately attributable reproduction results |
| 4 | Integration | Installed extension contract and project validation in M3. Independent authorship requires its own evidence. |
| 5 | Adoption | Attributable organizational use within an accepted scope |

Evidence levels apply to a named boundary. Existing golden tests and installed
same-project consumers establish their engineering contracts. Independent
validation still needs a separately controlled run. Project M1 alone cannot
grant it. M3 records who designed the package. M6 still requires an
outside organization to accept a real workload.

## Phase Alpha: Smallest Unarguable Proof

Status: bounded research proofs established; independent validation and
performance remain separate exit requirements.

Purpose: prove the central claim before expanding scope.

Target:

```text
Graph
    ->
HAC-IR
    ->
Runtime Planning
    ->
Backend A
    ->
Backend B
    ->
Correct Result
```

Required artifacts:

- `examples/proof_of_abstraction.py`
- `examples/proof_of_reduction.py`
- `examples/proof_of_softmax.py`
- `examples/proof_of_execution.py`
- `examples/proof_of_systolic_execution.py`
- `examples/systolic_manifest_path.py`
- `examples/runtime_backend_equivalence.py`
- `examples/runtime_backend_equivalence_portfolio.py`
- `examples/runtime_backend_equivalence_portfolio_policy.py`
- `examples/runtime_vector_backend_equivalence.py`
- `examples/runtime_mixed_backend_equivalence.py`
- `examples/runtime_hs_ir_plan_alignment.py`
- `examples/runtime_transfer_evidence.py`
- `examples/runtime_transfer_trace_index.py`
- `examples/runtime_transfer_trace_replay_verifier.py`
- `examples/runtime_backend_equivalence_transfer_binding.py`
- `examples/runtime_layout_conversion_trace_index.py`
- `examples/runtime_layout_conversion_trace_replay_verifier.py`
- `examples/runtime_backend_equivalence_layout_binding.py`
- `tests/golden/proofs/proof_of_abstraction.txt`
- `tests/golden/proofs/proof_of_reduction.txt`
- `tests/golden/proofs/proof_of_softmax.txt`
- `tests/golden/proofs/proof_of_execution.txt`
- `tests/golden/proofs/proof_of_systolic_execution.txt`
- `tests/golden/proofs/systolic_manifest_path.txt`
- `tests/golden/runtime_backend_equivalence/current_report.json`
- `tests/golden/runtime_backend_equivalence/vector_sim_report.json`
- `tests/golden/runtime_backend_equivalence/mixed_accelerators.json`
- `tests/golden/runtime_backend_equivalence/portfolio_report.json`
- `tests/golden/runtime_backend_equivalence/portfolio_policy_report.json`
- `tests/golden/runtime_hs_ir_plan_alignment/mixed_report.json`
- `tests/golden/runtime_transfer_evidence/current_report.json`
- `tests/golden/runtime_transfer_trace_index/current_report.json`
- `tests/golden/runtime_transfer_trace_replay_verifier/current_report.json`
- `tests/golden/runtime_backend_equivalence_transfer_binding/current_report.json`
- `tests/golden/runtime_layout_conversion_trace_index/current_report.json`
- `tests/golden/runtime_layout_conversion_trace_replay_verifier/current_report.json`
- `tests/golden/runtime_backend_equivalence_layout_binding/current_report.json`
- `tests/golden/execution_traces/proof_of_execution.txt`
- `docs/PROOF_OF_ABSTRACTION.md`
- `docs/PROOF_OF_REDUCTION.md`
- `docs/PROOF_OF_SOFTMAX.md`
- `docs/PROOF_OF_EXECUTION.md`
- `docs/SYSTOLIC_SIMULATOR.md`
- `docs/RUNTIME_EXECUTOR.md`
- `docs/RUNTIME_BACKEND_EQUIVALENCE_PORTFOLIO.md`
- `docs/RUNTIME_HS_IR_PLAN_ALIGNMENT.md`
- `docs/RUNTIME_TRANSFER_EVIDENCE.md`
- `docs/RUNTIME_TRANSFER_TRACE_INDEX.md`
- `docs/RUNTIME_TRANSFER_TRACE_REPLAY_VERIFIER.md`
- `docs/RUNTIME_BACKEND_EQUIVALENCE_TRANSFER_BINDING.md`
- `docs/RUNTIME_LAYOUT_CONVERSION_TRACE_INDEX.md`
- `docs/RUNTIME_LAYOUT_CONVERSION_TRACE_REPLAY_VERIFIER.md`
- `docs/RUNTIME_BACKEND_EQUIVALENCE_LAYOUT_BINDING.md`
- `schemas/runtime_transfer_evidence_report.v0.schema.json`
- `schemas/runtime_transfer_trace_index_report.v0.schema.json`
- `schemas/runtime_transfer_trace_replay_verifier_report.v0.schema.json`
- `schemas/runtime_backend_equivalence_transfer_binding_report.v0.schema.json`
- `schemas/runtime_layout_conversion_trace_index_report.v0.schema.json`
- `schemas/runtime_layout_conversion_trace_replay_verifier_report.v0.schema.json`
- `schemas/runtime_backend_equivalence_layout_binding_report.v0.schema.json`

Completed evidence:

- Input graph is declared as compute intent.
- HAC-IR dump is deterministic.
- Runtime plan assigns matmul to `linear-sim` and elementwise fallback to the
  neutral `reference-cpu` backend.
- Transfer plan is inspectable.
- Result matches independent NumPy reference semantics.
- Golden proof output validates full stdout.
- Golden runtime-plan output validates placement and transfer reasoning.
- Second proof graph covers `matmul -> reduction -> elementwise` with a
  correct independent NumPy reference result.
- Golden HAC-IR and runtime-plan output validate the second proof independently
  from its full report.
- Third proof graph covers `matmul -> softmax` with explicit axis validation,
  correct independent NumPy reference semantics, explainable fallback, and
  transfer-plan evidence.
- Proof reports include deterministic metadata for proof version, graph family,
  and backend set.
- Proof artifact changes have a reviewer-facing checklist and merge gate.
- Performance proof boundaries are documented: Objective Alpha proves
  correctness and inspectability, not native performance parity.
- Performance proof readiness is machine-readable and intentionally blocked
  until leaky-abstraction, planner-overhead, native-baseline, benchmark-artifact,
  and executable-backend security evidence exists.
- Performance-proof RFC reports track future native performance claim proposals,
  acceptance status, evidence links, security review IDs, and digests while
  keeping native performance claims blocked.
- Performance claim threshold policy reports require accepted, digest-pinned
  threshold metadata before "near native" or percentage claims can be reviewed.
- Performance acceptance criteria reports require accepted, digest-pinned
  pass/fail metadata before benchmark artifacts can count as passing evidence.
- Triton idiom coverage reports track which Triton-like idioms are covered by
  schema-versioned metadata examples and golden evidence while direct source
  ingestion remains blocked.
- Runtime Executor v0 executes already-compiled graphs through a fixed trusted
  in-process prototype executor registry and emits deterministic execution
  traces.
- Runtime Executor MVP-family trace covers `matmul`, `softmax`, `reduction`,
  and `elementwise` through the Triton-like metadata graph.
- Trusted Runtime Backend Executor Contract v0 exposes the fixed in-process
  executor registry as deterministic pure data and keeps artifact execution,
  device access, dynamic loading, subprocesses, JIT, and network access
  forbidden.
- Runtime execution readiness reports validate runtime plans against trusted
  backend executor contracts before any operation executes.
- Triton-like MVP metadata graph readiness evidence covers `matmul`,
  `softmax`, `reduction`, and `elementwise` before execution.
- Runtime Evidence Matrix v0 inventories HAC-IR, runtime-plan,
  compiler-decision, readiness, trace, and correctness evidence across current
  graph fixtures with deterministic schema and golden output; the current
  matrix is complete across all accepted graph fixtures.
- Runtime Executor Conformance v0 verifies the fixed trusted executor registry
  against MVP operation-family support and rejection behavior with deterministic
  schema and golden output.
- Runtime Evidence Gate v0 composes the complete runtime evidence matrix and
  trusted executor conformance into the main CI job.
- Systolic simulator proof targets `systolic-sim`, records `device_sram`
  placement and `blocked -> row_major` layout conversion, executes through the
  trusted runtime executor, and validates against independent reference
  semantics.
- Runtime Materialized Layout Conversion adds an opt-in trusted simulator path
  that preflights every conversion edge, performs a bounded padded `2 x 2`
  blocked-buffer transformation, supplies read-only row-major data to the
  consumer, and binds exact logical preservation to mixed Backend Equivalence.
  The established non-materialized executor and gate evidence remain intact.
- Runtime Materialized Transfer extends the opt-in practical path: after the
  required layout conversion, the fixed systolic slice performs a distinct
  read-only `device_sram -> host_ram` buffer copy and binds it to plan, trace,
  output metadata, conversion evidence, and Backend Equivalence. It remains
  simulator-only and makes no residency, native execution, or performance
  claim.
- Runtime Materialized Allocation crosses the next practical boundary by
  rebuilding the accepted memory-planning chain, preallocating bounded
  host-simulator slots, releasing produced values at proven final use, and
  executing one exact-match slot reuse. The closed report binds this behavior
  to output metadata and Reference Correctness while keeping addresses,
  handles, native allocation, device placement, and performance claims blocked.
- Runtime Heterogeneous Storage Plan closes the next planning gap by modeling
  produced buffers, layout-conversion staging, and transfer-target staging on
  one ordered event timeline. Fixed 2x2 blocked sizing exposes padding for odd
  shapes, and role-isolated slots prove conservative reuse across sequential
  mixed-backend slices without allocating or executing.
- Runtime Materialized Heterogeneous Storage closes that practical gap through
  a separate opt-in trusted simulator path. The canonical plan now preallocates
  five private slots, executes eight produced/layout/transfer lifetimes and
  three post-release reuse events, verifies blocked padding and terminal
  outputs, and binds the run to Reference Correctness, Backend Equivalence,
  Materialized Layout Conversion, and Materialized Transfer. Native allocation,
  physical residency, and performance remain explicitly unclaimed.
- Bounded GPU Observation Proof v0 records TUC's first controlled physical
  observation. It maps Objective Delta's fixed public `2 x 2` `float64`
  `matmul -> elementwise identity` vector to two reviewed `sm_70` SASS kernels in a
  digest-pinned, single-device, compute-only container. It remains separate
  from `execute_graph()` and from the non-admitting Device Access and Native
  Backend gates. The checked-in `PASS` followed a current driver security
  update, a no-kernel preflight, explicit shared-display acknowledgement,
  sanitized metadata-only evidence, and review under RFC 0300. It cannot
  support native-performance, general-backend, or portable-hardware claims;
  independent reproduction is still absent.
- Bounded Cross-Architecture GPU Proof v0 adds a second static, SASS-only
  physical profile without opening the normal runtime. The identical Objective
  Delta workload passed on reviewed `sm_70` and `sm_86` probes, and the
  metadata-only aggregate binds both report and image digests to one workload
  digest under RFC 0301. This supports bounded cross-architecture feasibility
  within NVIDIA only. It explicitly records one vendor, same-maintainer
  ownership, and absent independent reproduction; cross-vendor, arbitrary
  program, native-performance, production-backend, and universal-hardware
  claims remain blocked.
- Bounded Compiler-Emitted GPU Proof v0 closes one exact code-generation gap.
  One previously admitted float32 `matmul -> ReLU` Source Intent payload is
  digest- and semantics-validated, deterministically lowered into two fixed
  CUDA kernel definitions, compiled ahead of time as PTX-free `sm_86` SASS,
  and physically observed against an independent CPU reference. The harness
  defines no kernels, the run allocated 256 bytes, and the normal executor is
  unchanged. RFC 0302 and its closed evidence explicitly keep arbitrary
  programs, a general CUDA backend, cross-vendor portability, production
  admission, native performance, and independent reproduction blocked.
- Bounded Compiler Target Equivalence Proof v0 closes the CUDA-only target
  gap for that exact slice. The identical accepted Source Intent and fixed
  workload are deterministically emitted as two C11 functions, compiled by a
  digest-pinned GCC 14.2.0 builder into one static `x86_64` ELF, and executed
  in a device-free, networkless, read-only `scratch` container. The terminal
  result passes a separately implemented reference, and a closed aggregate
  binds that observation to the accepted CUDA/SASS observation through equal
  Source Intent and workload provenance. RFC 0303 keeps arbitrary programs,
  cross-ISA and cross-vendor portability, general native backends, native
  performance, production admission, universal hardware support, and
  independent reproduction blocked.
- Bounded Source-To-Target Execution Proof v0 binds the accepted isolated OCI
  intake of one fixed Triton-shaped module to that exact two-target result.
  The frontend and target observations must carry the same canonical Source
  Intent digest, the source remains inert data, and all child provenance is
  revalidated. RFC 0304 closes one vertical research path without admitting a
  general parser, arbitrary programs, production execution, native
  performance, universal hardware support, or independent reproduction.
- Systolic Tensor Store Evidence records planned `device_sram` and `blocked`
  value-record metadata for the `systolic-sim` output while keeping raw values
  omitted by policy.
- Runtime Backend Equivalence executes the same neutral graph as a
  `reference-cpu` baseline and as a `systolic-sim` candidate placement, proving
  matched terminal output metadata without serializing tensor values.
- Vector simulator backend evidence adds a trusted `vector-sim` placement for
  `softmax -> reduction -> elementwise`, proving a second non-CPU accelerator
  family can preserve terminal output semantics without serializing tensor
  values.
- Runtime Evidence Gate binds the vector simulator equivalence fixture, so the
  `reference-cpu` versus `vector-sim` proof slice is merge-relevant rather than
  standalone demonstration-only evidence.
- Mixed backend equivalence executes one graph as `reference-cpu` baseline and
  as a `systolic-sim -> vector-sim -> vector-sim -> vector-sim` candidate,
  proving two non-CPU trusted accelerator families can compose in one plan
  while preserving terminal output semantics.
- Runtime Evidence Matrix now supports graph-scoped required evidence kinds,
  so backend-equivalence fixtures are inventoried honestly under the
  `backend_equivalence` requirement instead of pretending to own full
  proof/readiness/trace evidence.
- Runtime Evidence Gate binds backend-equivalence reports back to their Matrix
  graph entries, so report-level pass status and proof-inventory coverage
  cannot drift apart.
- Mixed Runtime Tensor Store Evidence now records the accepted
  `systolic-sim -> vector-sim -> vector-sim -> vector-sim` plan as read-only
  Runtime Value Record placement metadata, giving the mixed accelerator slice
  an inspectable tensor-store proof without serialized tensor values.
- Runtime Backend Equivalence Portfolio aggregates the systolic, vector, and
  mixed accelerator equivalence reports into one backend-diversity artifact and
  Runtime Evidence Gate binds that aggregate back to the exact reports checked
  in the same invocation.
- Runtime Evidence Matrix inventories the Backend Equivalence Portfolio under
  scoped `backend_equivalence_portfolio` and
  `backend_equivalence_portfolio_policy` requirements, and Runtime Evidence
  Gate verifies that matrix coverage before accepting portfolio evidence.
- Runtime Backend Equivalence Portfolio Policy declares the accepted portfolio
  slice membership, backend sequences, minimum comparison counts, and required
  backend families as data-only evidence, with Runtime Evidence Gate binding
  the policy to the portfolio before accepting backend-diversity evidence.
- Runtime Evidence Gate now binds backend-equivalence and portfolio Matrix
  coverage to exact artifact IDs, so a complete Matrix with the right
  artifact kinds cannot silently point at a different evidence artifact.
- Runtime Evidence Gate Matrix Coverage emits those exact Matrix graph/artifact
  bindings as a schema-versioned JSON audit and the Runtime Evidence Gate
  requires that audit to pass.
- Runtime Evidence Replay Verifier v0 (`examples/runtime_evidence_replay_verifier.py`)
  replay-checks serialized Runtime Execution Evidence Bundle and Runtime
  Execution Output Closure reports by metadata digest without re-running source,
  JIT, plugins, devices, or backend artifacts.
- Runtime Transfer Evidence v0 (`examples/runtime_transfer_evidence.py`)
  records the planned `device_sram -> host_ram` transfer from the systolic
  backend-equivalence candidate as data-only evidence with deterministic
  planning-cost estimates while keeping device residency, runtime handles, raw
  values, and native performance claims blocked.
- Runtime Transfer Trace Index v0 (`examples/runtime_transfer_trace_index.py`)
  binds that planned transfer to producer and consumer runtime trace steps,
  proving trace-order alignment while keeping real transfer execution,
  residency, runtime handles, raw values, and native performance claims blocked;
  it is now required by Runtime Evidence Matrix and Runtime Evidence Gate for
  the systolic backend-equivalence proof slice.
- Runtime Transfer Trace Replay Verifier v0
  (`examples/runtime_transfer_trace_replay_verifier.py`) replay-checks
  serialized Transfer Evidence and Trace Index reports by metadata digest
  without re-running runtime execution or materializing transfer steps; it is
  now required by Runtime Evidence Matrix and Runtime Evidence Gate for the
  systolic backend-equivalence proof slice.
- Runtime Backend Equivalence Transfer Binding v0
  (`examples/runtime_backend_equivalence_transfer_binding.py`) binds the
  systolic backend-equivalence report to verified transfer trace replay by
  metadata digest, so terminal-output equivalence and transfer-boundary
  evidence cannot drift apart; it is now required by Runtime Evidence Matrix
  and Runtime Evidence Gate for the systolic proof slice.
- Objective Alpha Public Proof Bundle now exposes Proof Of Backend Equivalence,
  transfer-boundary trace index, replay, and binding, layout-transition trace
  index, replay, and binding, allocation reconciliation, Source-To-Intent
  Research Proof Bundle, and Kernel Ingress Evidence Gate as fixed digest-only
  public entries, with the
  [Objective Alpha Public Proof Bundle Gate](docs/OBJECTIVE_ALPHA_PUBLIC_PROOF_BUNDLE_GATE.md)
  keeping the top-level review surface fixed and claim-safe.
- [Objective Alpha Evidence Extension Policy](docs/OBJECTIVE_ALPHA_EVIDENCE_EXTENSION_POLICY.md)
  keeps the now-full 16-entry public proof bundle stable and blocks future
  public evidence growth without a deliberate RFC, separate public evidence
  catalog, or successor objective.
- [Objective Alpha Public Evidence Catalog](docs/OBJECTIVE_ALPHA_PUBLIC_EVIDENCE_CATALOG.md)
  provides that separate digest-only, RFC-bound growth surface, binding the
  extension policy, first Runtime Backend Equivalence Portfolio `runtime_proof`
  entry, Source-To-Intent Kernel Ingress, Source Intent Mixed Runtime Public
  Proof Bundle, First Real Triton Kernel Path, and Real Triton First Slice
  Evidence Portfolio `frontend_runtime_proof` entries, and Source-To-Intent
  Capability Claim Gate `claim_boundary` entry, OCI Source Ingestion Research
  Proof `isolation_proof` entry, and OCI Source Worker Release Provenance
  Readiness `supply_chain_readiness` entry by
  metadata digest without adding entries to the fixed Objective Alpha Public
  Proof Bundle.
- [Objective Alpha Public Evidence Catalog Admission Gate](docs/OBJECTIVE_ALPHA_PUBLIC_EVIDENCE_CATALOG_ADMISSION_GATE.md)
  machine-checks that catalog admission remains append-only, RFC-bound,
  digest-only, source-free, and free of new execution surfaces.
- [Objective Alpha Catalog Acyclicity Gate](docs/OBJECTIVE_ALPHA_CATALOG_ACYCLICITY_GATE.md)
  (`examples/objective_alpha_catalog_acyclicity_gate.py`) scans fixed catalog-entry
  evidence artifacts and verifies they do not bind downstream catalog or claim
  gates. Schema: `schemas/objective_alpha_catalog_acyclicity_gate_report.v0.schema.json`;
  golden: `tests/golden/proofs/objective_alpha_catalog_acyclicity_gate.json`;
  RFC: `rfcs/0276-objective-alpha-catalog-acyclicity-gate.md`.
- [Objective Alpha Research Claim](docs/OBJECTIVE_ALPHA_RESEARCH_CLAIM.md)
  binds the public proof bundle, bundle gate, extension policy, public evidence
  catalog, catalog admission gate, and Source Intent mixed-runtime proof into
  one digest-only current research-claim snapshot without expanding parser,
  plugin, device, generated-artifact, native-backend, or native-performance
  surfaces; the public evidence surface is now 16 fixed bundle entries plus 9
  catalog entries, for 25 entries total.
- [Objective Alpha Research Claim Gate](docs/OBJECTIVE_ALPHA_RESEARCH_CLAIM_GATE.md)
  makes that snapshot CI-checkable by binding the claim digest, metadata
  digest, evidence IDs, public counts, supported claims, blocked claims, and
  required invariants without serializing source, runtime handles, tensor
  values, backend artifacts, or device details.
- [Objective Beta Research Claim](docs/OBJECTIVE_BETA_RESEARCH_CLAIM.md)
  (`examples/objective_beta_research_claim.py`) binds Objective Alpha, Kernel
  Ingress, First Real Triton Kernel Path, first-slice evidence portfolio,
  admission readiness, maintainer approval request, Research Scope Gate, OCI
  kernel-isolation proof, and OCI worker release-provenance readiness evidence
  by digest while keeping source ingestion, production sandbox, external
  attestation, native performance, and vendor replacement claims blocked.
- [Objective Beta Research Claim Gate](docs/OBJECTIVE_BETA_RESEARCH_CLAIM_GATE.md)
  (`examples/objective_beta_research_claim_gate.py`) validates the Beta claim
  digest, evidence order, fail-closed source-ingestion state, and blocked
  product/performance claims.
- [Objective Beta Reproducibility Capsule](docs/OBJECTIVE_BETA_REPRODUCIBILITY_CAPSULE.md)
  (`examples/objective_beta_reproducibility_capsule.py`) binds the nine Beta
  dependencies, Beta claim, and claim gate as a fixed eleven-entry digest-only
  manifest; schema
  `schemas/objective_beta_reproducibility_capsule_report.v0.schema.json`, golden
  `tests/golden/proofs/objective_beta_reproducibility_capsule.json`, and RFC
  `rfcs/0281-objective-beta-reproducibility-capsule.md` make the closure
  independently reviewable without publishing paths or payloads.
- [Objective Beta Reproducibility Gate](docs/OBJECTIVE_BETA_REPRODUCIBILITY_GATE.md)
  (`examples/objective_beta_reproducibility_gate.py`) replays all eleven fixed
  artifact digests, the claim-to-gate link, and direct claim evidence links
  without source, compiler, runtime, backend, plugin, device, subprocess,
  network, or generated-artifact execution. Schema:
  `schemas/objective_beta_reproducibility_gate_report.v0.schema.json`; golden:
  `tests/golden/proofs/objective_beta_reproducibility_gate.json`.
- [OCI Source Worker Release Provenance](docs/OCI_SOURCE_WORKER_RELEASE_PROVENANCE.md)
  adds a protected release path for a verified `linux/amd64` OCI Image Layout
  archive, worker CycloneDX SBOM, SHA-256 checksums, and GitHub OIDC provenance
  and SBOM attestations. The workflow now policy-verifies worker provenance in
  the same GitHub-hosted run and emits a bounded digest-bound receipt. Its
  readiness report remains data-only and explicitly blocks claims of an
  executed run, external consumer verification, public registry publication,
  byte-identical reproducibility, production ingestion, and production
  sandbox. RFC: `rfcs/0290-oci-source-worker-release-provenance.md`.
- Objective Alpha Public Evidence Catalog Entry Admission Pattern derives the
  catalog's expected IDs, entry points, artifact kinds, extension tiers, digest
  sources, and raw-output policies from typed data-only specs, reducing drift in
  future catalog additions without adding execution or source-ingress surfaces.
- Objective Alpha Public Evidence Catalog now binds the Source-To-Intent Kernel
  Ingress Proof Bundle as a `frontend_runtime_proof` entry, connecting
  realistic source-intent ingress evidence to the public Universal Compute proof
  surface by digest only.
- Objective Alpha Public Evidence Catalog now also binds the Source Intent
  Mixed Runtime Public Proof Bundle as a `frontend_runtime_proof` entry,
  connecting Source Intent plain data, mixed backend placement, trusted runtime
  execution, public output closure, reference correctness, and backend
  equivalence to the public proof surface by digest only.
- Objective Alpha Public Evidence Catalog now binds the First Real Triton Kernel
  Path and Real Triton First Slice Evidence Portfolio as `frontend_runtime_proof`
  entries, exposing the bounded `mvp_pipeline` path and its source-ingestion
  boundary evidence by digest only without admitting broader source parsing or
  JIT execution.
- Objective Alpha Public Evidence Catalog Extension-Tier Coverage now emits and
  gates required coverage for `governance`, `runtime_proof`,
  `frontend_runtime_proof`, and `claim_boundary`, making the current public
  proof-role balance machine-reviewable.
- Runtime Layout Conversion Trace Replay Verifier v0
  (`examples/runtime_layout_conversion_trace_replay_verifier.py`) replay-checks
  serialized Layout Conversion Evidence and Trace Index reports by metadata
  digest without re-running runtime execution or materializing converter steps.
- Runtime Backend Equivalence Layout Binding v0
  (`examples/runtime_backend_equivalence_layout_binding.py`) binds the mixed
  backend-equivalence report to verified layout trace replay by metadata digest,
  so terminal-output equivalence and layout-transition evidence cannot drift
  apart for the mixed accelerator proof slice.
- Runtime HS-IR Plan Alignment binds HS-IR backend/layout decisions to the
  accepted `PartitionPlan` and observed `RuntimeExecutionTrace` for the mixed
  accelerator proof slice without serializing tensor values or adding
  execution surfaces.
- Runtime Evidence Matrix and Runtime Evidence Gate now require Runtime HS-IR
  Plan Alignment for the mixed accelerator proof slice, binding the exact
  `runtime_hs_ir_plan_alignment_mixed` artifact ID before the slice can count
  as merge evidence.
- Systolic capability manifest path loads `systolic-sim` from explicit JSON
  capability data for planning while execution remains authorized only through
  the trusted Runtime Executor registry.
- Objective Alpha abstraction, reduction, and softmax proofs now execute through
  Runtime Executor v0 and emit readiness and trace goldens before their
  correctness result is accepted.
- Proof-of-execution now has separate HAC-IR, runtime-plan, and
  compiler-decision goldens, so its full proof report is independently
  reviewable across every matrix evidence layer.
- Runtime operation semantic contracts validate MVP operation shapes, axes, and
  supported elementwise kernels before trusted kernels run.
- Runtime tensor value contracts enforce declared shapes, `float64` dtype, and
  finite values at input and output boundaries for trusted prototype execution.
- Runtime value records now carry planned backend, memory-domain, layout, and
  placement-source metadata, with Tensor Store Evidence checking those fields
  against the accepted Partition Plan.
- Proof-of-execution compiles, plans, executes, traces, and verifies a graph
  against independent reference semantics without plugin discovery, device
  access, subprocesses, JIT, or generated-artifact execution.
- Baseline benchmark reports are schema-versioned diagnostic artifacts with an
  explicit non-performance-claim boundary.
- Planner-overhead reports separate compiler/planner phases from execution
  timing and keep break-even claims blocked.
- Break-even workload-size reports identify future planning-amortization
  thresholds as bounded metadata while keeping planner-benefit claims blocked.
- Leaky-abstraction reports keep hardware-specific performance facts assigned
  to homes outside HAC-IR.
- Native-baseline provenance reports identify native comparison candidates as
  bounded review data while keeping native performance claims blocked.
- Native-baseline comparison reports identify bounded comparison metadata
  between TUC baseline artifacts and native benchmark artifacts without loading
  raw outputs.
- Benchmark-artifact manifest reports inventory future benchmark report
  artifacts through bounded IDs and digests without loading raw outputs.
- Workload-scope reports bound future performance claims to explicit operation
  families, shape profiles, dtype policies, problem-size ranges, and correctness
  references.
- Performance-readiness evidence now marks `performance_proof_rfc`,
  `performance_claim_threshold_policy`, and `performance_acceptance_criteria`
  present only when every accepted Kernel Ingress workload scope is bound to
  accepted, digest-pinned governance metadata while benchmark artifacts,
  executable-surface review, and native performance claims remain separate
  gates.
- Kernel Ingress performance-readiness evidence now marks workload-scope and
  planner-overhead report evidence present by contract-checking the
  shape-profile-derived workload scopes and a bounded planner-overhead report
  for the accepted MVP pipeline graph while keeping native performance claims
  blocked.
- Kernel Ingress performance-readiness evidence now also marks correctness
  goldens, runtime-plan goldens, and compiler-decision report goldens present
  only when the deterministic Kernel Ingress golden matches the generated
  report and every accepted case exposes the corresponding SHA-256 digest.
- Performance-readiness evidence now marks `benchmark_report_schema` present
  only when the baseline benchmark report schema is fail-closed,
  diagnostic-only, native-claim-blocked, and bound to the performance proof
  boundary.
- Performance-readiness evidence now marks `benchmark_report_artifacts` present
  only when all required benchmark artifact kinds are bound to digest-pinned
  repository-golden descriptors while raw output loading, timing validation,
  and native performance claims remain blocked.
- Performance-readiness evidence now marks `benchmark_methodology` present only
  when methodology entries are derived from the accepted Kernel Ingress
  workload scopes and remain policy-only, with no benchmark execution or raw
  timing samples.
- Performance-readiness evidence now marks `versioned_toolchain_environment`
  present only when repository-controlled CI, dependency, Docker, compiler, and
  compose declarations are represented as bounded Toolchain Environment Report
  components with `sha256:` digests and no host discovery.
- Performance-readiness evidence now marks `native_baseline_provenance` present
  only when each accepted Kernel Ingress workload scope is bound to a bounded,
  data-only native baseline candidate while reproduction, artifact digests,
  comparisons, and native claims remain blocked.
- Performance-readiness evidence now marks `native_baseline_comparison` present
  only when each accepted Kernel Ingress workload scope is bound to a bounded,
  data-only comparison reference while measurement, digest validation, artifact
  loading, and native claims remain blocked.
- Performance-readiness evidence now marks `break_even_workload_size` present
  only when each accepted Kernel Ingress workload scope is bound to a bounded,
  `estimated_not_validated` amortization entry while digest validation, timing
  comparison, artifact loading, and planner-benefit claims remain blocked.
- Performance-readiness evidence now marks `leaky_abstraction_report` present
  only when the accepted Kernel Ingress MVP pipeline keeps performance-critical
  facts out of HAC-IR and assigns them to backend capability,
  backend implementation, runtime plan, or compiler decision-report homes.
- Benchmark-methodology reports define measurement clocks, iteration policies,
  statistic policy, isolation, outlier handling, and reproducibility policy
  before benchmark numbers can become evidence.
- Toolchain-environment reports identify versioned runtime, package, compiler,
  driver, container, and OS components without host discovery.
- Executable-backend security review reports identify future executable
  surfaces, threat models, sandbox models, budgets, provenance, fuzzing
  evidence, and maintainer approval without approving execution.
- Performance-readiness evidence now marks `executable_backend_security_review`
  present only when every tracked executable surface is bound to accepted,
  digest-pinned security-review metadata; readiness can be metadata-complete
  while native performance claims remain blocked.
- Performance Proof Interpretation now separates that metadata-complete
  readiness state from native benchmark interpretation, proving that a green
  readiness report still leaves native performance claims blocked until accepted
  measurement-interpretation artifacts exist.

Next work:

- Add accepted measurement-interpretation artifacts only after benchmark
  outputs, timing summaries, planner overhead, and native comparison semantics
  are separately reviewed as data-only evidence.
- Expand future proof graph families only when the existing proof contracts
  remain stable.

Go/No-Go:

- The proof must end with `PASS`.
- The full report must be reproducible.
- The proof must not rely on real hardware, network access, plugin discovery,
  dynamic imports, or generated-artifact execution.

## Phase Beta: HAC-IR Contract

Status: bounded MVP contracts implemented; future extensions preserve the
existing neutrality, validation and deterministic dump requirements.

Purpose: make the hardware-independent interface stronger than any individual
backend.

Deliverables:

- HAC-IR semantic charter: what belongs in HAC-IR and what is forbidden.
- Reserved `tuc.*` attribute policy.
- Operation-family contracts for matmul, elementwise, reduction, and softmax.
- Data-movement attributes as compiler-produced facts.
- Error-budget attributes as intent and planning constraints.
- Negative tests for hardware-specific leakage into HAC-IR.
- Deterministic HAC-IR golden dumps for proof and MVP graphs.

Completed evidence:

- `docs/HAC_IR_SEMANTIC_CHARTER.md` separates compute intent, compiler facts,
  planning constraints, and forbidden backend details.
- `docs/HAC_IR_NEUTRALITY.md` defines the reviewer-facing neutrality checklist.
- `HAC_IR_FORBIDDEN_HARDWARE_ATTRIBUTES` rejects known high-risk vendor, device,
  plugin, backend-artifact, and specialized-placement leakage.
- The forbidden attribute baseline now also blocks vendor execution units,
  warp/wavefront sizes, cache-line and memory-bank details, device UUIDs,
  hardware serials, runtime handles, FPGA bitstreams, vendor libraries, and
  TPU/NPU/ROCm/Metal-family target leaks from HAC-IR.
- Negative tests verify that hardware-specific `tuc.*` attributes fail closed
  before backend assignment or lowering can treat them as valid facts.
- Deterministic HAC-IR golden dumps cover the Objective Alpha proof graph and
  the Phase 1 MVP graph.
- Deterministic HAC-IR golden dumps cover the second reduction proof graph.
- Deterministic HAC-IR golden dumps cover the third softmax proof graph.
- Softmax operation-family planning documents stable reference semantics,
  HAC-IR boundaries, runtime decomposition gates, and proof requirements before
  softmax proof goldens are introduced.

Next work:

- Add future HAC-IR golden dumps only when new proof graph families add
  contract value beyond abstraction, reduction, and softmax.

Go/No-Go:

- HAC-IR can express MVP compute intent without naming vendor hardware.
- Unknown reserved attributes fail closed.
- Hardware-specific details stay in capabilities, manifests, HS-IR, backend
  implementations, or runtime plans.

## Phase Gamma: Capability Framework

Status: bounded data-only capability and installed planning contracts
implemented; independent backend authorship and executable admission remain open.

Purpose: let hardware describe what it can do without forcing implementation
details into HAC-IR.

Deliverables:

- Schema-versioned backend capability manifests.
- Explicit backend capability registry.
- Pure-data backend support diagnostics.
- Backend conformance fixtures.
- Backend author certification checklist.
- Negative test template for backend authors.
- Capability examples for simulator, explicit GPU backends, neutral fallback,
  and future specialized
  backends.

Completed evidence:

- Backend Integration Package v0 gives external authors one portable,
  data-only capability-and-planning artifact and proves compiler assignment
  without core changes or executable plugin admission. See
  `docs/BACKEND_INTEGRATION_PACKAGE.md`,
  `examples/backend_integration_package.py`,
  `examples/backend_packages/external_vector.v0.json`,
  `schemas/backend_integration_package.v0.schema.json`,
  `schemas/backend_integration_package_report.v0.schema.json`,
  `tests/golden/backend_integration_package/external_vector_report.json`, and
  `rfcs/0282-backend-integration-package.md`.

- External-style backend author path demonstrates manifest loading, explicit
  registry diagnostics, compiler planning, reusable conformance, and trusted
  lowering without modifying TUC core.
- Backend conformance reports can be emitted as deterministic JSON artifacts
  for maintainer review.
- Backend Capability Coverage emits a schema-versioned pure-data matrix showing
  which simulator capability descriptions cover current MVP operation families
  before conformance or execution begins.
- Backend capability schema assumptions for error budgets, latency, energy,
  calibration, and noise modeling are documented separately from HAC-IR and
  executable backend behavior.
- Capability-schema negative examples show which backend claims are invalid or
  misleading and keep those cases covered by tests.
- Compiler decision reports connect backend support diagnostics to final
  runtime assignments.
- The systolic manifest path proves that specialized accelerator capabilities
  can be described as data, planned, readiness-checked, and executed through a
  pre-existing trusted runtime contract without plugin discovery.
- Manifest Claim Review blocks syntactically valid but overreaching
  specialized accelerator manifests before they become accepted planning
  evidence.
- The external backend author path runs Manifest Claim Review before registry
  loading, compiler planning, conformance, or trusted lowering.
- Backend Author Readiness summarizes the external author path as one
  schema-versioned pass/fail evidence artifact.
- Backend Author Evidence Gate composes manifest claim review and backend
  author readiness as a CI-facing check.
- Golden compiler decision-report fixtures cover proof and MVP graphs.
- Softmax operation-family planning defines what future softmax capability,
  runtime, and decision-report fixtures must prove.
- Golden compiler decision-report fixtures cover the softmax proof graph's
  explicit fallback and rejected backend support evidence.

Completed controlled execution evidence:

- Backend Package Execution Admission binds the exact portable package and
  capability digests to a pre-registered trusted executor, projects
  `reference-cpu -> external-vector` to `reference-cpu -> vector-sim`,
  preserves the transfer edge, executes the graph, and requires semantic
  equivalence against the CPU baseline. Evidence:
  `docs/BACKEND_PACKAGE_EXECUTION_ADMISSION.md`,
  `examples/backend_package_execution_proof.py`,
  `schemas/backend_package_execution_admission_report.v0.schema.json`,
  `schemas/backend_package_execution_proof_report.v0.schema.json`,
  `tests/golden/backend_package_execution/admission_report.json`,
  `tests/golden/backend_package_execution/proof_report.json`, and
  `rfcs/0283-backend-package-execution-admission.md`.
- Backend Package Execution Portfolio composes two exact data-only packages,
  plans `external-systolic -> external-vector` with no fallback, retains the
  `blocked -> row_major` conversion, projects to
  `systolic-sim -> vector-sim`, and requires CPU-baseline equivalence. Evidence:
  `docs/BACKEND_PACKAGE_EXECUTION_PORTFOLIO.md`,
  `examples/backend_package_execution_portfolio.py`,
  `examples/backend_packages/external_systolic.v0.json`,
  `schemas/backend_package_execution_portfolio_report.v0.schema.json`,
  `tests/golden/backend_integration_package/external_systolic_report.json`,
  `tests/golden/backend_package_execution_portfolio/proof_report.json`, and
  `rfcs/0284-multi-package-execution-portfolio.md`.
- Source Intent Backend Package Portfolio closes the previously separate
  frontend and package paths in one live no-fallback proof: Source Intent plain
  data reaches `external-systolic -> external-vector`, retains the explicit
  layout conversion, projects to trusted simulators, resolves its public
  return, and passes both independent reference correctness and backend
  equivalence. Evidence: `docs/SOURCE_INTENT_BACKEND_PACKAGE_PORTFOLIO.md`,
  `examples/source_intent_backend_package_portfolio.py`,
  `schemas/source_intent_backend_package_portfolio_report.v0.schema.json`,
  `tests/golden/frontend/source_intent_backend_package_portfolio_report.json`,
  and `rfcs/0285-source-intent-backend-package-portfolio.md`.
- Triton Research Backend Package Portfolio extends that vertical path to the
  fixed realistic module-source slice: bounded AST ingress emits Source Intent
  plain data, every operation is assigned to the exact external two-package
  set without fallback, trusted simulators execute, and reference correctness
  plus backend equivalence pass. Evidence:
  `docs/TRITON_RESEARCH_BACKEND_PACKAGE_PORTFOLIO.md`,
  `examples/triton_research_backend_package_portfolio.py`,
  `schemas/triton_research_backend_package_portfolio_report.v0.schema.json`,
  `tests/golden/frontend/triton_research_backend_package_portfolio_report.json`,
  and `rfcs/0286-triton-research-backend-package-portfolio.md`.
- Source Intent Elementwise Semantics closes the first source-value semantic
  gap by carrying exact ReLU or identity meaning from the bounded `tl.where`
  slice through Metadata, ComputeGraph, trusted Runtime Executor, and
  independent reference evidence. Unsupported `where` forms fail closed.
  Evidence: `docs/SOURCE_INTENT_ELEMENTWISE_SEMANTICS.md` and
  `rfcs/0287-source-intent-elementwise-semantics.md`.
- External plugin code, physical devices, and native artifacts remain blocked;
  this is trusted reference projection rather than native backend execution.

- Add future decision-report fixtures only when new proof graph families or
  capability claims introduce new backend-selection evidence.

Go/No-Go:

- An external backend author can submit one bounded JSON package and receive a
  deterministic capability, rejection, and compiler-selection report without
  modifying TUC core or supplying executable code.

- A toy backend can be described through capability data.
- Unsupported operations and layouts are rejected explicitly.
- Specialized accelerator manifests pass claim review before acceptance.
- External backend author onboarding fails closed when claim review blocks a
  manifest.
- Current simulator capability data covers `matmul`, `elementwise`,
  `reduction`, and `softmax` in one deterministic coverage artifact.
- External backend author onboarding has one deterministic readiness report.
- External backend author onboarding evidence is checked by CI.
- Capability checks never import backend code, run subprocesses, load dynamic
  libraries, touch devices, or execute artifacts.

## Phase Delta: Runtime Planning

Status: bounded deterministic planning, scoring and explanation contracts
implemented; richer policies require distinct evidence and review.

Purpose: make placement decisions explainable before making them clever.

Deliverables:

- Runtime partition plans.
- Transfer edges and transfer-cost profiles.
- Layout conversion accounting.
- Produced-layout metadata.
- Backend decision reports.
- Golden runtime-plan dumps.
- Planning diagnostics that explain why work executes where it does.

Completed evidence:

- [Runtime manual override policy](docs/RUNTIME_OVERRIDE_POLICY.md) blocks
  automatic global optimization from gaining hidden placement controls before
  schema, validation, review, decision-report, and runtime-plan golden gates are
  defined.
- Schema-versioned `RuntimeOverrideSet` data can constrain operation placement
  only across already accepted backend candidates and is covered by negative
  tests plus compiler decision-report and runtime-plan golden fixtures.
- Opt-in `CandidateScore` diagnostics expose deterministic transfer, layout,
  and preferred-domain score components without changing default placement
  behavior.
- Runtime Candidate Score Evidence reports verify default score silence,
  opt-in score emission, compiler decision-report parity, and selected/rejected
  candidate visibility.
- Runtime Candidate Scoring Policy reports fix the active comparator order and
  keep noise, error-budget, calibration, and benchmark score inputs blocked
  until separately modeled.
- Runtime Candidate Scoring Conformance reports verify that the current
  planner's observable candidate choices match the active comparator policy.
- Runtime Candidate Scoring Gate composes score evidence, scoring policy, and
  conformance as one CI-facing runtime-planning check.
- Runtime Buffer Lifetime reports expose conservative produced tensor
  lifetimes, peak live bytes, and exact-match reuse candidates before adding an
  allocator.
- Runtime Allocation Plan reports expose deterministic tensor-to-slot bindings,
  reuse slots, reserved bytes, and allocation metadata digests before adding a
  real allocator.
- Runtime Memory Budget reports bind to Allocation Plan metadata digests and
  check explicit memory-domain budgets before adding memory pools or device
  allocation.
- Runtime Allocation Request Manifest reports expose bounded, data-only future
  allocator admission requests without runtime handles.
- Runtime Allocation Admission reports bind those requests to current Memory
  Budget evidence before any real allocator, memory pool, device allocation, or
  runtime handle can be accepted.
- Runtime Allocation Receipt reports transform admitted requests into
  deterministic dry-run allocation ledger entries without pointers, handles,
  memory pools, or device access.
- Runtime Memory Planning Gate verifies allocation-plan, memory-budget,
  allocation-request-manifest, allocation-admission, allocation-receipt, and
  lifetime/allocation/budget/request/admission/receipt digest binding evidence
  before allocator behavior can be accepted. Runtime Evidence Matrix and
  Runtime Evidence Gate now require the memory-planning artifact set by exact
  artifact ID before the central runtime gate can pass.
- Softmax operation-family planning defines the review gate for future
  nonlinear proof graphs and softmax-specific score components.
- Runtime-plan goldens cover the softmax proof graph's fallback assignment and
  cross-domain transfer bytes.
- Runtime Transfer Evidence records planned cross-domain transfer edges as
  data-only planning evidence before any real transfer execution, memory
  residency, or hardware timing claim is accepted.
- Runtime HS-IR Plan Alignment proves the current mixed accelerator HS-IR,
  runtime plan, and trusted execution trace agree on backend sequence,
  produced layouts, and layout-conversion accounting.
- Runtime Evidence Gate checks the Runtime HS-IR Plan Alignment report and
  Matrix artifact binding before accepting the mixed accelerator slice.
- Runtime Planning Explanation reports summarize accepted `PartitionPlan`
  selection kinds, backend sequence, fallback count, candidate-score visibility,
  and movement bytes; Runtime Evidence Matrix and Runtime Evidence Gate now
  bind those reports to the systolic and mixed backend-equivalence slices by
  exact artifact ID.

Next work:

- Preserve the implemented bounded candidate scoring contract; add richer
  transfer/noise components only with separately reviewed models and evidence.
- Use Runtime Candidate Scoring Policy as the review contract before changing
  candidate-score comparator semantics.
- Keep Runtime Candidate Scoring Conformance passing before changing candidate
  score comparator behavior.
- Keep Runtime Candidate Scoring Gate passing before accepting richer
  candidate-scoring behavior.
- Add runtime-plan golden dumps for future proof graphs only when they add new
  placement or transfer evidence.
- Add richer override diagnostics only if they stay bounded and golden-tested.
- Transfer-staging lifetimes and layout-specific slot sizes are now both
  planned and executed by the opt-in Runtime Materialized Heterogeneous Storage
  proof under RFC 0299. Keep all materialized paths out of `execute_graph()` and
  the central Runtime Evidence Gate until a separate migration decision defines
  promotion criteria without broadening residency, native, or performance
  claims.
- Add noise/error-budget score components only after those models are stable and
  documented.

Go/No-Go:

- Every operation assignment has an inspectable reason.
- Movement costs are explicit.
- Fallbacks do not hide semantic changes.
- Runtime planning remains deterministic for test fixtures.
- Candidate score diagnostics remain evidence, not hidden automatic global
  optimization.

## Phase Epsilon: Real Triton Integration

Status: bounded research intake and fixed source-to-target demonstrations
implemented; broader syntax and production source ingestion remain unadmitted.

Purpose: show that TUC can ingest real developer-facing compute intent.

Deliverables:

- Triton compatibility matrix.
- Triton-like metadata adapter hardening.
- Execution-free Triton source preflight with bounded diagnostics.
- Triton source preflight fuzz/property corpus.
- Source Intent Frontend Conformance report for external frontend authors.
- Source Intent Frontend Conformance report JSON Schema.
- Source-To-Intent Parser Gate for future source parser proposals.
- Source-To-Intent Readiness report for parser proposal evidence.
- Explicit Source-To-Intent Research Parser for the first tiny source-buffer to
  `source_intent.v0` proof slice.
- Source-To-Intent Research Parser Conformance Gate binding parser output to
  the reusable Source Intent Frontend Conformance path.
- Source-To-Intent Research Diagnostics for source-free accepted/rejected
  parser diagnostic evidence.
- Source-To-Intent Research Preflight Bridge proving accepted/rejected parser
  diagnostics remain layered behind execution-free Triton Source Preflight.
- Source-To-Intent Research Evidence Gate binding readiness, conformance, and
  diagnostics by digest.
- Source-To-Intent Research Execution Bridge proving accepted parser output can
  reach controlled runtime execution only after Source Intent plain-data
  re-intake.
- Source-To-Intent Research Idiom Alignment proving accepted parser slices stay
  inside already covered Triton-like MVP idioms before broader source syntax
  work can claim coverage.
- Source-To-Intent Research Proof Bundle giving reviewers one digest-only
  source-free artifact for the current safe source-to-runtime research slice.
- Source-To-Intent Research Capability Claim
  (`examples/source_to_intent_research_capability_claim.py`) summarizing the
  currently supported bounded Universal Compute research slice above the proof
  bundle and evidence gates while keeping production parser, native
  performance, hardware certification, arbitrary backend execution, and vendor
  compiler replacement claims blocked.
- Source-To-Intent Research Capability Claim Gate
  (`examples/source_to_intent_research_capability_claim_gate.py`) binding that
  high-level claim into CI, exposing the exact thirteen evidence IDs, and
  failing closed on claim drift, evidence digest drift, source leakage, or
  unreviewed claim expansion.
- Source-To-Intent Research Source Runtime Smoke proving accepted source buffers
  can run end-to-end through Preflight, parser, Source Intent, runtime, and
  reference correctness.
- Source-To-Intent Research Kernel Ingress proving realistic Triton
  module-shaped source buffers can be validated as data, reduced to one
  explicitly selected kernel function, and executed through the controlled
  source-to-runtime research path.
- Source-To-Intent Research Kernel Ingress Fixture Expansion proving a third
  accepted module-shaped kernel, `matmul_reduction`, through the same
  source-free runtime, conformance, diagnostics, and evidence gates.
- Source-To-Intent Research Kernel Ingress Combined MVP Pipeline proving one
  accepted module-shaped kernel can carry `matmul -> softmax -> reduction ->
  elementwise` through Kernel Ingress, Source Intent, runtime planning,
  trusted execution, reference correctness, and evidence gates without
  widening the default parser path.
- Source-To-Intent Research Kernel Ingress Runtime Matrix
  (`examples/source_to_intent_research_kernel_ingress_runtime_matrix.py`)
  proving accepted realistic module-shaped inputs have explicit runtime
  evidence inventory by backend sequence, terminal output, trace-step count,
  and digest.
- Source-To-Intent Research Kernel Ingress Runtime Step Trace
  (`examples/source_to_intent_research_kernel_ingress_runtime_step_trace.py`)
  proving accepted Kernel Ingress runtime cases expose source-free
  operation-level execution order, planned backend, executor backend, public
  tensor names, output dtype/shape metadata, and plan/trace digests.
- Source-To-Intent Research Kernel Ingress Runtime Evidence Bundle Index
  (`examples/source_to_intent_research_kernel_ingress_runtime_evidence_bundle_index.py`)
  proving accepted Kernel Ingress runtime cases also build and bind standard
  Runtime Execution Evidence Bundles with tensor-store, input-manifest,
  output-manifest, reference-correctness, and execution-receipt evidence.
- Source-To-Intent Research Kernel Ingress Runtime Output Closure Index
  (`examples/source_to_intent_research_kernel_ingress_runtime_output_closure_index.py`)
  proving accepted Kernel Ingress runtime cases also close their public output
  boundary through Runtime Execution Output Closure before they can strengthen
  the bounded research claim.
- Source-To-Intent Research Kernel Ingress Runtime Replay Verifier Index
  (`examples/source_to_intent_research_kernel_ingress_runtime_replay_verifier_index.py`)
  proving accepted Kernel Ingress runtime evidence can be replay-verified from
  serialized, source-free Runtime Evidence Bundle and Output Closure reports.
- Source-To-Intent Research Kernel Ingress Backend Equivalence
  (`examples/source_to_intent_research_kernel_ingress_backend_equivalence.py`)
  proving accepted Kernel Ingress Source Intent preserves public outputs under
  a neutral `reference-cpu` baseline and capability-selected trusted
  `linear-sim`/`vector-sim` simulator placements.
- Source-To-Intent Research Kernel Ingress Backend Equivalence Shape Profiles
  (`examples/source_to_intent_research_kernel_ingress_backend_equivalence_shape_profiles.py`)
  proving the same accepted Kernel Ingress Source Intent preserves public
  outputs and reference correctness across `base` and `alternate` declared
  tensor shape profiles without widening the parser or making performance
  claims.
- Source-To-Intent Research Kernel Ingress Workload Scope
  (`examples/source_to_intent_research_kernel_ingress_workload_scope.py`)
  binding those proven shape profiles to diagnostic `workload_scope_report.v0`
  data so future performance proposals have bounded operation-family and
  shape-profile scopes while native performance claims remain blocked.
- Performance Proof Readiness now treats performance RFC, threshold-policy, and
  acceptance-criteria governance as present only after binding all accepted
  Kernel Ingress workload scopes to accepted, digest-pinned metadata;
  benchmark artifacts, executable-surface review, and native performance claims
  remain separate gates.
- Performance Proof Readiness now derives current `workload_scope` and
  `planner_overhead_report` evidence from accepted Kernel Ingress contracts
  instead of hand-coded booleans, and binds correctness, runtime-plan, and
  compiler-decision golden evidence to the deterministic Kernel Ingress golden
  report while all native performance claims remain blocked.
- Performance Proof Readiness now treats the baseline benchmark report schema
  as present only after a fail-closed schema contract check.
- Performance Proof Readiness now treats benchmark report artifacts as present
  only after all required artifact kinds are listed through a digest-bound
  repository-golden manifest; artifact loading, timing validation, and native
  performance claims remain blocked.
- Performance Proof Readiness now treats benchmark methodology as present only
  after binding measurement policy to the accepted Kernel Ingress workload
  scopes; benchmark execution and artifact evidence remain blocked.
- Performance Proof Readiness now treats versioned toolchain environment
  evidence as present only after binding repository-controlled CI, dependency,
  Docker, compiler, and compose declarations to Toolchain Environment Report
  components with SHA-256 digests; host discovery remains blocked.
- Performance Proof Readiness now treats native baseline provenance as present
  only after binding all accepted Kernel Ingress workload scopes to data-only
  native baseline candidates; native reproduction, artifact digests,
  comparison evidence, and native claims remain blocked.
- Performance Proof Readiness now treats native baseline comparison as present
  only after binding all accepted Kernel Ingress workload scopes to data-only
  comparison references; benchmark artifact loading, digest validation, timing
  comparison, and native claims remain blocked.
- Performance Proof Readiness now treats break-even workload size as present
  only after binding all accepted Kernel Ingress workload scopes to bounded,
  estimated amortization entries; CI validation, evidence digests, benchmark
  artifact loading, and planner-benefit claims remain blocked.
- Performance Proof Readiness now treats leaky-abstraction evidence as present
  only after the Kernel Ingress MVP pipeline proves HAC-IR is contract-valid
  and free of forbidden hardware-specific performance facts.
- Source-To-Intent Research Kernel Ingress Runtime Coverage Policy
  (`examples/source_to_intent_research_kernel_ingress_runtime_coverage_policy.py`)
  requiring current accepted runtime cases, backend sequences, terminal outputs,
  trace-step counts, and runtime digest fields before the Kernel Ingress proof
  slice can pass.
- Source-To-Intent Research Kernel Ingress Runtime Backend Alignment
  (`examples/source_to_intent_research_kernel_ingress_runtime_backend_alignment.py`)
  binding accepted backend sequences to trusted Runtime Executor conformance
  before the Kernel Ingress proof slice can pass.
- Source-To-Intent Research Kernel Ingress Boundary Budget proving accepted
  realistic module-shaped source buffers stay inside byte, line, AST-node, and
  AST-depth budgets, and that budget overflow rejects before extraction or
  lowering.
- Source-To-Intent Research Kernel Ingress Rejection Coverage proving current
  diagnostics and boundary-budget rejection surfaces are source-free,
  deterministic, and covered before future ingress syntax can expand.
- Source-To-Intent Research Kernel Ingress Conformance Gate proving accepted
  module-shaped source outputs pass the reusable Source Intent Frontend
  Conformance path before future ingress syntax can expand.
- Source-To-Intent Research Kernel Ingress Diagnostics proving accepted and
  rejected realistic module-shaped source cases remain source-free, bounded,
  and fail-closed before future ingress syntax can expand.
- Source-To-Intent Research Kernel Ingress Idiom Alignment proving accepted
  module-shaped source outputs remain inside already covered Triton MVP idioms
  before future ingress syntax can expand.
- Source-To-Intent Research Kernel Ingress Proof Bundle giving reviewers one
  digest-only source-free artifact for the realistic Kernel Ingress research
  slice before future ingress syntax can expand.
- Source-To-Intent Research Kernel Ingress Evidence Gate proving the focused
  Kernel Ingress proof slice is CI-bound before the global Source-To-Intent
  Research Evidence Gate accepts it.
- [First Real Triton Kernel Path](docs/FIRST_REAL_TRITON_KERNEL_PATH.md)
  (`examples/first_real_triton_kernel_path.py`) giving reviewers a compact,
  digest-bound proof for the single `mvp_pipeline` research case across Kernel
  Ingress, Source Intent re-intake, trusted runtime execution, backend
  equivalence, and fail-closed source-ingestion admission boundaries. Schema:
  `schemas/first_real_triton_kernel_path_report.v0.schema.json`; golden:
  `tests/golden/frontend/first_real_triton_kernel_path.json`; RFC:
  `rfcs/0272-first-real-triton-kernel-path.md`.
- [Real Triton First Slice Evidence Portfolio](docs/REAL_TRITON_FIRST_SLICE_EVIDENCE_PORTFOLIO.md)
  (`examples/real_triton_first_slice_evidence_portfolio.py`) binding Real
  Triton First Slice Plan, Source Ingestion Maintainer Security Review Packet,
  missing Maintainer Approval Artifact, Source Ingestion Admission Gate,
  Source Ingestion Pre-Claim Acyclicity Gate, and First Real Triton Kernel Path
  into one digest-only, catalog-safe portfolio while preserving
  `admitted = false`, `direct_source_ingestion = false`,
  `surface_opened = false`, native performance claims false, and vendor
  replacement claims false. Schema:
  `schemas/real_triton_first_slice_evidence_portfolio_report.v0.schema.json`;
  golden:
  `tests/golden/frontend/real_triton_first_slice_evidence_portfolio_report.json`;
  RFC: `rfcs/0274-real-triton-first-slice-evidence-portfolio.md`.
- [Real Triton First Slice Plan](docs/REAL_TRITON_FIRST_SLICE_PLAN.md)
  (`examples/real_triton_first_slice_plan.py`) binding Admission, Surface Gate
  Completion, Source Ingestion Quarantine, Admitting Source Ingestion RFC,
  Bounded Source Buffer API, Source Ingestion Sandbox Implementation, Parser
  Fuzz Negative Corpus, Source-Free Diagnostics Admission Tests,
  Source-To-Intent Plain-Data Output Golden, CI Replay For Admitted Slice,
  Source Ingestion Approval Criteria, Source Runtime Smoke, and Kernel Ingress
  Proof Bundle evidence by digest while identifying maintainer security review
  as the remaining missing admission evidence before `direct_source_ingestion`
  can become the first admitting Real Triton slice. Downstream maintainer
  review, approval-artifact, and admission-gate reports bind this plan by
  digest instead of being bound back into it, keeping the evidence graph
  acyclic.
- [Real Triton First Slice Admission Readiness Gate](docs/REAL_TRITON_FIRST_SLICE_ADMISSION_READINESS_GATE.md)
  (`examples/real_triton_first_slice_admission_readiness_gate.py`) binds the
  first-slice plan, maintainer review packet, missing approval artifact,
  admission gate, First Real Triton Kernel Path, first-slice evidence
  portfolio, and Objective Alpha Catalog Acyclicity Gate by digest while
  keeping admission blocked until external maintainer security review approval
  exists. Schema:
  `schemas/real_triton_first_slice_admission_readiness_gate_report.v0.schema.json`;
  golden:
  `tests/golden/frontend/real_triton_first_slice_admission_readiness_gate_report.json`;
  RFC: `rfcs/0277-real-triton-first-slice-admission-readiness-gate.md`.
- [Real Triton First Slice Maintainer Approval Request](docs/REAL_TRITON_FIRST_SLICE_MAINTAINER_APPROVAL_REQUEST.md)
  (`examples/real_triton_first_slice_maintainer_approval_request.py`) packages
  the readiness gate, maintainer review packet, missing approval artifact, and
  admission gate by digest for external maintainer review while keeping the
  request non-approving, source-free, and non-admitting. Schema:
  `schemas/real_triton_first_slice_maintainer_approval_request_report.v0.schema.json`;
  golden:
  `tests/golden/frontend/real_triton_first_slice_maintainer_approval_request_report.json`;
  RFC: `rfcs/0278-real-triton-first-slice-maintainer-approval-request.md`.
- [Admitting Source Ingestion RFC](docs/ADMITTING_SOURCE_INGESTION_RFC.md)
  (`examples/admitting_source_ingestion_rfc.py`) defining the requirements-only
  first `direct_source_ingestion` slice boundary while keeping source ingestion
  implementation and admission blocked.
- [Bounded Source Buffer API](docs/BOUNDED_SOURCE_BUFFER_API.md)
  (`examples/bounded_source_buffer_api.py`) validating source text as untrusted
  bounded data and emitting source-free metadata records while keeping
  source-to-Intent, source-to-ComputeGraph, source-to-HAC-IR, and
  source-to-runtime-plan admission blocked.
- [Source Ingestion Sandbox Implementation](docs/SOURCE_INGESTION_SANDBOX_IMPLEMENTATION.md)
  (`examples/source_ingestion_sandbox_implementation.py`) wrapping the bounded
  source buffer as an execution-free non-admitting sandbox while keeping Source
  Intent plain-data, ComputeGraph, HAC-IR, and runtime-plan outputs blocked.
- [Isolated Source Ingestion Research Worker](docs/ISOLATED_SOURCE_INGESTION_RESEARCH_WORKER.md)
  (`examples/isolated_source_ingestion_research_proof.py`) now moves the narrow
  research parser into a fixed resource-limited Linux worker, revalidates its
  Source Intent in the parent, and completes the no-fallback external package
  proof with reference correctness and backend equivalence. Production source
  ingestion, filesystem namespace isolation, and kernel network isolation
  remain false. Parent and worker:
  `src/tuc/frontend/isolated_source_ingestion.py` and
  `src/tuc/frontend/_isolated_source_ingestion_worker.py`; schema:
  `schemas/isolated_source_ingestion_research_proof_report.v0.schema.json`;
  golden:
  `tests/golden/frontend/isolated_source_ingestion_research_proof_report.json`;
  tests: `tests/test_isolated_source_ingestion_research_proof.py`; RFC:
  `rfcs/0288-isolated-source-ingestion-research-worker.md`.
- [OCI Source Ingestion Research Worker](docs/OCI_SOURCE_INGESTION_RESEARCH_WORKER.md)
  (`examples/oci_source_ingestion_research_proof.py`) closes the next process
  isolation obligation for the narrow research slice: a dedicated digest-pinned
  image runs with no network or repository mount, read-only RootFS, zero
  capabilities, no-new-privileges, seccomp, and cgroup limits; observed worker
  facts and the Compose contract must match before its Source Intent digest can
  bind to the no-fallback Systolic/Vector proof. Schema:
  `schemas/oci_source_ingestion_research_proof_report.v0.schema.json`; golden:
  `tests/golden/frontend/oci_source_ingestion_research_proof_report.json`;
  tests: `tests/test_oci_source_ingestion_research_proof.py`; RFC:
  `rfcs/0289-oci-source-ingestion-research-worker.md`. Production admission and
  production sandbox claims remain blocked pending published image provenance
  and independent security review.
- [Parser Fuzz Negative Corpus For Admitting Slice](docs/PARSER_FUZZ_NEGATIVE_CORPUS_FOR_ADMITTING_SLICE.md)
  (`examples/parser_fuzz_negative_corpus_for_admitting_slice.py`) defining
  deterministic source-free negative/fuzz seeds for the future admitting parser
  path while keeping Source Intent plain-data, ComputeGraph, HAC-IR, and
  runtime-plan outputs blocked.
- [Source-Free Diagnostics Admission Tests](docs/SOURCE_FREE_DIAGNOSTICS_ADMISSION_TESTS.md)
  (`examples/source_free_diagnostics_admission_tests.py`) proving parser
  rejection diagnostics stay source-free, reason-code based, bounded, and
  non-admitting while Source Intent plain-data output remains blocked.
- [Source-To-Intent Plain-Data Output Golden For Admitted Slice](docs/SOURCE_TO_INTENT_PLAIN_DATA_OUTPUT_GOLDEN_FOR_ADMITTED_SLICE.md)
  (`examples/source_to_intent_plain_data_output_golden_for_admitted_slice.py`)
  proving the future admitting source slice has reviewable `source_intent.v0`
  plain-data goldens while direct source ingestion remains blocked.
- [CI Replay For Admitted Slice](docs/CI_REPLAY_FOR_ADMITTED_SLICE.md)
  (`examples/ci_replay_for_admitted_slice.py`) binding the admitted-slice prerequisite artifacts to read-only GitHub Actions replay while keeping source ingestion blocked until maintainer security review approval.
- [Source Ingestion Approval Criteria](docs/SOURCE_INGESTION_APPROVAL_CRITERIA.md)
  (`examples/source_ingestion_approval_criteria.py`) defining objective, data-only approval criteria while keeping `approval_status = not_approved` and `admitted = false`.
- [Source Ingestion Maintainer Security Review Packet](docs/SOURCE_INGESTION_MAINTAINER_SECURITY_REVIEW_PACKET.md)
  (`examples/source_ingestion_maintainer_security_review_packet.py`) collecting the admitted-slice evidence chain and approval criteria into a digest-only review packet with `approval_status = not_approved`, leaving maintainer security review approval as the only external admission evidence.
- [Source Ingestion Maintainer Approval Artifact](docs/SOURCE_INGESTION_MAINTAINER_APPROVAL_ARTIFACT.md)
  (`examples/source_ingestion_maintainer_approval_artifact.py`) binding the review packet and recording `external_approval_not_supplied` while keeping source ingestion blocked.
- [Source Ingestion Admission Gate](docs/SOURCE_INGESTION_ADMISSION_GATE.md)
  (`examples/source_ingestion_admission_gate.py`) binding the review packet and missing-approval artifact into a fail-closed admission decision with `admitted = false` and `approval_artifact_present = false` until external maintainer approval exists.
- [Source Ingestion Pre-Claim Acyclicity Gate](docs/SOURCE_INGESTION_PRECLAIM_ACYCLICITY_GATE.md)
  (`examples/source_ingestion_preclaim_acyclicity_gate.py`) proving the source-ingestion First-Slice -> Review -> Approval -> Admission digest graph is acyclic before Research Scope binds it, while explicitly excluding Research Scope from the pre-claim graph.
- [Evidence Graph Acyclicity Gate](docs/EVIDENCE_GRAPH_ACYCLICITY_GATE.md)
  (`examples/evidence_graph_acyclicity_gate.py`) proving the current source-ingestion First-Slice -> Review -> Approval -> Admission -> Pre-Claim Acyclicity -> Research-Scope digest graph is acyclic, source-free, and edge-digest-only before source-ingestion readiness can be claimed.
- [Research Scope Claim Gate](docs/RESEARCH_SCOPE_CLAIM_GATE.md)
  (`examples/research_scope_claim_gate.py`) binding Objective Alpha,
  Source-To-Intent capability, performance-boundary interpretation, missing
  source-ingestion approval artifact, source-ingestion admission evidence, and pre-claim acyclicity evidence
  by digest while explicitly blocking production compiler, vendor replacement,
  native performance, source ingestion, plugin execution, generated artifact
  execution, and timeline claims.
- First real Triton kernel ingestion path.
- MVP kernel family coverage: matmul, elementwise, reduction, softmax-like.
- Correctness tests against deterministic references.
- Optional performance baselines, treated as diagnostic data rather than the
  core success metric.
- Baseline benchmark report schema for diagnostic-only timing artifacts.
- Planner Overhead Report for diagnostic compiler/planner phase separation.
- Break-Even Workload Size Report for diagnostic planning-amortization
  metadata.
- Leaky Abstraction Report for diagnostic HAC-IR boundary review.
- Native Baseline Provenance Report for diagnostic native comparison
  provenance.
- Native Baseline Comparison Report for diagnostic native comparison metadata.
- Benchmark Artifact Manifest Report for diagnostic benchmark artifact
  inventory.
- Workload Scope Report for diagnostic workload-family and problem-size
  boundaries.
- Benchmark Methodology Report for diagnostic measurement policy review.
- Toolchain Environment Report for diagnostic versioned environment review.
- Executable Backend Security Review Report for diagnostic executable-surface
  security review.
- Performance Proof RFC Report for diagnostic claim-proposal governance before
  benchmark artifacts can support a native performance claim.
- Performance Claim Threshold Policy Report for diagnostic threshold governance
  before benchmark artifacts can support "near native" or percentage claims.
- Performance Acceptance Criteria Report for diagnostic pass/fail governance
  before benchmark artifacts can count as proof evidence.
- Performance proof boundary covering leaky abstraction and planner overhead
  before native performance claims.
- Performance Proof Readiness report for future native performance proposal
  evidence.
- Performance Proof Interpretation report for the post-readiness gate that
  blocks native claims until accepted measurement interpretation exists.

Go/No-Go:

- Real Triton-style intent reaches HAC-IR without executing untrusted user code
  during metadata ingestion.
- Frontend intake is schema-versioned, bounded, and reviewable before any
  source parser, Python import, or `@triton.jit` handling is accepted.
- MVP operation-family coverage is demonstrated through frontend-originated
  metadata goldens before direct Triton syntax support is attempted.
- General Triton source parsing is blocked until a threat model, parser
  budgets, negative tests, fuzzing or property-test corpus, deterministic
  diagnostics, and sandboxing gates are in place.
- Source preflight may inspect syntax as data, but it must not produce
  `ComputeGraph`, TLIR, HAC-IR, HS-IR, runtime plans, or backend decisions.
- Preflight fuzz/property tests must keep arbitrary decoded source, invalid
  Unicode, and malicious seed cases fail-closed before source-intent IR work.
- Source Intent Intake may build `SourceIntentModule` only from already decoded
  schema-versioned plain data, not source text, files, preflight reports, or
  Python objects.
- Source Intent plain data must have a machine-readable schema artifact for
  external frontend authors; runtime validation remains fail-closed in TUC.
- Source Intent Intake fuzz/property tests must keep arbitrary JSON-like data,
  hostile source-text keys, backend hints, and broken tensor references
  fail-closed before source parsers can target the schema.
- Source Intent Intake proof artifacts must show the accepted plain-data path
  through metadata intake, HAC-IR, runtime planning, and compiler decision
  reports before any source-text parser targets the schema.
- Canonical Source Intent IR remains a data-only contract; conversion to
  metadata is allowed only through the separately reviewed
  `source_intent_to_metadata.execution_free.v0` adapter and its goldens.
- Source Intent IR to metadata conversion may start only from an already
  constructed `SourceIntentModule`; source text and preflight reports remain
  disconnected except for explicitly accepted research parser slices whose
  output is still only `source_intent.v0` plain data.
- External frontend authors must first provide Source Intent Frontend
  Conformance evidence for accepted plain data and rejected hostile cases,
  using the versioned conformance report schema.
- Source-to-intent parser proposals must satisfy the Source-To-Intent Parser
  Gate before source text can create `source_intent.v0` plain data, except for
  explicitly scoped research parser slices accepted as evidence with default
  parser intake still blocked.
- Source-to-intent parser proposals must pass the Source-To-Intent Readiness
  report before source text can influence compiler artifacts.
- Parser expansions must extend Source-To-Intent Research Diagnostics with
  source-free accepted and rejected evidence before the expanded syntax counts
  as accepted research parser scope.
- Source-To-Intent Research Readiness now tracks the first narrow parser
  research proposal as complete proposal evidence while keeping the default
  parser block intact.
- Source-To-Intent Corpus Evidence now defines accepted and rejected
  source-buffer fixtures for the first parser proof, covers all MVP operation
  families in accepted cases, and keeps the report data-only with no raw source
  or compiler artifacts.
- Source-To-Intent Property Corpus now defines the fuzz/property obligations
  for the first parser proof and binds them to the source corpus report digest.
- Source-To-Intent Parser Report now provides that final proposal-only golden,
  making the research proposal evidence complete while keeping
  `parser_enabled = false` and source parsing outside the compiler input path.
- Source-To-Intent Research Parser v0 now parses a tiny caller-provided
  Triton-like source subset into validated `source_intent.v0` plain data while
  keeping the default parser path blocked and avoiding metadata, graph,
  runtime-plan, or backend-decision output.
- Source-To-Intent Research Parser Conformance Gate now proves the
  `matmul -> elementwise` parser output slice passes Source Intent Frontend
  Conformance, and Source Intent axis attributes now allow the
  `softmax -> reduction` parser output slice to pass the same gate.
- Source Intent Axis Attributes now define neutral `attributes.axis` semantics
  for `softmax` and `reduction`, including intake validation, metadata
  conversion, schema documentation, and parser-conformance evidence.
- Source-To-Intent Research Diagnostics now binds the accepted parser slices
  and whitelisted rejected source cases to deterministic source-free diagnostic
  evidence with stable rejection reason IDs.
- Source-To-Intent Research Preflight Bridge now separates accepted pipeline,
  preflight rejection, and parser semantic rejection evidence for the same
  diagnostic cases before the parser proof can count as CI-facing evidence.
- Source-To-Intent Research Evidence Gate now binds Research Readiness,
  Research Parser Conformance Gate, and Research Diagnostics by SHA-256 digest
  before the current research parser scope counts as CI-facing proof evidence.
- Source-To-Intent Research Execution Bridge now executes the accepted
  `matmul -> elementwise` and `softmax -> reduction` parser slices through
  Source Intent re-intake, metadata conversion, runtime planning, Runtime
  Executor, and Runtime Reference Correctness without exposing raw values or
  parser compiler shortcuts.
- Source-To-Intent Research Idiom Alignment now binds those accepted parser
  slices to existing Triton Idiom Coverage and the Execution Bridge by digest,
  so parser scope cannot silently expand beyond proven MVP operation families.
- Source-To-Intent Research Proof Bundle now indexes the current readiness,
  conformance, diagnostics, Preflight Bridge, Execution Bridge, Idiom
  Alignment, Source Runtime Smoke, Kernel Ingress, Kernel Ingress Runtime
  Matrix, Kernel Ingress Conformance, Kernel Ingress Diagnostics, Kernel
  Ingress Idiom Alignment, Kernel Ingress Proof Bundle, and Evidence Gate
  artifacts by digest for review.
- Source-To-Intent Research Source Runtime Smoke now proves the accepted
  `matmul -> elementwise` and `softmax -> reduction` source buffers can execute
  end-to-end through the controlled research parser path without opening
  general Triton source ingestion.
- Source-To-Intent Research Kernel Ingress now proves realistic Triton
  module-shaped source buffers with the accepted Triton import prelude and one
  explicitly selected `@triton.jit` kernel can execute end-to-end through the
  controlled research path without evaluating imports, decorators, JIT, files,
  devices, plugins, or general module execution.
- Source-To-Intent Research Kernel Ingress Boundary Budget now records ingress
  byte, line, AST-node, AST-depth, and diagnostics budgets; accepted module
  observations stay within budget and byte/line budget overflows reject before
  extraction or lowering.
- Source-To-Intent Research Kernel Ingress Rejection Coverage now binds
  diagnostics rejection IDs and boundary-budget rejection IDs into one
  source-free coverage matrix before the Kernel Ingress Proof Bundle can pass.
- Source-To-Intent Research Kernel Ingress Runtime Matrix now binds accepted
  module-shaped source cases to backend sequences, terminal output names,
  trace-step counts, runtime plan digests, execution trace digests, reference
  correctness digests, and the Kernel Ingress E2E digest.
- Source-To-Intent Research Kernel Ingress Runtime Step Trace now binds
  accepted runtime matrix cases to operation-level planned/executed backend
  steps, public tensor names, output dtype/shape metadata, and the combined
  `mvp_pipeline` path without exposing raw source or tensor values.
- Source-To-Intent Research Kernel Ingress Runtime Evidence Bundle Index now
  binds accepted runtime step-trace cases to the standard Runtime Execution
  Evidence Bundle sections, including tensor store, manifests, reference
  correctness, and execution receipt digests.
- Source-To-Intent Research Kernel Ingress Runtime Output Closure Index now
  binds accepted Kernel Ingress runtime cases to Runtime Execution Output
  Closure, requiring public output metadata to close across Output Contract,
  Public Output Bundle, Runtime Execution Receipt, and Runtime Execution
  Evidence Bundle before the Kernel Ingress claim can pass.
- Source Intent Mixed Runtime Public Proof Bundle
  (`examples/source_intent_mixed_runtime_public_proof_bundle.py`) binds Source
  Intent plain data to mixed `systolic-sim + vector-sim` trusted execution,
  Runtime Public Output Bundle, Reference Correctness, and Backend Equivalence
  through schema `schemas/source_intent_mixed_runtime_public_proof_bundle_report.v0.schema.json`
  and golden evidence at
  `tests/golden/frontend/source_intent_mixed_runtime_public_proof_bundle.json`.
  See `docs/SOURCE_INTENT_MIXED_RUNTIME_PUBLIC_PROOF_BUNDLE.md`.
- Source-To-Intent Research Kernel Ingress Backend Equivalence now compares
  accepted Kernel Ingress Source Intent cases under a neutral `reference-cpu`
  baseline and capability-selected `linear-sim`/`vector-sim` placements,
  proving terminal public output metadata is preserved without exposing raw
  source or tensor values.
- Source-To-Intent Research Kernel Ingress Runtime Coverage Policy now binds
  the runtime matrix to required accepted cases, operation families, backend
  sequences, terminal outputs, trace-step count policy, and runtime digest
  fields before Kernel Ingress proof evidence can pass.
- Source-To-Intent Research Kernel Ingress Runtime Backend Alignment now binds
  the runtime matrix and coverage policy to trusted Runtime Executor
  conformance for `linear-sim` and `vector-sim`, so accepted backend sequences
  are not merely unchecked string labels.
- Source-To-Intent Research Kernel Ingress Conformance Gate now proves accepted
  module-shaped source outputs are ordinary Source Intent frontend payloads that
  pass accepted-case conformance and rejected backend-hint/source-text escape
  checks.
- Source-To-Intent Research Kernel Ingress Diagnostics now binds accepted
  module-shaped source cases and rejected module surfaces to stable source-free
  reason IDs for unsupported imports, import-from statements, multiple kernel
  functions, top-level side effects, and kernel-name mismatches.
- Source-To-Intent Research Kernel Ingress Idiom Alignment now binds accepted
  module-shaped Kernel Ingress outputs to existing Triton Idiom Coverage and
  the Kernel Ingress Conformance Gate by digest, so realistic input shape does
  not silently expand beyond proven MVP operation families.
- Source-To-Intent Research Kernel Ingress Proof Bundle now gives reviewers one
  digest-only source-free index for Kernel Ingress E2E, runtime-matrix,
  runtime-coverage-policy, runtime-backend-alignment, boundary-budget,
  rejection-coverage, diagnostics, conformance, and idiom-alignment evidence
  before the global proof bundle accepts the realistic module-shaped ingress
  claim.
- Source-To-Intent Research Kernel Ingress Evidence Gate now validates Kernel
  Ingress E2E, runtime-matrix, runtime-coverage-policy,
  runtime-backend-alignment, boundary-budget, rejection-coverage, diagnostics,
  conformance, idiom-alignment, and proof-bundle digest bindings as CI-facing
  evidence.
- Existing Triton compatibility is preserved within MVP scope.
- The integration strengthens the hardware-independent interface rather than
  turning TUC into a Triton fork.
- Triton idiom coverage must be represented through
  `schemas/triton_idiom_coverage_report.v0.schema.json` before source syntax or
  `@triton.jit` integration is considered.
- Performance claims remain blocked until leaky-abstraction evidence,
  planner-overhead evidence, native baseline provenance, native baseline
  comparison, correctness goldens, security review, an accepted bounded
  Performance Proof RFC Report, an accepted bounded Performance Claim
  Threshold Policy Report, an accepted bounded Performance Acceptance Criteria
  Report, and a passing Performance Proof Readiness report exist.
- Baseline benchmark reports must remain diagnostic-only unless a future native
  benchmark RFC adds separate provenance, artifact, and security gates.
- Performance proof RFC reports must remain data-only and must not include raw
  benchmark output, raw timing samples, host paths, command lines, environment
  variables, device identifiers, backend artifacts, generated code, native
  source contents, or execution permission.
- Performance claim threshold policy reports must remain data-only and must not
  include raw benchmark output, raw timing samples, host paths, command lines,
  environment variables, device identifiers, backend artifacts, generated code,
  native source contents, or execution permission.
- Performance acceptance criteria reports must remain data-only and must not
  include raw benchmark output, raw timing samples, host paths, command lines,
  environment variables, device identifiers, backend artifacts, generated code,
  native source contents, or execution permission.
- Planner-overhead reports must keep execution timing and break-even workload
  claims explicit rather than hidden in aggregate benchmark numbers.
- Break-even workload-size reports must remain data-only and must not include
  host paths, command lines, raw timing samples, raw native output, backend
  artifacts, device identifiers, benchmark report contents, or generated code.
- Leaky-abstraction reports must keep hardware-specific performance facts out
  of HAC-IR even when those facts are required for future native speed.
- Native-baseline provenance reports must remain data-only and must not include
  host paths, command lines, backend artifacts, raw output, or device-specific
  identifiers.
- Native-baseline comparison reports must remain data-only and must not include
  host paths, command lines, raw timing samples, raw native output, backend
  artifacts, device identifiers, benchmark report contents, or generated code.
- Benchmark-artifact manifest reports must remain data-only and must not include
  host paths, URLs, raw timing samples, backend binaries, generated code, or
  embedded benchmark outputs.
- Workload-scope reports must remain data-only and must not include tensors,
  host paths, raw benchmark output, backend artifacts, device identifiers, or
  hardware-specific performance knobs.
- Benchmark-methodology reports must remain data-only and must not include raw
  timing samples, host paths, environment variables, backend artifacts, device
  identifiers, or generated code.
- Toolchain-environment reports must remain data-only and must not include host
  paths, environment variables, secrets, package-manager output, device
  identifiers, backend binaries, or generated code.
- Executable-backend security review reports must remain data-only and must not
  include host paths, environment variables, backend artifact contents, device
  identifiers, dynamic-library paths, native source contents, generated code, or
  execution permission.

## Phase Zeta: Specialized Hardware Proofs

Status: future proof expansion.

Purpose: prove that HAC-IR is not merely "GPU plus simulator".

Candidate proof tracks:

- Photonic simulator: linear algebra, transfer costs, noise assumptions,
  calibration data.
- Neuromorphic simulator: sparse connectivity, event/update approximation,
  routing/configuration artifacts.
- Additional accelerators: only after capability contracts remain neutral.

Deliverables:

- Specialized capability manifests.
- Simulator-backed correctness reports.
- Noise/error-budget reports.
- Runtime plans that split linear and nonlinear work explicitly.
- Documentation showing which assumptions are backend-specific and therefore
  kept out of HAC-IR.

Go/No-Go:

- Specialized backends improve the proof of hardware independence.
- No specialized backend can redefine HAC-IR semantics for its own convenience.
- Numerical correctness and reproducibility are required before performance or
  energy claims.

## Phase Eta: External Integration And Governance

Status: in progress. Installed external planning and one bounded end-to-end
portable-compute slice are proven; organizational adoption and executable
plugin admission remain future work.

Purpose: make TUC usable by people who are not the original authors.

Deliverables:

- Organization-backed maintainer groups.
- CODEOWNERS backed by teams rather than a single maintainer.
- Backend author onboarding guide with a reproducible certification path.
- Stable installed-wheel API and CLI for the data-only backend integration
  package, verified by a standalone consumer outside the source tree.
- Stable installed-wheel API and CLI for one bounded Source Intent plus
  two-package trusted heterogeneous execution proof, verified outside the
  source tree with correctness and backend equivalence.
- Deterministic data-only Objective Delta reproduction kit and receipt,
  replayed through the installed release wheel and covered by release
  attestations and checksums.
- Versioned capability and runtime-plan schemas.
- Release artifacts with SBOM, checksums, and provenance.
- PyPI Trusted Publishing and protected tag governance.

Go/No-Go:

- A separately installed consumer can add and test a toy backend without
  modifying TUC core. **PASS for data-only capability and planning integration.**
  This leaves the external developer experience unverified.
- An installed external consumer can drive one bounded intent through two
  external capability packages and trusted heterogeneous execution.
  **PASS for Objective Delta v0 semantic integration.**
- Governance protects HAC-IR neutrality from vendor capture.
- Release and supply-chain controls are in place before broad adoption.

## Current Priority Order

1. **M0** preserved the candidate identities selected in #150.
2. **M1** completed project-controlled Linux validation and offline audits
   in #151. No external reproduction was obtained.
3. **M2** closed with the [verified PyPI release](docs/release/0.2.0/publication.json).
4. **M3** closed in #159 with [project evidence](docs/evidence/PROJECT_BACKEND_020.md)
   for the original release. The review records the package design,
   effort, negative cases and reproduced assignments without core changes.
5. **M4** closed for the [fixed CPU comparison](docs/evidence/CPU_ISA_0347.md).
   Replay the recorded outputs offline. Earlier CPU and GPU observations
   retain their original scope.
6. **M5:** evaluate planner overhead and native performance only after the
   existing methodology, provenance, security and interpretation gates are met.
7. **M6:** secure attributable acceptance of a scoped organizational pilot,
   with real workload, compatibility, operational/admission requirements and
   measured integration effort. Apply M5 when performance forms part of the claim.

The [completion plan](docs/PROJECT_COMPLETION_PLAN.md) is the canonical ordered
work queue. Existing public contracts remain supporting evidence:
[Research Onboarding Slice](docs/RESEARCH_ONBOARDING_SLICE.md),
[Research Onboarding Evidence](docs/RESEARCH_ONBOARDING_EVIDENCE.md),
[External Review Triage 2026-06-22](docs/EXTERNAL_REVIEW_TRIAGE_2026_06_22.md) and
[Objective Alpha Public Proof Bundle](docs/OBJECTIVE_ALPHA_PUBLIC_PROOF_BUNDLE.md).
Keep HAC-IR neutrality, Objective Gamma and Objective Delta passing. The
Objective Delta reproduction kit remains a separate external validation target.
Publish the Objective Delta Reproduction Kit with applicable protected releases
and keep its reduced-dependency audit path available for external review.
Simulator storage/layout/transfer proofs retain their opt-in status; broader
source, executable plugins and general devices keep their existing admission
requirements.

## Success Metrics

Measure:

- Reproducible proof milestones.
- HAC-IR neutrality and stability.
- Backend onboarding effort.
- Runtime planning explainability.
- Correctness against independent references.
- Security of input boundaries and backend integration surfaces.

Do not optimize roadmap decisions for:

- GitHub stars.
- Raw benchmark wins.
- Vendor-specific feature depth.
- Social reach.
- Premature hardware-specific performance claims.

## Strategic Risks

### Risk: Becoming Another Compiler

Mitigation: every phase must preserve the master-plan framing: compiler work is
only useful when it advances hardware-independent compute.

### Risk: Vendor Capture

Mitigation: keep vendor details outside HAC-IR and route them through
capabilities, manifests, HS-IR, backend implementations, and runtime plans.

### Risk: Architecture Inflation

Mitigation: no architecture without a runnable artifact or an explicit security
gate.

### Risk: Simulator Illusion

Mitigation: simulator demos must include numerical correctness, independent
references, and reproducible golden reports.

### Risk: Runtime Planning Complexity

Mitigation: keep rule-based deterministic planning until candidate scoring is
testable and explainable.

### Risk: Leaky Abstraction And Planner Overhead

Mitigation: do not claim native performance parity until
[Performance Proof Boundary](docs/PERFORMANCE_PROOF_BOUNDARY.md) is satisfied
and
[Performance Proof Readiness Report](docs/PERFORMANCE_PROOF_READINESS.md)
passes.
Hardware-specific optimization details must stay outside HAC-IR, and planning
overhead must be measured separately from execution time.

### Risk: Insecure Plugin Surface

Mitigation: do not add auto-discovery, dynamic imports, dynamic libraries,
subprocesses, device access, or artifact execution without a dedicated security
RFC, sandbox model, and negative tests.
