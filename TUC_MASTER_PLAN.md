# TUC Master Plan

## The Universal Compute

Adaptive strategic master plan

Version: Living document

Status: Active

This document is the strategic north star for TUC. When roadmap items,
implementation ideas, or backend proposals conflict with this plan, this plan
wins until it is deliberately revised through the RFC process.

The bounded model-session audit advances reproducibility by giving reviewers a
committed, standard-library-only reconstruction of fixed execution evidence.
It does not substitute local replay for independently controlled reproduction.

Capability-planned bounded model artifacts connect reusable model data back to
the hardware-independent planning layer. Fixed parameters and variable inputs
remain explicit while backend capabilities determine inert source artifacts;
execution authority stays outside the compiler result.

Portable bounded model artifact bundles make that result transferable as
canonical, integrity-bound data. They preserve explicit model, capability,
parameter, input, output and artifact identities while leaving persistence,
compilation and execution under a separate caller-controlled boundary.

Portable bounded model artifact requests bind concrete variable inputs and
fixed parameter bits to that transferable compiler result. Their identities
make a later application boundary inspectable without granting execution
authority or claiming device result equivalence.

The bounded model application protocol bridge connects these input identities
to the existing checked CPU protocol and preserves request-bound output data.
Its data admission remains separate from native execution provenance and
independently verified numerical correctness.

## Mission

TUC exists to explore whether compute intent can become more stable than the
hardware it runs on.

The project aims to create an open, hardware-independent compute layer that can
survive multiple generations of accelerator architectures.

The goal is not to build another compiler.

The goal is to reduce dependency on proprietary software stacks that emerge
with every new hardware generation.

## Core Thesis

Historically:

```text
New Hardware
    ->
New SDK
    ->
New Compiler
    ->
New Runtime
    ->
New Lock-In
```

TUC explores an alternative:

```text
Compute Intent
        ->
The Universal Compute
        ->
Capability Description
        ->
Runtime Planning
        ->
Hardware
```

Hardware should describe capabilities.

Software should describe intent.

TUC should perform the translation.

## Strategic Identity

TUC is not:

- a CUDA competitor
- a Triton fork
- a GPU compiler
- a benchmark project
- an optimization project

TUC is:

- a compute abstraction layer
- a hardware capability framework
- a runtime planning system
- an execution orchestration layer
- an experiment in hardware independence

## Research Claim Boundary

TUC's near-term objective is not to replace CUDA, ROCm, XLA, TVM, IREE, MLIR,
or production vendor compiler stacks.

The research objective is narrower and falsifiable: prove that a
hardware-independent compute interface can preserve source intent, expose
capability-driven planning decisions, and attach enough evidence that frontend
intake, runtime execution, and performance-boundary claims can be reviewed
without trusting opaque backend behavior.

Open proof obligations include:

- a narrow Source-to-Intent parser that turns caller-provided source buffers
  into `source_intent.v0` plain data without importing, evaluating decorators,
  executing `@triton.jit`, or producing `ComputeGraph` directly
- leaky-abstraction evidence showing which performance facts stay outside
  HAC-IR and which backend decisions are allowed in HS-IR/runtime planning
- planner-overhead and performance-boundary evidence before any native
  performance claim is accepted
- external review and conformance evidence before claiming ecosystem
  compatibility

The narrow Source-to-Intent obligation now has a stronger research prototype:
one realistic bounded module is parsed in a fixed, resource-limited Linux
worker, independently revalidated in the parent, and carried through the
no-fallback Systolic/Vector package portfolio with reference correctness and
backend equivalence. This closes process isolation for the current research
slice, not production admission. Filesystem namespaces, kernel network
isolation, syscall filtering, broader parser coverage, and independent
security approval remain open before any production source-ingestion claim.

The current narrow slice now also crosses a dedicated OCI boundary with
kernel-observed network and filesystem isolation, seccomp,
no-new-privileges, zero capabilities, non-root identity, and cgroup limits.
Its Source Intent digest is bound to the no-fallback Systolic/Vector execution
proof. This establishes a practical kernel-isolated research path while
retaining an explicit boundary: published image provenance, independent
security review, broader syntax coverage, and production admission are not yet
claimed.

