# Bring a backend to TUC 0.2.0

Describe your backend in one JSON file. The installed TUC compiler checks
your predictions about supported operations and input layouts, then shows
which backend it selected for each supported operation family. A reviewer
can repeat the checks using the same two data files and their own copy of
this kit. No checkout, Docker, GPU or TUC source changes are needed.

## Run the reference package

Start in this directory on Linux x86-64 with CPython 3.12 and the standard
`venv` tooling. Use a fresh environment. The two hashes in
[requirements.txt](requirements.txt) select the published TUC wheel and
the Linux NumPy wheel. For an offline install, set `PIP_NO_INDEX=1` and
`PIP_FIND_LINKS` to a trusted directory containing both wheels.

```bash
python3.12 -m venv .venv
.venv/bin/python -I -m pip install --only-binary=:all: --require-hashes -r requirements.txt
.venv/bin/python -I -m pip check
.venv/bin/python -I verify.py row_statistics.json --check expected_receipt.json
```

You should see `PASS - receipt reproduced`. The [reference](row_statistics.json)
describes a hypothetical row statistics backend. Its reduction and elementwise
operations accept row-major and vector inputs. It declares row-major output
in host RAM. Inspect the [receipt](expected_receipt.json).

| Evidence | What you should see |
| --- | --- |
| `original_report` | All eight author cases match. The public API and installed CLI return identical bytes. |
| `support_diagnostics` | Four supported pairs, six layout rejections and ten operation rejections. |
| `planning_probes` | Both row-major probes select `row-statistics`. |
| `rejected_controls` | All six changes to the valid package are rejected. |

The probe uses symbolic tensors. The example makes no claim about reduction
axes, numerical results, layout conversion, calibration or throughput.

## Describe your own backend

Start with a copy of `row_statistics.json`. Follow the
[package schema](https://github.com/kirchherr/TUC/blob/v0.2.0/schemas/backend_integration_package.v0.schema.json)
and keep the interface, schema and policy fields unchanged.

1. Choose your own `package_id`, `package_version` and capability `name`.
   Use a backend name distinct from TUC's fallback `reference-cpu`.
2. Declare operations, preferred operations, input layouts, output layouts
   and memory domain. Preferences must be a subset of supported operations.
   Record the assumptions behind these choices in [AUTHOR.md](AUTHOR.md).
3. Replace the cases with your own predictions. Include at least one
   acceptance and one rejection, with up to 32 cases in all. Use unique
   identifiers such as `sum_rows` that begin with a letter and contain only
   letters, digits and underscores. Set `expected_supported` to true only
   for `accepted`. TUC checks the operation first, so an unsupported operation
   always yields `unsupported_operation_kind`. A supported operation on an
   unsupported layout yields `unsupported_layout`.
4. Save the package as a regular UTF-8 file named `backend.json` in the
   current directory. Use at most 64 KiB. Keep credentials, paths, personal
   information, executable code and plugin metadata out of the file.

Run the following commands after editing the copy.

```bash
.venv/bin/python -I verify.py backend.json > receipt.json
.venv/bin/python -I verify.py backend.json --check receipt.json
```

A rejection exits with code 2. Only share the output after both commands
succeed. Any edit to the package, including whitespace, changes its file
digest. Generate a fresh receipt after each edit.

## Read the result

The public v0 verifier builds a planning probe from the first accepted case.
The kit first preserves the report on your original bytes. It then builds
separate case lists from the same manifest to check all four operation
families against all five input layouts. It puts a different supported
row-major operation first in each probe. Each plan records the actual
assignment and the digest of the package used for that probe.

Two limits of the released package affect what you can demonstrate.

- The movement estimator sets `row_major` before assignment. Other layouts
  have support diagnostics only. A column-only backend cannot demonstrate
  its assignment here. Declare only layouts that your backend supports.
- A softmax probe requires an axis that the v0 package cannot supply.
  The kit rejects such a claim even if a different first case passes.
  Report this as an integration obstacle if it applies to your backend.

The kit checks the installed Python source bytes against the 169 modules in
the published wheel. It tests rejection of execution permission, embedded
code claims, a plugin field, an unknown schema, an incorrect diagnostic and
a duplicate key. It uses the installed console script in a separate process
for the original package and the execution permission check. The package
itself remains data. Verification grants no permission to execute a backend.

## Review a submission

Use your own trusted copy of the kit and a new environment. Obtain only
`backend.json`, `receipt.json` and the author's written account. Keep them
outside the environment. Never install a submitted program, dependency list
or wheel. Run the second command above. It recomputes the receipt and compares
every byte. The verifier never imports an author module or executes a
submitted script.

For [M3](../../rfcs/0346-project-controlled-backend-validation.md), TUC can
design and review its own new package. Record the design history, effort,
obstacles, results of both installations and any required core changes.
The receipt always leaves `independent_authorship_verified` false. Independent
authorship is optional and requires separate evidence of origin and control.
For a complete example, see the [measurement package review](../../docs/evidence/PROJECT_BACKEND_020.md)
with the original package, receipt and both installation records.
