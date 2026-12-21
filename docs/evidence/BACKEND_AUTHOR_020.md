# M3 project rehearsal with the published TUC 0.2.0 wheel

**Status** — The project reproduced the [example receipt](../../integration/backend_author/expected_receipt.json)
outside the checkout. M3 remains open for an independent developer's
package and an attributable review under [RFC 0343](../../rfcs/0343-acceptance-led-roadmap.md).

## Installed test

The project used two fresh Linux x86-64 environments under Ubuntu WSL with
CPython 3.12.3. Each installed NumPy 2.4.4 and the [published TUC wheel](../release/0.2.0/publication.json)
offline with hash checking. Neither installation used an editable checkout.
A module placed in the working directory on `PYTHONPATH` did not override
the installed package in isolated mode.

The [author kit](../../integration/backend_author/README.md) uses the
[Gamma interface](../OBJECTIVE_GAMMA_EXTERNAL_INTEGRATION.md). Both
`tuc.integration` and the installed `tuc-backend-verify` produced the same
report for the original bytes. The kit checks a separate set of cases on
copies with the original capability manifest. It leaves the original package
and the fixed Delta execution portfolio unchanged.

| Input or result | SHA-256 |
| --- | --- |
| Published wheel | `ee28960379611e1c20ccef9b08fbf298119accf388005c9045956e680a1ce2a6` |
| [Example package](../../integration/backend_author/row_statistics.json) | `e3c1cd955bb426c35caf0fcc6cdec0ea06e3586e9e3c7db2e046e2429f4114e7` |
| Original API and CLI output | `93f5073164b52bf701fe948f5da164ea4b37893f0b256a21047e7c6cd2437fce` |
| Reproduced receipt | `437083e1b563212ef0b21b39097dfab7d128655aa09602e0693fddfedcc7adf2` |

For each installed Python source file under `tuc/`, the kit hashes its
bytes. It hashes the resulting list of lowercase SHA-256 values, two spaces
and wheel-relative paths, sorted by path with LF endings. The reference
digest covers the 169 Python files of the released wheel. This check detects
source changes in the tested installation. A reviewer still needs a trusted
interpreter, environment, kit and wheel.

Eight author cases matched. Of twenty operation and layout pairs, four
were supported, ten rejected the operation and six rejected the layout.
The row-major reduction and elementwise probes both selected
`row-statistics`. All six invalid variants were rejected. A separate
project example with two cases, matrix multiplication and row-major and
column-major inputs selected its declared backend on the row-major probe.

The second environment regenerated the receipt byte for byte. Twelve
additional checks rejected a changed package, changed authorship field,
symlink, FIFO, malformed JSON, unknown field, duplicate key, excess
nesting, oversized file, unsupported softmax probe, column-only package
and added TUC source file.

## Planning limits found during onboarding

- The [v0 package probe](../../src/tuc/backends/integration_package.py)
  constructs an operation with a layout. The [movement estimator](../../src/tuc/compiler/movement.py)
  requires an axis for softmax. A package that declares reduction first can
  pass its first probe and still fail when softmax is planned. The kit
  tests each declared family and withholds the receipt in that case.
- The [movement attributes](../../src/tuc/ir/memory.py) set the estimator's
  row-major layout before partitioning. The column-only example passed the
  support checks but missed the assignment. The receipt separates layout
  diagnostics from the row-major plans. It also excludes the fallback name
  `reference-cpu` from author assignments to avoid an ambiguous match.

[Regression tests](../../tests/test_backend_author_kit.py) cover these
limits. The kit does not change the compiler, execute a backend, authorize
plugins or establish hardware behavior. The remaining M3 evidence is an
independently authored integration, its development history, effort and
obstacles, and a fresh review using the [author record](../../integration/backend_author/AUTHOR.md).