The protected release path now builds the same worker as a `linux/amd64` OCI
Image Layout archive, verifies its descriptor graph and fixed non-root runtime
configuration without extraction, generates a dedicated CycloneDX SBOM, and
configures GitHub OIDC provenance and SBOM attestations. The same GitHub-hosted
run must independently execute GitHub CLI verification against a policy-bound
repository, signer workflow, commit, ref, issuer, predicate, and runner class,
then emit a bounded receipt. This closes release-path verification readiness
for the research artifact. An executed protected release run, external
consumer verification, public registry publication, production source
ingestion, and a production sandbox remain outside the claim.

## Non-Negotiable Principles

### Principle 1

Hardware neutrality is more important than hardware support.

If a hardware-specific optimization damages neutrality, reject it.

### Principle 2

The abstraction layer is more valuable than any individual backend.

Protect HAC-IR.

### Principle 3

Capabilities matter more than implementations.

TUC reasons about what hardware can do, not how hardware does it.

### Principle 4

Every generation of hardware should be able to integrate without redesigning
TUC.

### Principle 5

Proofs are more important than plans.

Working demonstrations outrank architecture documents.

## Strategic Assets

### Asset A: HAC-IR

Purpose: represent compute intent independently of hardware.

Requirements:

- deterministic
- inspectable
- stable
- hardware-neutral

### Asset B: Backend Capability Model

Purpose: allow hardware to describe itself.

Never force hardware-specific assumptions into HAC-IR.

### Asset C: Runtime Planning

Purpose: determine:

- where work executes
- why work executes there
- movement costs
- execution costs
- error implications

### Asset D: Open Integration Layer

Purpose: reduce the cost of integrating future hardware.

## Adaptive Development Framework

Before every feature, ask:

```text
Does this increase hardware independence?
```

If no, deprioritize.

Then ask:

```text
Does this strengthen HAC-IR?
```

If no, require strong justification.

Then ask:

```text
Would a future hardware vendor benefit from this?
```

If no, question whether it belongs in the core.

## Critical Success Metrics

Do not measure:

- GitHub stars
- followers
- social media reach
- sponsorships

Measure:

- abstraction quality
- backend onboarding effort
- runtime planning quality
- hardware neutrality
- proof milestones

## The Proof Ladder

Every development cycle should move one level upward.

### Level 0: Architecture

Question: can the concept be described?

### Level 1: Prototype

Question: can the concept be implemented?

### Level 2: Proof

Question: can the concept work?

### Level 3: Validation

Question: can another person reproduce it?

### Level 4: Integration

Question: can another developer extend it?

### Level 5: Adoption

Question: can another organization use it?

## Current Strategic Objective

### Current delivery focus

The bounded model-to-CPU path now has portable capability declarations,
bundles, requests, reusable sessions and an installed single/batch CLI. Its
merged engineering baseline is `3324f72390c3e5711f1be519fa400dfe906df621`.
[RFC0343](rfcs/0343-acceptance-led-roadmap.md), amended for 0.2.0 by
[RFC0344](rfcs/0344-project-controlled-release-validation.md), and the
[project completion plan](docs/PROJECT_COMPLETION_PLAN.md) prioritize a frozen
candidate, project-controlled reproduction and reviewed delivery. Independent
validation remains a separate claim. Governance configuration, eligible
review ownership and release provenance are explicit exit requirements.

The [M3 project review](docs/evidence/PROJECT_BACKEND_020.md) covered the
installed backend contract. The [M4 CPU comparison](docs/evidence/CPU_ISA_0347.md)
showed that one fixed program produced identical bits on x86-64 and AArch64.
Independent backend authorship remains a separate goal. The wider mission
continues through separately reviewed performance evidence and acceptance
of a real workload by an outside organization.

### Objective Alpha

Build the smallest unarguable proof.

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

Success means mathematical correctness, not performance.

Native performance parity is a later proof class. It requires separate leaky-
abstraction evidence, planner-overhead evidence, native baseline provenance,
benchmark methodology, benchmark artifacts, and executable-backend security
review before TUC may claim competitive hardware speed. Until those exist, the
Performance Proof Readiness report remains blocked.

### Objective Gamma

