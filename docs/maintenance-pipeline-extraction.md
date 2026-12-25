# Maintenance Pipeline extraction recommendation

**Defer the pilot.** Keep using the [standalone workflows](maintenance-workflows.md).
We have no comparison of two consecutive manual maintenance windows from a
prospective adopter showing that coordinating them would save enough work.
The food pantry soundboard, the [intended first port](https://github.com/dancerdevin/dancerdevcycle/issues/1),
is a candidate for measurement if it needs maintenance. Its workload is unknown.

An [earlier one-hour rehearsal](https://github.com/dancerdevin/dancerdevcycle/issues/71)
finished a merged-PR audit and an independently reviewed fix in about 42
minutes. No open PRs qualified for group review. Required CI and cleanup
were confirmed, yet the parent run remained partial because an earlier
reserved batch never started. That shows why a project might benefit from
coordinating two workflows. It tells us little about the time an operator
would save over running them by hand.

## When to reconsider

Compare [two consecutive manual windows](manual-maintenance.md) on the
same project. Consider a bounded, opt-in pilot only when the project meets
all three conditions below.

1. At least two of the same workflows have a complete eligible unit in
   both windows. Count whole Surface Bugs cohorts, Bugs and Chores
   units and Cluster Review and Fix overlap groups. If only one workflow
   recurs, use its standalone entry, however long its queue.
2. In both windows the operator repeats material work that a coordinator
   could remove. For example, rebuilding the list of held and finished
   issues repeatedly delays the next batch. Identify the specific work and
   time at stake. Required review, fresh eligibility checks and CI waits
   still cost time. Try a clearer handoff first if that would solve it.
3. Each window can fund a complete unit from each recurring workflow in
   the proposed rotation, including independent review, required checks,
   any authorized publication before its cutoff, applicable observation
   or an explicit handoff, and cleanup. Budget for coordination too. Keep groups
   intact and leave speculative savings out of the estimate.

Keep the original **all three workflows in both windows** threshold when
the project's reason to adopt is to guarantee a turn for each queue, for
example when open PR reviews would otherwise be crowded out. Require the
budget for that full rotation too. Always exercise all three together in
the [controlled proof](#evidence-for-adoption).

Record the maintainer's decision with the two window records, the specific
handoff to improve, the proposed time limit and what would change the call.
Until a maintainer explicitly opts in, [#72](https://github.com/dancerdevin/dancerdevcycle/issues/72)
stays conditional. Approval to build a pilot grants no live run or write
authority and establishes no harness support.

## What to carry over

The source review and retained runs showed several kinds of partial progress.
An audit can finish its reviews and still have a pending publication receipt.
An implementation batch can pass its local checks with a confirmed branch push
and an unconfirmed PR create. A hosted check read can show success for an exact
head while the coordinator's checkpoint remains unresolved. Cleanup can finish
while any of those obligations stays open. Preserve those distinctions in the
handoff so an operator can continue from the affected operation. Recheck
that all required evidence is current at publication, including any checks
started after the review was recorded.

| Area | Recommendation |
| --- | --- |
| Admission and budgeting | Reuse the design for deterministic selection among reviewed units, complete cohorts, a single active child, and a completion reserve. Validate the handoff before reservation, including the identity fields the next operation needs. Forecast the remaining review, checks, publication, and cleanup from comparable work. Defer a unit that cannot fit intact. |
| Checkpoint and resume | Preserve stable parent and child identities, the pinned input and authority, acknowledged outcomes, and exact outstanding obligations in a versioned run record. Keep completed work and later observations visible. Revalidate dependent evidence when a base, head, tested merge, cohort, or relevant configuration changes. |
| Project-owned workflow hooks | Ask the installed children for eligible selections and exact outcomes. Let the project configure labels, claims, write authority, required checks, CI observation, and owned-resource release through its existing procedures. Pass those results through with their source and scope. |
| Existing kit contracts | Use the existing rules for independent review, issue eligibility, complete audit cohorts and overlap groups, focused checks and regression proof, exact Git source and unions, write readback, and cleanup. Keep those rules with their owners. |
| Deferred runtime mechanics | Keep credentials and the storage engine with the project. Leave host installers, privileged helpers, quota tracking, ledger migrations, automatic repair and parallel scheduling outside the pilot. |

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

If approved, start with one harness. The coordinator chooses the next
whole unit, keeps one child active at a time and owns the shared budget
and handoff. The installed children own eligibility, review, checks and
effects. Ask the project for authenticated inventory, source and ownership
evidence, review roles, verification procedures, cleanup receipts and a
durable [operation record](shared-workflow-contracts.md#recovery-and-readback).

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

Use only effects covered by both the run grant and the
[child's authority](shared-workflow-contracts.md#write-authority).
Preserve read-only and local-only limits. Check claims, issue writes,
audit receipts, branch pushes and PR creation against their exact targets.
Permission to observe CI grants no repair push. A missing capability or
incompatible record leaves the affected step pending. A human decides
when to merge.

## Evidence for adoption

After implementation, [test the installed entry point](https://github.com/dancerdevin/dancerdevcycle/issues/73)
with the fictional Tool Library, a controlled provider and owned local Git
checkouts. Separate child exercises cannot prove recovery across workflows.

| Case | Evidence to preserve |
| --- | --- |
| Successful cycle | One trace covers a complete Surface Bugs cohort, one independently reviewed and verified Bugs and Chores unit, and one complete Cluster Review and Fix group. Record ordered reservations, exact heads and union, child reviews and required gate receipts, authorized write readback, current hosted evidence where required, owned cleanup, and terminal parent and child states. Show one otherwise eligible unit deferred intact at the completion reserve. |
| Interrupted cycle | Withhold the acknowledgement after a fixture write takes effect. Let an independent child finish after quiescence, finalize what can be finalized, and resume from the same records. Show recovery of exactly one effect, no duplicate dispatch, and fresh verification of a moved PR head before using hosted evidence. Replay an ambiguous readback that keeps the affected write pending. Include a kept PR worktree and prove the temporary union is released independently. Check that a missing required target is refused before reservation. |

[Existing maintenance exercises](phase-4-maintenance.md) ·
[Interrupted GitHub write exercises](phase-4-github-recovery.md)

With separate approval, compare a bounded project run against the manual
windows. Look for two useful units under one parent with no operator rescue
and verified closeout or an explicit continuation. Report assistance and
partial outcomes even when the checks pass. Limit any support claim to the
harness and behavior verified end to end. Revisit
[automatic repair](https://github.com/dancerdevin/dancerdevcycle/issues/74)
only after demonstrated need and separate approval.
