# RFC 0344 — Project-controlled validation of TUC 0.2.0

Proposed for normal review on 2026-12-15. This changes the M1 exit criterion
and the M2 description of the result in
[RFC 0343](0343-acceptance-led-roadmap.md) for the bounded 0.2.0 delivery.
The subsequent [RFC 0346](0346-project-controlled-backend-validation.md)
changes M3 separately. The original scope of this decision is preserved below.

## Decision

An independent operator is unavailable. The project will complete its own
validation and state who ran it. Independent reproduction remains an optional
additional result. The release owner can proceed to M2 after a normal review
of the project evidence. The review must identify the limits of that evidence.

1. Use the exact source, archive, wheel, dependency lock, consumer scripts
   and verifier selected in [PR #150](https://github.com/kirchherr/TUC/pull/150).
   Verify the original protected build, its checksums and signed statements.
   Preserve the distinction between that wheel and wheels built by ordinary CI.
2. Run the fixed core, session and installed CLI experiments again on a fresh
   project-controlled Linux x86-64 runner after the candidate review. Install
   the supplied wheel outside the checkout. Record the workflow, commit, job,
   host, Python, Docker, runtime, cgroup and filter observations. Assess the
   actual host and outstanding fixes within their observed scope.
3. Check all three numerical packets with the existing offline auditor.
   Require the same record digest, rejection controls and session and CLI
   lifecycle results specified by the [completion plan](../docs/PROJECT_COMPLETION_PLAN.md).
   Retain the actual data and hashes independently of CI retention. Compare
   against the earlier run and explain any differences. Replaying a saved
   receipt alone cannot document another execution.
4. Review the run origin, input identities, offline results and limitations
   in an ordinary protected PR. The merge records the project decision.
   Discrepancies stay open until resolved. Any changed candidate or procedure
   requires review and renewed validation for the affected scope.

## What this decision permits

Release notes can identify the candidate as tested by TUC on the documented
Linux configuration. Disclose that independent reproduction was unavailable.
Both external-origin and independent-acceptance fields remain false in all
project observations. An optional later external claim still needs evidence
of separate control and an attributable fresh run. The same applies to the
separate Objective Delta experiment.

The [project evidence](../docs/evidence/PROJECT_REPRODUCTION_9FB35EF.md)
also covers a synthetic measurement pilot. It supplies no operational
acceptance, time savings or evidence about actual measurements.

## Unchanged controls

There is no change to compiler or runtime admission, numerical precision,
historical receipts, provenance, repository protections or publishing
permissions. A project-controlled run confers no host security certification.
The release owner must review outstanding image and host findings before
publication. M2 still requires a reviewed publisher, a verified PyPI binding,
the accepted package identities and the ordinary protected release and
environment approvals. M3 through M6 retain their own evidence requirements.