Prove installed external integration without opening executable plugin trust.

Target:

```text
built TUC wheel
    ->
external data-only backend package
    ->
stable public API and CLI
    ->
capability and planning conformance
    ->
deterministic PASS
```

Current result: **PASS** for the Backend Integration Package v0 boundary. The
consumer in `integration/objective_gamma` is copied outside the repository and
run against a force-installed wheel in an isolated temporary environment. Both
`tuc.integration` and `tuc-backend-verify` must reproduce the same report while
the verifier proves that TUC was not imported from the source tree. The design
and claim boundary are documented in
`docs/OBJECTIVE_GAMMA_EXTERNAL_INTEGRATION.md` and
`rfcs/0291-objective-gamma-external-integration.md`.

This is Level 4 integration evidence for data-only capability and planning. It
does not admit external code, plugins, devices, native execution, or performance
claims.

### Objective Delta

Prove one complete portable-compute slice through the installed distribution
without opening executable plugin trust.

Target:

```text
built TUC wheel
    -> bounded Source Intent
    -> two external data-only backend packages
    -> capability-driven heterogeneous plan
    -> fixed trusted executor projection
    -> explicit layout conversion
    -> correct and backend-equivalent result
    -> digest-only PASS
```

Current result: **PASS** for the fixed Portable Compute Public API v0 boundary.
The standalone consumer in `integration/objective_delta` runs outside the
repository against a force-installed wheel. Both `tuc.portable_compute` and
`tuc-prove-portable-compute` must reproduce the same closed metadata-only
report while preserving the external package plan separately from its trusted
`systolic-sim -> vector-sim` execution projection.

This strengthens Level 4 from installed planning evidence to installed
end-to-end semantic evidence for one bounded research slice. It is not Level 5
adoption and does not admit arbitrary source, external code, native artifacts,
physical devices, or performance claims. See
`docs/OBJECTIVE_DELTA_INSTALLED_PORTABLE_COMPUTE.md` and
`rfcs/0292-objective-delta-installed-portable-compute.md`.

The Objective Delta Reproduction Kit now prepares the external validation
step. The release workflow builds a deterministic data-only experiment,
replays it through the installed wheel, requires a byte-identical receipt, and
attests both artifacts. This is release-side reproducibility infrastructure,
not evidence that an independent organization has already reproduced TUC.
That claim remains blocked until separately provenanced external evidence is
reviewed. See `docs/OBJECTIVE_DELTA_REPRODUCTION_KIT.md` and
`rfcs/0293-objective-delta-reproduction-kit.md`.

The reduced-dependency audit path provides a complementary same-project
implementation of the fixed external contract. A standalone standard-library
script reads the Source Intent, both data-only packages, and public numerical
test vector; it separately reconstructs placement, layout conversion, and the
`2 x 2` result without importing TUC or NumPy. This lowers the audit burden
and makes third-party reimplementation practical, but it does not satisfy the
pending independent-organization requirement. See
`docs/OBJECTIVE_DELTA_AUDIT_PATH.md` and
`rfcs/0294-objective-delta-reduced-dependency-audit-path.md`.

## Critical Milestones

### Milestone 1: Proof Of Abstraction

Required artifact:

```text
examples/proof_of_abstraction.py
```

Output:

- Proof metadata
- Input graph
- HAC-IR
- Backend assignments
- Transfer plan
- Result
- Reference result
- PASS

Validation artifact:

```text
tests/golden/proofs/proof_of_abstraction.txt
```

Additional Objective Alpha proof artifact:

```text
examples/proof_of_reduction.py
```

Validation artifact:

```text
tests/golden/proofs/proof_of_reduction.txt
```

### Milestone 2: Real Triton Integration

Transition:

```text
Real Triton Kernel
        ->
bounded Source-to-Intent parser
        ->
Source Intent IR
        ->
Frontend Adapter
        ->
HAC-IR
```

After this milestone, TUC becomes significantly more credible as a research
proof. It still does not become a CUDA replacement.

### Milestone 3: Backend Author Test

Question: can an external developer integrate a backend without modifying the
TUC core?

If no, the architecture is not ready.

