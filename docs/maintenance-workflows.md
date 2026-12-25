# Maintenance workflows

Bugs and Chores implements a batch of ready issues. Cluster Review and Fix checks how open
pull requests work together. Surface Bugs audits work that has already merged. For one named
implementation-ready issue, use Issue Pipeline. [Issue-to-design workflow contracts](issue-to-design.md)

Keep the scope, decision gates, write authority, and outcome evidence consistent in Codex and
Claude Code. The harness controls how it asks questions and resumes work. Merging remains a
human action. [Shared workflow contracts](shared-workflow-contracts.md)

Use the [maintenance template setup guide](maintenance-template-setup.md) to render these workflows into a project.
If you regularly switch between workflows, [measure the handoff](manual-maintenance.md)
before considering a [serial Maintenance Pipeline](maintenance-pipeline-extraction.md#when-to-reconsider).
The kit currently provides the standalone entries only.

## Bugs and Chores

**Select a batch.** Start from a verified default-branch revision and the project's issue
inventory, or a set of issues named by the user. Use configured bug and chore labels to
identify candidates, use verified eligibility evidence for unmapped categories, and exclude
the configured deferred label. Confirm that each issue is open, its premise
holds, its decisions are settled, and its prerequisites are present at the chosen base. Check
labels, assignments, active branches, and linked PRs for deferrals and existing work. Treat
another contributor's claim as a blocker. Compare proposed changes by file and behavior, and
size the batch to leave time for independent review and verification. Bundle overlapping work
only when it can be reviewed and shipped as one bounded change. Otherwise defer the affected
issues and explain why. For a selection-only request, return the proposed batch and reasons.

**Recheck the whole selection.** Record preferences separately from limits such
as "only these issues" and keep the limits on resume. Before each claim and
start, refresh the ordered units and every bundled member against current
source, discussion, labels, assignees, refs and linked work. Named issues
must still qualify. Hold blocked bundles and their dependents, revalidate
the remaining batch and repeat affected review. Continue with independent
work that fits.

**Explain each hold.** Give the evidence and next check. Identify the changed
behavior, unanswered question and decision owner, missing prerequisite, or
competing claim. A short budget defers work for this run only. Keep time
and claim skips local. For other reasons, sharing an assessment requires
[versioned guidance](maintenance-template-setup.md#map-issue-holds) and
explicit authority. Track the comment and label independently in the
[operation record](shared-workflow-contracts.md#recovery-and-readback).

**Claim and review each unit.** The coordinator drafts a plan for each implementation unit.
Independently review every plan against the issue, selected base, and batch scope. Where the run authorizes claims, assign each
eligible issue and confirm the assignment before creating isolated worktrees. Under
local-only authority, verify eligibility and report
assignment as skipped. Implement the reviewed plans and independently review the exact
resulting branch commits. Run project-selected focused checks and required dependent checks
on those commits. For fixes, record regression evidence against the applicable pre-fix
source. If a unit grows, conflicts with another unit, or exposes an unresolved decision,
preserve the work and defer that unit.

**Preserve independent work.** Keep [path claims per branch](git-source.md#keep-path-claims-with-their-branches)
and [recover each PR](github-operations.md#recover-pr-creation) separately.
After a required check fails, retain the failed branch and owner. Recheck
independence, renew plan and exact head review independently and repeat
branch checks before verifying the reduced union, even for one survivor.
See the [one-head publication exercise](partial-publication.md#failed-sibling-before-publication).

**Verify the batch and follow CI.** Compose one integration union from the selected base and
the exact reviewed branch heads in ascending issue-number order. Use the lowest issue
number for a bundled unit. Recompute the applicable focused check scope for
the union and verify cleanup of the owned integration checkout. A conflict, failed required
check, or unresolved cleanup blocks the affected publication. When the remaining units can
proceed independently, verify their new exact roster. Repeat affected review and checks after a
repair. An authorized implementation run can publish the verified heads and follow their
required PR CI. Keep deferred sibling-issue filings under their own authority. Release local
test resources before waiting for CI. Exclude covered issues from fresh
intake. To resume CI, start at the verified publication, confirm ownership
and the open PR's current refs, then follow the
[required attempts](verification.md#observe-hosted-checks). A CI follow-up
does not authorize another publication or a repair.

**Handoff.** Return the selected and excluded issues, claims, reviewed branches and commits,
scoped branch and union results, and cleanup outcome. For any published PR, record the
confirmed PR identity and current CI state. Preserve unresolved cases with the revision,
evidence, and next action needed to continue.

## Cluster Review and Fix

**Select and group open PRs.** Start with the complete PR inventory in the requested scope
and authenticate the base and head of each selected PR. When a file inventory is truncated
or unverified, keep that gap visible and withhold readiness for the affected scope. Form
groups from shared paths and real behavioral dependencies. Include both paths of a rename
when finding overlaps. Keep required overlap groups together when clustering or deferring
work. Follow short pages to a verified end and check caps and movement.
Take the transitive closure of overlaps and dependencies. A missing comparison
can conceal a link even to an apparent singleton. Record what was selected,
excluded, or deferred.

**Review under the right authority.** Inspect the exact PR heads independently and trace the
affected behavior across the cluster. An advisory request is read-only. In a write-enabled
run, scoped review comments and deduplicated issue follow-ups are available under the run's
authority. Review-only PRs still take part in review and integration where their source can
be tested safely. Repair pushes are limited to eligible same-repository branches owned by
the authenticated user, explicitly named by the user in that repair run, or opted in by the
PR author. Verify any author opt-in before using it. Treat other branches as review-only
and hand their findings to the author.

**Verify repairs and integration.** Apply only prescribed, authorized fixes. Bind each repair
and regression check to its actual pre-fix and candidate revisions, and obtain an independent
review of the resulting changes. Use a guarded fast-forward push to an authorized head.
[Recover the push](github-operations.md#recover-a-cluster-repair) separately
from readiness. Refresh the entire inventory, including excluded PRs.
Reselect on any unexpected change. Even for the expected replacement,
independently re-review and recheck the current remote heads. Run the
applicable focused integration checks on the union of the exact base
and cluster heads in ascending PR-number order. If an integration failure implicates an
eligible branch, allow one bounded
repair round and repeat selection and union verification. Keep the cluster blocked if the
recheck fails or the fix belongs to a review-only branch.

**Observe required hosted checks.** Before assessing overall readiness, use the
configured hosted procedure for each applicable published PR in scope. Bind
observations to the current head and the tested base or merge when available.
If required observations are unavailable or incomplete, report the local results
and leave overall readiness unresolved. See [hosted verification](verification.md#observe-hosted-checks).

**Report by revision.** Wait for the repair result and renewed review before
posting a final verdict. An earlier update must identify the last verified
revision and the open question. Recover each comment independently. See
the [interrupted repair exercise](cluster-recovery.md).

**Handoff.** Record the exact heads, verdicts, repair commits, push acknowledgements, checks,
and union result. A rejected repair remains blocked until the resulting head is verified and
accepted. Preserve the original attempt and distinguish a local commit, a confirmed remote
push, and an unknown push or rollback. Read back an uncertain effect before retrying. Report
verified findings and the unresolved repair or integration evidence even when the cluster
cannot be declared ready.

## Surface Bugs

**Select merged PRs and pin the audit.** Use explicit PRs or a bounded chronological window
from the project's default branch. Check existing shared receipts to distinguish work already
swept from work still pending. Record the selected PRs, their exact merge commits, and the
immutable audited baseline. The merge commit identifies the change under review. The baseline
identifies the source used to trace behavior and run any focused reproduction.

Count pending PRs before applying the cap. Report holds separately and take the oldest
eligible PRs first. Show both oldest entries and which eligible PRs fell beyond the cap.
A held PR remains unswept while a complete independent window proceeds. An empty eligible
window earns no batch or completion credit. Preserve the original ordered cohort and each
review's coverage when resuming an interruption.

**Review, confirm, and deduplicate.** Examine each selected change and trace the behavior
through affected consumers and comparable paths at the audited baseline. Use focused tests
or other project evidence when they help confirm a finding. If the source, metadata, or
reproduction is unavailable, record what is still verified and leave the dependent judgment
open. Keep plausible concerns separate from confirmed defects. Combine repeated observations
of the same cause before proposing filings.

Check existing issue coverage even on a read-only run. Read the full issue and match the
underlying cause. If the inventory is incomplete, an independently verified match can
establish coverage. An unverified absence leaves coverage unknown. With issue-write
authority, add useful evidence to a verified covering issue or file a new issue after a
complete deduplication read establishes no match. Verify the effects. Retain unresolved
findings when filing is deferred or its outcome is unknown.

**Publish shared completion separately.** Obtain authority for completion receipts separately
from issue writes. Publish only after the selected reviews and synthesis are complete and
current, every confirmed finding has a verified disposition, and any later verification has
settled. Record synthesis even for zero findings. A new check, a source change or lost
coverage requires revalidation before the next write. Read back each versioned receipt
comment before applying its completion label. Confirm the label as its own effect.
A read-only run can complete its local report and carry
verified issue coverage forward. An incomplete cohort or an unconfirmed write leaves the
affected shared completion pending.

**Handoff.** Report exact cohort coverage, the audited baseline, confirmed findings and
verified issue dispositions, plausible concerns, and receipt and label outcomes. Preserve
which PR, finding, or effect needs another observation so the next run can continue without
duplicating a write.

## Example · A fictional tool-library repository

The default branch is at `A` after PRs `#19` and `#20` merged at `M19` and `M20`.
PR `#31` at `P31` renames `availability.ts` to `stock.ts`. An open PR from another
contributor, `#32` at `P32`, changes the old path and has review-only authority.

| Workflow | Work and handoff |
| --- | --- |
| Bugs and Chores | The batch takes eligible, independent issues for a help-text error and an incorrect export date. A third issue is already assigned to someone else. The two reviewed branches pass their focused checks and the union at `A`. The run publishes PRs `#33` and `#34` with authorization. When CI on `#34` is still pending, it hands off the PR and exact head for the next observation. |
| Cluster Review and Fix | The rename and edit put `#31` and `#32` in the same cluster. The union of `A`, `P31`, and `P32` fails a focused check for an incompatible caller in `#32`. The run records the failure and the repair evidence for the author. The cluster stays blocked pending an authorized fix and fresh verification. |
| Surface Bugs | Reviewing `M19` at baseline `A` confirms that search can show an unavailable item as available. The full record for issue `#43` verifies exact coverage, so a read-only audit records the match. File inventory for `M20` is incomplete. The handoff retains the reviewed evidence for `#19` and the missing evidence for `#20`, with shared completion pending. |
