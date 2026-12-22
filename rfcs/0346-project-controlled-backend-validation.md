# RFC 0346 — Project validation of backend integration for TUC 0.2.0

This decision amends M3 in [RFC 0343](0343-acceptance-led-roadmap.md).
It applies the [M1 approach](0344-project-controlled-release-validation.md)
to the installed data-only integration contract. The normal protected
merge of the decision and its reviewed evidence records acceptance.

## Question and scope

Can TUC describe the operation families of a specific workload as a new
backend package, verify its predictions and reproduce the compiler's
assignments using only the published distribution?

The project can answer that question itself. It cannot infer how easily
someone outside the project could do the work. Independent authorship
remains a separate, optional result. Claiming it requires a separately
controlled author, attributable development history and a fresh review.
Two accounts controlled by the same person give the same project origin.

## Exit criteria

1. Record the project as both author and reviewer. Describe the workload,
   design choices, development history, effort, obstacles and any help.
   Provide a new package with positive cases and both kinds of rejection.
   Explain how it differs from the [kit example](../integration/backend_author/row_statistics.json).
2. Use the original [0.2.0 wheel](../docs/release/0.2.0/publication.json),
   the pinned dependency and the verifier from [#158](https://github.com/kirchherr/TUC/pull/158).
   Install outside the checkout in a fresh environment. Check the installed
   source digest. Any required change to TUC core leaves this M3 open.
3. Require agreement of the installed API and CLI, the declared cases,
   all 20 operation and layout diagnostics, a real compiler assignment
   for each declared family at row-major input and all six rejection
   controls. No fallback counts as the declared backend. Keep the
   [planning limits](../docs/evidence/BACKEND_AUTHOR_020.md) visible.
4. In a second fresh installation reproduce the receipt from the original
   package, compare every byte and reject altered input and altered evidence.
   Retain package, receipt, input identities, environment observations and
   the review decision. Keep `independent_authorship_verified` false.
5. Review the evidence and limitations through the ordinary PR process.
   Unresolved mismatches keep the milestone open. Revalidate affected
   inputs if the distribution, verifier or package changes.

## Unchanged boundaries

The compiler uses symbolic planning probes. No backend code, device or
pilot data is executed. M3 confers no numerical, performance, deployment
or organizational claim. The master plan's external integration question
remains open. M4 still requires a distinct physical target, M5 its own
performance protocol and M6 attributable acceptance by an outside organization.
No release, repository rule or runtime permission changes.