Current result: **PASS for capability and planning integration through both
the repository proof and an installed-wheel external consumer; executable
backend admission remains blocked.** The data-only contract is documented in
`docs/BACKEND_INTEGRATION_PACKAGE.md`. The runnable proof
`examples/backend_integration_package.py` consumes the portable reference
package `examples/backend_packages/external_vector.v0.json` without a core
change or plugin import. Its fail-closed contracts are
`schemas/backend_integration_package.v0.schema.json` and
`schemas/backend_integration_package_report.v0.schema.json`; the deterministic
result is frozen at
`tests/golden/backend_integration_package/external_vector_report.json` and the
decision is recorded in `rfcs/0282-backend-integration-package.md`.

The Level 4 distribution boundary is closed by
`docs/OBJECTIVE_GAMMA_EXTERNAL_INTEGRATION.md`, the public `tuc.integration`
API, the installed `tuc-backend-verify` command, and the standalone consumer at
`integration/objective_gamma`. The standard suite builds and installs the wheel
outside the source tree and rejects any source-import escape or report drift;
the unchanged CI and release workflows both require that suite. Decision:
`rfcs/0291-objective-gamma-external-integration.md`.

Objective Delta extends that installed boundary through one complete trusted
heterogeneous execution proof. `tuc.portable_compute`,
`tuc-prove-portable-compute`, and `integration/objective_delta` join bounded
Source Intent, both data-only external packages, the no-fallback source plan,
trusted simulator projection, layout conversion, correctness, and backend
equivalence in one closed report. Decision:
`rfcs/0292-objective-delta-installed-portable-compute.md`.

This proves the external ownership boundary for capability declaration,
negative conformance, compiler selection, and one bounded installed semantic
execution slice. It does not prove a native ABI, vendor code execution, device
access, or performance.

### Milestone 4: Heterogeneous Execution Proof

Target:

```text
GPU
+
Specialized Backend
```

working together.

Backend Package Execution Admission first proved the transition from one
external capability package to a digest-bound trusted executor projection. Its
historical evidence remains
`docs/BACKEND_PACKAGE_EXECUTION_ADMISSION.md`,
`examples/backend_package_execution_proof.py`,
`schemas/backend_package_execution_admission_report.v0.schema.json`,
`schemas/backend_package_execution_proof_report.v0.schema.json`,
`tests/golden/backend_package_execution/admission_report.json`,
`tests/golden/backend_package_execution/proof_report.json`, and
`rfcs/0283-backend-package-execution-admission.md`.

Backend Package Execution Portfolio now proves the stronger no-fallback
composition path:

```text
external-systolic -> external-vector
        |                  |
        v                  v
  systolic-sim ------> vector-sim
```

The package boundary is exact and data-only, the intermediate
`blocked -> row_major` layout conversion remains explicit, execution uses only
fixed trusted simulators, and Runtime Backend Equivalence passes against the
all-CPU baseline.

A separate opt-in runtime proof now moves that conversion from plan-only
metadata into bounded trusted simulator execution. Runtime Materialized Layout
Conversion preflights the full edge before kernels run, reconstructs the
planned padded `2 x 2` blocked representation, converts it to read-only
row-major storage for `vector-sim`, verifies exact logical values, and binds the
run to passing Backend Equivalence. It explicitly separates graph-level
`float32` movement bytes from the prototype executor's internal `float64`
buffer bytes. This strengthens the practical heterogeneous runtime claim while
remaining non-native, non-device-resident, and non-performance evidence. The
legacy non-materialized executor evidence remains stable. See
`docs/RUNTIME_MATERIALIZED_LAYOUT_CONVERSION.md` and
`rfcs/0295-runtime-materialized-layout-conversion.md`.

Runtime Materialized Transfer now advances the same proof from representation
change to explicit data movement. The opt-in runtime preflights the complete
transfer and conversion plan, converts the systolic projection to target-ready
row-major form, copies it into a distinct read-only simulator buffer for the
`reference-cpu` consumer, and requires terminal Backend Equivalence. The
closed report binds plan, materialized trace, output metadata, conversion
evidence, and equivalence without exposing values. `device_sram` and
`host_ram` remain simulator placement labels, not observed physical residency.
See `docs/RUNTIME_MATERIALIZED_TRANSFER.md` and
`rfcs/0296-runtime-materialized-transfer.md`.

