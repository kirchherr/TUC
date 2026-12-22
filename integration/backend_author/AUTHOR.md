# Backend author record

Provide a short written account alongside `backend.json` and `receipt.json`.
Keep sensitive data and local machine paths out of the submission.

## Authorship and design

- Who designed the package, and what is their relationship to the TUC project?
- Where can a reviewer inspect the package revision and its development history?
- Which workload motivated the backend? What do the supported operations mean?
- What are the numerical, layout, memory and transfer assumptions?
- Which cases did you expect to fail, and why? Which case best distinguishes
  the package from existing examples?

## Installation and effort

- Record the OS, architecture, Python version, TUC version and kit revision.
- Record the package SHA-256 from the receipt, the installed CLI result and
  the operation assigned in each planning probe.
- How long did setup, authoring and debugging take? Which steps needed help?
- Did the integration require any TUC changes? List any missing capability,
  incorrect diagnostic or reproduction obstacle, including failed attempts.

## Reviewer record

The reviewer records the source of the submitted files, their own clean
installation, the result of `--check`, the negative cases and the observed
assignments. Identify who controls both runs. Check the history for original
design and absence of TUC core changes. Note unresolved questions and give
a reason for accepting or deferring [M3](../../rfcs/0346-project-controlled-backend-validation.md).
Retain the package and receipt unchanged. Project review can close M3 for
0.2.0. Review any later claim of independent authorship separately.
