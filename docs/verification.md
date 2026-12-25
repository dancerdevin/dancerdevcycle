# Verification

Both harnesses use the same evidence rules for focused local, hosted, and manual
checks. The project supplies the procedures and decides which checks are required.
Use the [project profile](project-profile.md#project-owned-hooks-and-optional-capabilities)
to locate the project's instructions or adapters during setup. The
[shared workflow contracts](shared-workflow-contracts.md#verification-evidence) govern
how results travel between workflows.

## Bind evidence to the source

Start with the pinned [Git source record](git-source.md). For a branch, keep the
bound repository, base commit, and candidate head. For a PR union, also keep the
ordered PR identities and head commits, the resulting integration commit and tree,
and the composition attempt. Identify which revision and check scope each result
actually covers. An individual PR result covers that PR's tested source. A union
result covers the recorded composition.

Recheck current refs when the handoff depends on them. If a required ref moves,
keep old evidence attached to its source and determine the scope for the new
inputs. If files changed during a run or the tested source cannot be established,
leave the intended source unverified. A local result can be handed off with
the check name, scope, revision, attempt, outcome, and unresolved items. Keep
raw output and ownership records in the original environment.

## Select and run focused checks

Through `hooks.focused`, the project supplies a procedure or adapter that selects
and runs checks for the pinned change. It defines how changed paths or areas map
to check scopes, which guards apply, what each check needs, and how to recognize
its result. The workflow needs the following information in either a manual
record or a structured result.

| Step | Evidence |
| --- | --- |
| Select | Name the selector or manual procedure, its revision, inputs, outcome, selected scopes, required guards and gaps. |
| Run | Record the attempt, check ID, actual tested source and scope, setup and isolation. Capture the producer's completion, exit status or signal, and reported outcome under project rules. |
| Capture | Record separately whether the required report and status were collected, saved and readable for that attempt. Name any missing evidence. |
| Confirm source | After execution, verify the actual commit, tree, index and working files against the pinned source and declared test overlay. Record the observation or the read error separately. |
| Decide | Compare the report to the producer status, coverage and both confirmations. Issue a verdict only for the verified source and scope. |

A missing or failed selector leaves unresolved scope unknown. An explicit
empty selection needs a successful policy decision and its reason. A test
selector can return no tests while the whitespace guard still applies. Run
independently established checks where allowed. Reselect for each completed
[ordered union](git-source.md#compose-the-union), including static checks.
On conflict, retain the ordered roster, steps, last good head, failed input,
unmerged paths and independent cleanup result. Leave checks of the full
composition unrun. Keep broader coverage with hosted CI or named manual
procedures even if local selection or CI fails.

Capture the producer's own status through any wrapper or pipe. A passing
test followed by a failed report write or an unreadable checkout retains
its observed exit zero. Mark the affected verdict unknown and name the
missing confirmation. Do the same for a source mismatch, incomplete capture
or contradictory status and report. Preserve independent results. A verified
narrower check covers only that scope.

### Keep paths literal

Carry repository-relative names as separate values through selection,
review, authorized staging and verification. Use a complete pinned
[inventory](git-source.md#verify-the-pr-file-inventory) and check exact
membership against the relevant tree or approved additions. A plausible
name or a pattern match cannot establish identity. Read NUL-delimited
lists such as `git diff --no-renames --name-only -z` for both sides of a
rename. Pass one argument per path. Even a quoted `[slug]` can match `s`
in a Git pathspec. For example, from the root of an authorized checkout
with a clean index, use these argument arrays for two tracked edits.

```text
["git", "--literal-pathspecs", "diff", "--", "catalog/[slug]/view.ts", "catalog/Tool list.ts"]
["git", "--literal-pathspecs", "add", "--", "catalog/[slug]/view.ts", "catalog/Tool list.ts"]
["git", "diff", "--cached", "--no-renames", "--name-only", "-z"]
```

Compare the entire staged set and contents to the reviewed edits. Verify
the committed delta again before testing. Stop on any unverified input,
unexpected expansion or omitted path. Preserve unrelated edits.

### Retain failures before shortening output

Collect failure events as the producer emits them or read its complete
report before taking a display tail. Set limits on both count and size.
Reserve space for the intended assertion wherever it occurs. Keep test ID,
file and line, expected assertion and actual observation, totals by outcome,
and counts and kinds of omitted detail. State when a count is unknown.
For instance, keep up to three failure excerpts of 512 bytes each plus
totals and a private report reference. Summarizing a confirmed report for
display is safe. Losing required evidence before capture leaves the verdict
unknown. Separate setup and runner errors from observed assertion failures.

See the [Tool Library exercise](focused-evidence.md) for a failure followed
by 64 passing controls and two exit-zero runs with different evidence gaps.

### Prove a regression at the exact entry revision

When regression proof is required, run the same focused regression test against
the exact unfixed production source and the fixed source. For a later repair, use
its exact entry revision for the unfixed side so earlier repairs remain in place.
Use an isolated checkout and retain the new test and necessary test-only fixtures
on both sides. Record any test-only overlay so the receipt identifies what was
actually run. Restore the unfixed production paths from that revision, including
their presence or absence if a path was added, removed, or renamed.

Record both attempts, revisions, and the expected failing assertion or other
specific failure on the unfixed side, then the result on the fixed side. A setup
error, an unrelated failure, or a test that also passes on the unfixed side leaves
the proof unverified. Report that separately from the ordinary check result.

## Observe hosted checks

Use `hooks.hosted` or the project's documented policy to identify required
jobs and order provider attempts. Record the policy revision. Use the
same selection for the report, next poll and recovery. A stored success
cannot answer whether a newer attempt needs attention.

### Select by source and job

1. Bind the repository and PR ID, head repository, ref and commit,
   target ref and commit, and provider's tested base or synthetic merge
   when applicable. Verify required source evidence. A missing required
   identity leaves the result unknown. For Surface Bugs check the
   historical source that the finding concerns.
2. Obtain a complete current inventory, including pages of runs, attempts
   and jobs. Recheck the source and attempt inventory for movement during
   the read. Preserve history and refresh on change. A replaced merge
   can invalidate evidence even when the head stays fixed.
3. For each required provider, workflow and job (including matrix values),
   apply project ordering to the applicable attempts before inspecting
   results. Keep run, attempt and job IDs, coverage, status, conclusion
   and observation time. Queued work supersedes a previous pass. If a
   partial rerun omits a job, require both project permission and provider
   proof that the specific earlier result still covers this source and
   attempt. Keep its original IDs. Unclear coverage or ordering is unknown.
4. Name the next read for every gap. For a complete inventory without a
   match, look for the missing job on the exact source. For a pending job,
   refresh its status and check for superseding attempts. For truncated,
   unavailable or regressing snapshots, obtain a consistent complete read.
   Preserve confirmed independent outcomes, including failures.

### Resume within budget

Follow an existing PR via the verified creation attempt, even when a linked
open PR excludes the issue from new intake. Recheck owner, actor, PR state,
repository and both refs against that publication. Hold a changed destination
or uncertain ownership for reconciliation. Rebind changed commits. Keep the
original publication intact. Observing checks authorizes no new claim,
publication, rerun or repair.

Limit both elapsed time and request count across retries, pages and polls.
Recompute the smaller of the observation window and remaining run time
less handoff reserve before every wait and request. Stop if the provider's
minimum delay and next read cannot fit. Persist the remaining allowance
and next observation with the [operation record](operation-recovery.md).
If a local acknowledgement could not be saved, keep that failure visible
and check the original record. Append later provider evidence separately.
A new green can establish a current job result without establishing which
earlier observation was durably recorded.

See the [Tool Library rerun exercise](hosted-reruns.md) for the same
head with a queued rerun, a failing partial rerun and a replaced merge.

## Record named manual checks

Through `hooks.manual`, the project names the operator-run checks, when they
apply, and what counts as evidence. Examples include a full suite, a hardware
check, or a migration rehearsal. For each applicable check, record its name,
scope, exact source, disposition, and outstanding operator action. When an
operator runs it, attach the operator, time or attempt, outcome, and a summary
or evidence reference appropriate for the handoff's audience. An operator can
supply that record in the agreed handoff or another project-approved location.
If a supplied result refers to an older revision, keep it with that revision
and carry forward the current requirement.

## Report outcomes

Use the following meanings in check-level evidence and handoffs. State which
requirements remain unresolved and why.

| Outcome | Meaning |
| --- | --- |
| Passed | The check completed successfully and covers the recorded source and scope. |
| Failed | An applicable check ran and reported a confirmed failure for the recorded source and scope. |
| No applicable checks | The project's policy explicitly selects none for this lane and source. |
| Skipped | The check was bypassed by a deliberate action or reported skipped by its producer. Record the reason when known. |
| Not run | No execution was started for the recorded check. Record why and any next action. |
| Pending | The applicable attempt is queued or running, or a named manual check is awaiting the operator. |
| Cancelled | The attempt was confirmed stopped before completion. Preserve any separately confirmed check results. |
| Missing | A complete observation found no matching required check or result for the expected source. |
| Unknown | The observation is unavailable, incomplete, ambiguous, or cannot be tied to the intended source and scope. |

An unverified requirement stays visible even when other checks pass. Record
any project-approved waiver separately from the check's observed outcome.

## Isolate optional database resources

Through `hooks.database`, the project defines which checks need isolation, how
to allocate resources for an attempt, and how to recover and clean them up.
For an isolated run, record the attempt and local resource identity with
enough information to verify ownership after interruption. Follow the project's
worker and resource limits and register the consumers before they use the
resource. If required setup fails, record the failure and leave dependent
checks unrun until setup completes or the project's documented recovery
procedure verifies every required setup effect for the original attempt.
An ownership readback can support cleanup. It establishes setup readiness
only if the recovery procedure also verifies all prerequisites for the
dependent checks. Keep the original failure and recovery evidence in the
attempt record.

Track the check and cleanup independently. After a run succeeds, fails, or is
interrupted, use the [shared recovery rules](shared-workflow-contracts.md#recovery-and-readback).
Before cleanup, verify the original resource identity and ownership and confirm
that its consumers have stopped or released it. Confirm the intended cleanup
through the project's supported readback. Report cleanup as complete, pending
or unknown with the next recovery step. If the identity is uncertain or has
been replaced, preserve the resource.

## Example · A fictional tool library

- A catalog-filter change selects its component test and the required formatting
  guard. Both run on base `B` and head `H1` in attempt `catalog-1`. The guard
  passes and the component test fails. These checks have no database dependency,
  so the run has no database setup or cleanup.
- A later change to lending rules selects a focused checkout test. In this
  example the project provisions one disposable database per attempt and allows
  at most two workers. Attempt `checkout-4` records its database identity and
  ownership tag, then registers its two workers. The test reports a failure
  before the cleanup worker is interrupted. The handoff records the failure and
  pending cleanup. Recovery checks the original identity and worker state before
  removing the database, leaving another attempt's database in place. A project
  with no database omits the database hook altogether.
- PR #42 moves from `H1` to `H2`. A green hosted result for `H1` stays in the
  historical record. The provider shows the required check queued on `H2`, so
  the current hosted evidence is pending. The named manual barcode-scanner
  rehearsal is also pending until the operator supplies evidence for `H2`.
  Neither pending check changes the scope of the local run.

Here `B`, `H1`, and `H2` stand for full commit IDs.