Runtime Materialized Allocation now advances the memory-planning proof from
reviewed data into bounded execution. The opt-in runtime rebuilds the complete
Lifetime, Allocation Plan, Budget, Request, Admission, Receipt, and
Reconciliation chain before allocating storage. It preallocates one private
host-process NumPy buffer per slot, releases each produced value at its proven
last use, and reuses one slot for a later non-overlapping tensor generation.
Terminal output snapshots pass Reference Correctness, while storage identities,
values, addresses, pointers, and handles remain private. Kernel temporaries and
output snapshots are explicitly excluded from the persistent-slot memory claim;
native allocation, devices, and performance remain open. See
`docs/RUNTIME_MATERIALIZED_ALLOCATION.md` and
`rfcs/0297-runtime-materialized-allocation.md`.

Runtime Heterogeneous Storage Plan now provides the missing physical planning
bridge between mixed-domain movement and materialized allocation. It gives
produced values, layout staging, and transfer-target staging separate lifetimes
on an ordered event timeline, keeps both copy endpoints live at movement
boundaries, and sizes odd blocked tensors through the trusted 2x2 tile model.
The canonical double-slice proof reuses three role-isolated slots and reduces
planned reservation from 344 to 208 bytes without allocating memory or
executing a backend. See `docs/RUNTIME_HETEROGENEOUS_STORAGE_PLAN.md` and
`rfcs/0298-runtime-heterogeneous-storage-plan.md`.

Runtime Materialized Heterogeneous Storage now executes that accepted plan as
one bounded opt-in vertical proof. Five private preallocated NumPy slots carry
eight produced, layout-staging, and transfer-target lifetimes; fixed 2x2
blocked storage preserves explicit padding, and three slot generations are
reused only after their planned releases. Both terminal outputs pass independent
Reference Correctness and all-CPU Backend Equivalence. The closed report also
reconstructs and binds Materialized Layout Conversion and Materialized Transfer
evidence. Planned `float32` capacity remains separate from private simulator
`float64` capacity, while native allocation, physical residency, and
performance remain open. See
`docs/RUNTIME_MATERIALIZED_HETEROGENEOUS_STORAGE.md` and
`rfcs/0299-runtime-materialized-heterogeneous-storage.md`.

Bounded GPU Observation Proof v0 now records the first controlled physical
execution bridge without opening the normal runtime. Objective Delta's fixed
public `2 x 2` `float64` `matmul -> elementwise identity` workload is bound to
two reviewed
`sm_70` SASS kernels in a digest-pinned, compute-only, single-device container
with no network or repository mount. The first accepted `PASS` observation now
binds the completed local driver-security prerequisite, no-kernel preflight,
shared-display acknowledgement, two-kernel execution, CPU-reference match, and
reviewed sanitized evidence. This is a fixed hardware observation, not a
general native backend, portable-device proof, or performance claim. See
`docs/BOUNDED_GPU_OBSERVATION_PROOF.md` and
`rfcs/0300-bounded-gpu-observation-proof.md`.

Bounded Cross-Architecture GPU Proof v0 now tests whether that fixed semantic
bridge survives a change in physical CUDA architecture without adding dynamic
target selection. A separately source-bound `sm_86` SASS-only profile passed
the same no-kernel preflight, two-kernel execution, and CPU oracle as the
accepted `sm_70` profile. The aggregate binds both report and image digests to
one workload-manifest digest while recording two architectures, one vendor,
same-maintainer ownership, and no independent reproduction. This strengthens
the hardware-interface feasibility argument but does not establish
cross-vendor portability, arbitrary-program support, native performance, or
the universal-compute thesis. See
`docs/BOUNDED_CROSS_ARCHITECTURE_GPU_PROOF.md` and
`rfcs/0301-bounded-cross-architecture-gpu-proof.md`.

