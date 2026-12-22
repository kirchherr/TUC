# Measurement scoring backend design

TUC prepared [this package](backend.json) with Codex for a project-controlled
test of the released interface. The package describes a hypothetical backend.
No external author, private measurements or backend implementation took part.

## From workload to cases

The [pilot model](../../../integration/measurement_pilot/example/model.json)
maps four features to one score. Its FP32 projection multiplies a 1 by 4
row by a 4 by 1 weight matrix. It then adds a scalar bias. Use those
operation names, `project` and `add_bias`, for the two positive cases.
A separately supplied host buffer is assumed to be dense and row-major.
The output stays in host RAM. The manifest prefers matrix multiplication.
There is no transfer, calibration or noise model in this test.

The [kit example](../../../integration/backend_author/row_statistics.json)
accepts reductions and vector input. This package rejects both and accepts
matrix multiplication. Reject column-major, blocked and unknown layouts
for the projection, and a vector bias. Reject reduction even on row-major
input. Reject softmax on blocked input as an unsupported operation before
considering its layout.

## Predictions recorded before replay

- Eight author cases match. The first accepted operation selects
  `measurement-affine`.
- Of the 20 operation and layout pairs, two are supported, eight fail
  the layout check and ten fail the operation check.
- Both row-major probes select `measurement-affine`. No fallback counts.
  All six verifier controls are rejected.
- The second installation reproduces the receipt. An altered package
  or a forged independent-authorship field must fail comparison.

These are family and layout checks on TUC's symbolic probes. The interface
does not encode the model's actual tensor shapes, bias semantics or score.
Numerical results belong to the separate [pilot observation](../PROJECT_REPRODUCTION_9FB35EF.md).
