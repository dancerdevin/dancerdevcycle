# Maintenance Pipeline extraction recommendation

Defer the coordinator until a project has a recurring maintenance queue. Start
with one serial run that calls the project's installed Surface Bugs, Bugs and
Chores, and Cluster Review and Fix workflows. Each child owns its selection
judgments, review, checks, and scoped writes. The coordinator owns which
complete unit can run next, the shared budget, and the record needed to stop
and resume.

The source review and retained runs showed several kinds of partial progress.
An audit can finish its reviews and still have a pending publication receipt.
An implementation batch can pass its local checks with a confirmed branch push
and an unconfirmed PR create. A hosted check read can show success for an exact
head while the coordinator's checkpoint remains unresolved. Cleanup can finish
while any of those obligations stays open. Preserve those distinctions in the
handoff so an operator can continue from the affected operation. Recheck
that all required evidence is current at publication, including any checks
started after the review was recorded.

## What to carry over

| Area | Recommendation |
| --- | --- |
| Admission and budgeting | Reuse the design for deterministic selection among reviewed units, complete cohorts, a single active child, and a completion reserve. Validate the handoff before reservation, including the identity fields the next operation needs. Forecast the remaining review, checks, publication, and cleanup from comparable work. Defer a unit that cannot fit intact. |
| Checkpoint and resume | Preserve stable parent and child identities, the pinned input and authority, acknowledged outcomes, and exact outstanding obligations in a versioned run record. Keep completed work and later observations visible. Revalidate dependent evidence when a base, head, tested merge, cohort, or relevant configuration changes. |
| Project-owned workflow hooks | Ask the installed children for eligible selections and exact outcomes. Let the project configure labels, claims, write authority, required checks, CI observation, and owned-resource release through its existing procedures. Pass those results through with their source and scope. |
| Existing kit contracts | Use the existing rules for independent review, issue eligibility, complete audit cohorts and overlap groups, focused checks and regression proof, exact Git source and unions, write readback, and cleanup. Keep those rules with their owners. |
| Deferred runtime mechanics | Leave native host installers, privileged helpers, quota tracking, historical ledger migrations, automatic hosted repair, and concurrent child scheduling outside the first port. Revisit them when a pilot identifies a concrete need. |

[Child workflows](maintenance-workflows.md) ·
[Git source and cleanup](git-source.md#reconcile-and-clean-up) ·
[Hosted verification](verification.md#observe-hosted-checks) ·
[GitHub write recovery](github-operations.md#reconcile-an-interrupted-write)

The source inspection did not establish redistribution clearance for the
original implementation. Any direct reuse of code or instructions depends on
permission covering those files and dependencies. The recommendation can be
implemented from the kit's public contracts with original code, examples, and
tests.

## First serial port

1. At startup, resolve the repository, default branch revision, installed
   child workflows, available roles and project procedures, explicit write
   scope, time and batch limits, and completion reserve. Keep startup
   capability evidence separate from any later operation result.
2. Ask the children for bounded selection proposals. Reserve one complete
   proposal with its exact base, ordered issue or PR cohort, known owners and
   branch targets where the child needs them, and a remaining cost estimate.
   Include pending audit and review work in admission so implementation
   cannot consume every slot. Recheck the reservation when the child starts.
3. Run the installed child with the reserved identity and scope. Keep the
   run record and minimum evidence needed for readback in project-owned
   storage that survives deletion of scratch. Checkpoint
   the exact review, gate, and effect identifiers as they become durable.
   For an external write, retain its intent before dispatch and read back its
   exact effect. If the effect is uncertain, hold the affected work. Continue
   independent units only after the original writer is quiescent and their
   inputs and authority are verified.
4. On wind-down, stop new admissions and close out the active child's bounded
   work. Report review, local checks, publication, hosted observation, and
   owned-resource release separately. Preserve active PR worktrees and other
   deliberately retained resources. On a linked resume, load accepted work
   and open obligations, refresh only affected evidence, and reconcile
   outstanding effects before another dispatch. A resume uses explicit
   authority and a fresh budget.

A project can start with review-only or local-only work. Shared receipts,
issue and PR writes, and repair pushes each rely on the authority the
installed workflow requires. A missing capability or incompatible evidence
format leaves the dependent step pending and gives the operator a specific
reason to resolve it.

## Evidence for adoption

Use the fictional Tool Library and the existing child exercises. Replay the
serial coordinator against a controlled provider and owned local Git
checkouts, then try it on a bounded project run. Verify the first supported
harness end to end before documenting support for another.

| Case | Evidence to preserve |
| --- | --- |
| Successful cycle | One trace covers a complete Surface Bugs cohort, one independently reviewed and verified Bugs and Chores unit, and one complete Cluster Review and Fix group. Record ordered reservations, exact heads and union, child reviews and required gate receipts, authorized write readback, current hosted evidence where required, owned cleanup, and terminal parent and child states. Show one otherwise eligible unit deferred intact at the completion reserve. |
| Interrupted cycle | Withhold the acknowledgement after a fixture write takes effect. Let an independent child finish after quiescence, finalize what can be finalized, and resume from the same records. Show recovery of exactly one effect, no duplicate dispatch, and fresh verification of a moved PR head before using hosted evidence. Replay an ambiguous readback that keeps the affected write pending. Include a kept PR worktree and prove the temporary union is released independently. Check that a missing required target is refused before reservation. |

[Existing maintenance exercises](phase-4-maintenance.md) ·
[Interrupted GitHub write exercises](phase-4-github-recovery.md)

Use two consecutive maintenance windows as an initial adoption threshold.
In each window, the project should have at least one ready fix batch,
one open PR review group, and one merged-PR cohort worth auditing. Time a
manual round with the installed workflows before adding a coordinator. The
project should be able to fund a bounded run that covers a complete unit of
each kind, including independent review, required checks, applicable hosted
observation, a bounded repair allowance, and time to close or hand off the
run. If the workload or budget falls short, run the installed workflows
individually and record where coordination would have saved operator time.