Bounded Compiler-Emitted GPU Proof v0 now closes one exact frontend-to-physical
code-generation path. The already admitted float32 Matmul-plus-ReLU Source
Intent payload is canonicalized and semantics-checked, lowered by a
deterministic fixed-template emitter into exactly two CUDA kernels, compiled
ahead of time as PTX-free `sm_86` SASS, and observed on one physical GPU. The
terminal result passed an independent CPU reference under the existing
hardened device boundary. This is evidence that compiler-emitted code can join
the bounded proof chain; it does not admit arbitrary Source Intent, a general
CUDA backend, runtime code generation, normal-runtime device execution,
cross-vendor portability, production use, independent reproduction, or native
performance. See `docs/BOUNDED_COMPILER_EMITTED_GPU_PROOF.md` and
`rfcs/0302-bounded-compiler-emitted-gpu-proof.md`.

Bounded Compiler Target Equivalence Proof v0 now tests whether that exact
compiler-emission claim survives a materially different target contract. The
same canonical Source Intent and fixed workload are emitted into exactly two
C11 functions, compiled by a digest-pinned GCC 14.2.0 builder into a static
`x86_64` ELF, and executed in a hardened device-free `scratch` container. The
C11 result and the accepted CUDA/SASS result both pass independent reference
semantics, and a closed aggregate requires identical Source Intent and
workload provenance across them. This is the first compiler-emitted non-CUDA
target result, not a universal hardware, cross-ISA, cross-vendor, performance,
production, or independent reproduction proof. See
`docs/BOUNDED_COMPILER_TARGET_EQUIVALENCE_PROOF.md` and
`rfcs/0303-bounded-compiler-target-equivalence-proof.md`.

RFC 0305 implements the next distinct source-program experiment:
Matmul-plus-axis-1-Sum through the existing research parser to typed Source
Intent and deterministic C11. Its explicit native procedure passed an
independent reference, ASan/UBSan and three wrong-code probes on 2026-09-09.
RFC 0306 adds actual physical sm86 CUDA execution of that same program on
2026-09-10: two generated kernels, exact reference agreement and three
wrong-code rejections. Both target observations bind the same Source Intent
and vector. RFC 0307 extends the unchanged generated functions to twenty
fixed input vectors plus a baseline replay on both targets, all passed on
2026-09-10. A frozen-output mutant passes the original vector and fails the
next one; C11 also passes the portfolio under ASan/UBSan. This remains
fixed-shape same-maintainer research evidence. RFC 0308 adds A[33,7], B[7,5],
y[33] with fresh lowering and actual two-target execution on 2026-09-14:
twenty vectors plus replay, multi-block CUDA coverage and three wrong-code
controls all passed; C11 also passed ASan/UBSan. RFC 0309 now covers ten
non-exact FP32 cases plus replay on both targets with unchanged generated
code: 363 output checks, 298 rounding witnesses, all within an a priori
rational-reference error budget, and five rejected negative controls per
target. C11 also passed ASan/UBSan. RFC 0310 now executes separate and
explicit-FMA variants on both targets: 61 differing output pairs, 726 passing
scalar checks within unchanged intervals and six rejected negative controls,
including silent fallback. The candidate has its own execution policy; the
old no-FMA contract remains unchanged. RFC 0311 now executes a source-derived
Matmul -> ReLU -> reduction chain on both native targets: 363 scalar checks,
33 calls and seven rejected controls per target, including misplaced ReLU.
C11 also passes ASan/UBSan. RFC 0312 now derives native compute dispatch from
checked core assignments, with common HAC-IR and distinct buffer bindings:
363 scalar checks and twelve rejected controls per target, including five
plan faults before generated calls. C11 also passes ASan/UBSan. PR #108 has
integrated the original #101 through #107 commits into `main`. RFC 0313 now
adds checked boundary I/O around this native dispatch: 33 host bindings on C11,
22 uploads and 11 downloads (13156 bytes) on physical CUDA. Both native targets
pass 363 scalar checks and twenty negative controls; C11 also passes ASan/UBSan.
Missing output completion fails even after all kernels run. The bounded operator
plan distinguishes address space from physical RAM technology and leaves
latency/energy unmeasured. Core partition planning is not yet extended to
external I/O in RFC 0313. RFC 0314 now adds a separate opt-in core residency
schedule joining external bindings, copies, assignments and publication. Actual
GPU Matmul -> CPU ReLU -> GPU reduction passes the same 363 scalar checks as
all-C11, with 22 GPU calls, 11 CPU calls and 55 completed copies across ten cases
plus replay. Fourteen C11 and fifteen mixed controls reject, including a missing
projection download before the CPU consumer. C11 sanitizers and the full core
typecheck pass. Existing partition dumps, numerical contracts and default native
admission remain unchanged. RFC 0315 now runs all eight CPU/GPU placements of
that same graph in one native matrix image, selected by existing typed overrides.
HAC-IR and arithmetic remain identical. The matrix passes 2904 scalar checks;
all 144 C11/matrix negative controls and 19840 native contract bitflip rejections
pass, as do C11 sanitizers. Planned logical copies vary from 0 to 2516 bytes per
run, without claiming speed or optimal placement. RFC 0316 now adds immutable
native fanout with two required outputs. Three same-image matrix profiles pass
726 scalar checks each; gccc completes eleven projection downloads for twenty-two
CPU consumers. All 84 C11/matrix controls reject, and C11 sanitizers plus 8736
native contract bitflip rejections pass. Existing core code and evidence remain
unchanged. RFC 0317 fixes the next fan-in source/plan/numerical candidate with
six placements; its pure fixtures still contain no native observations.
RFC 0318 now passes C11 and six same-image physical profiles joining the two
ReLU producers at Matmul. The matrix totals 2178 scalar checks, 1590 rounding
witnesses and 132 CPU/132 GPU calls. All 179 fault controls and two invalid
selectors reject; C11 sanitizers and 16032 native contract-field bitflip probes
pass. Thirty-seven new bounded metadata files preserve the actual observations
and source/image bindings. Producers remain sequential, and prior evidence,
candidate fixtures and core admission defaults remain unchanged.
Independent reproduction, dynamic shapes and performance claims remain open.
RFC 0319 now adds reusable lowering of bounded typed HAC-IR DAGs to C11/CUDA
primitives and a digest-bound manifest with canonical residency events. The
compiler supports static Matmul/ReLU/row-Sum composition within explicit
operation, shape, memory and arithmetic budgets. A new seven-operation graph
and an exhaustive placement reference suite exercise topology independence;
twelve fixed family/shape cases have a dedicated isolated C11 conformance route.
Source emission does not admit execution, and CUDA observations from earlier
fixed emitters do not cover this compiler. See `docs/BOUNDED_DAG_COMPILER.md`.
See `docs/BOUNDED_NATIVE_FANIN.md`, `docs/BOUNDED_NATIVE_FANOUT.md`,
`docs/BOUNDED_NATIVE_PLACEMENTS.md`,
`docs/BOUNDED_MIXED_NATIVE_RESIDENCY.md`, `docs/BOUNDED_NATIVE_IO_PLAN.md`,
`docs/BOUNDED_PLAN_NATIVE_BRIDGE.md`,
`docs/BOUNDED_COMPOSED_CHAIN.md`,
`docs/REDUCTION_FMA_VARIANT.md`,
`docs/REDUCTION_FP32_CONTRACT.md`,
`docs/BOUNDED_REDUCTION_SHAPES.md`,
`docs/REDUCTION_INPUT_PORTFOLIO.md`,
`docs/BOUNDED_REDUCTION_C11_PROOF.md` and `docs/BOUNDED_REDUCTION_CUDA_PROOF.md`.

Bounded Source-To-Target Execution Proof v0 now joins that target evidence to
the accepted isolated OCI intake of one fixed Triton-shaped module. The source
is treated as inert data, the frontend and both targets are bound by the exact
same canonical Source Intent digest, and all current frontend provenance is
revalidated before the aggregate can pass. This closes one inspectable
source-to-executed-target research path without admitting arbitrary source, a
general parser, normal-runtime device execution, native performance,
production use, universal hardware support, or independent reproduction. See
`docs/BOUNDED_SOURCE_TO_TARGET_EXECUTION_PROOF.md` and
`rfcs/0304-bounded-source-to-target-execution-proof.md`.

Evidence:

`docs/BACKEND_PACKAGE_EXECUTION_PORTFOLIO.md`,
`examples/backend_package_execution_portfolio.py`,
`examples/backend_packages/external_systolic.v0.json`,
`schemas/backend_package_execution_portfolio_report.v0.schema.json`,
`tests/golden/backend_integration_package/external_systolic_report.json`,
`tests/golden/backend_package_execution_portfolio/proof_report.json`, and
`rfcs/0284-multi-package-execution-portfolio.md`.

This materially advances Milestones 3 and 4 and closes the fixed physical GPU
observations across two same-vendor architecture classes plus one exact,
digest-bound source-to-target slice on both `sm_86` CUDA/SASS and static
`x86_64` C11. External package code, arbitrary source or compiler-emitted
programs, a general native backend, cross-ISA or cross-vendor physical
portability, specialized physical targets, independent reproduction, and
native performance remain unexecuted or unproven.

The Source Intent Backend Package Portfolio now closes the frontend-to-package
gap in the same milestone:

```text
Source Intent -> HAC-IR -> external package portfolio
              -> trusted heterogeneous execution
              -> public outputs + reference correctness + equivalence
```

It runs from `examples/source_intent_backend_package_portfolio.py` and is
documented by `docs/SOURCE_INTENT_BACKEND_PACKAGE_PORTFOLIO.md`, with
`schemas/source_intent_backend_package_portfolio_report.v0.schema.json`,
`tests/golden/frontend/source_intent_backend_package_portfolio_report.json`,
and `rfcs/0285-source-intent-backend-package-portfolio.md`. This is the first
single live proof connecting neutral frontend intent to independently declared
heterogeneous capability ownership without fallback or external code
execution.

The Triton Research Backend Package Portfolio now advances that result from
plain frontend data to the fixed realistic syntax slice:

```text
bounded Triton module text -> Source Intent -> HAC-IR
  -> external package portfolio -> trusted heterogeneous execution
  -> public output + independent correctness + equivalence
```

Evidence is provided by
`docs/TRITON_RESEARCH_BACKEND_PACKAGE_PORTFOLIO.md`,
`examples/triton_research_backend_package_portfolio.py`,
`schemas/triton_research_backend_package_portfolio_report.v0.schema.json`,
`tests/golden/frontend/triton_research_backend_package_portfolio_report.json`,
and `rfcs/0286-triton-research-backend-package-portfolio.md`. Source remains a
bounded research input: module imports, decorators, JIT, external packages, and
native backends are not executed, and production source ingestion remains
unadmitted.

RFC 0287 closes the first source-value semantic gap: the fixed Triton
`tl.where(x > 0, x, 0)` form is represented as neutral
`elementwise_kind=relu`, mapped to the bounded runtime kernel, and checked with
negative-valued inputs against an independent reference. Exact redundant
`tl.where(x > 0, x, x)` is modeled as identity; every other `where` form fails
closed. This keeps the research proof honest without widening source admission.

## Strategic Risks

### Risk A: Becoming Another Compiler

Mitigation: focus on abstraction.

### Risk B: Vendor Capture

Mitigation: keep vendor logic outside HAC-IR.

### Risk C: Architecture Inflation

Mitigation: no architecture without implementation.

### Risk D: Simulator Illusion

Mitigation: require numerical correctness.

### Risk E: Scope Explosion

Mitigation: always pursue the smallest proof.

## Architectural Guardrails

Never hard-code these assumptions inside HAC-IR:

- NVIDIA assumptions
- AMD assumptions
- photonic assumptions
- neuromorphic assumptions

Backend-specific concepts belong in:

- manifests
- capabilities
- backend implementations

They do not belong in:

- HAC-IR semantics
- compiler-neutral passes

## MLIR Relationship

TUC does not compete with MLIR.

TUC may eventually build on MLIR.

Strategic position:

```text
Frontend
    ->
TUC
    ->
MLIR
    ->
Backend
```

MLIR is infrastructure.

TUC is abstraction.

## Long-Term Success Definition

The project succeeds when the following statement becomes true:

> A hardware company concludes that integrating with TUC is faster, cheaper,
> and less risky than building a new compiler and runtime stack from scratch.

At that moment, TUC becomes infrastructure.

## Final Rule

Whenever uncertainty appears, return to the mission:

```text
Compute Intent
        ->
The Universal Compute
        ->
Any Hardware
```

Everything else is implementation detail.
