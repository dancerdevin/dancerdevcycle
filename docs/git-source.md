# Git source and worktrees

Pin source once for each attempt. A source record lets implementation, review, and
verification refer to the same repository and commits, even if a branch moves during
the work. Use the [project profile](project-profile.md) for the GitHub repository and
base branch. Use the [shared workflow contracts](shared-workflow-contracts.md) for
authority and recovery.

## Resolve the source

Verify the checkout's common Git directory, the selected fetch remote, and the GitHub
repository recorded in the profile. Require the selected remote to resolve to that
repository. A wrong repository or ambiguous binding leaves the operation blocked.
Perform reads and fetches within that binding. Publication has its own authorization
and target checks.

Resolve the configured base branch from the bound repository, fetch the required
objects, and verify the full commit IDs in the checkout. For each selected PR, verify
its number and target repository and branch against GitHub. Record its source repository,
head ref, and head commit. A fork head can be used when the workflow allows it and the
selected commit can be verified through the bound PR. A same-named local branch does
not establish PR provenance. A failed fetch, missing object, or mismatch leaves the
affected input unresolved. Keep the pinned commits available for the attempt.

Record full Git object IDs for the observed base and each selected head. A branch check
records its exact candidate head too. Compare the observed base and heads again before a
handoff or decision that requires current refs. When a required ref moves, keep completed
evidence tied to the original commits, report the new observation, and reassess the
affected scope before checking the new inputs. An unavailable observation leaves currency
unknown. If the source changes during check execution, report the result as unverified
unless it can still be tied to the pinned source.

## Prepare an owned worktree

Use a fresh destination when creating a worktree. Start implementation on a branch
created under the project's convention or resume an explicitly selected, verified
branch through its existing owner. Start a PR union in a detached worktree at the
pinned base. Record Git's observed common directory, registered worktree path and
administrative identity, starting commit, and branch or detached state. Check the
actual checkout state before using it. Leave unrelated checkouts and branches alone.

Keep a local ownership record under a unique attempt ID and associate a per-attempt
ownership marker with the registered worktree. Keep enough identity to detect a
replacement even at the same path. For example, record the worktree directory identity
and a marker in its per-worktree Git administrative directory. A path or branch name
by itself is insufficient proof. Retain the record outside the worktree so it survives
removal and an interrupted acknowledgment. If setup stops before identity can be
verified, preserve the partial observations and report ownership as unknown.

Register consumers of the worktree before they start and retain ownership while any
consumer can still use it. Before cleanup, verify the original attempt, current directory
and registration identity, and that all consumers have released it or are confirmed
stopped. Coordinate that check with removal so another consumer cannot start between
them. Use the project's supported recovery path when liveness cannot be established.
Keep local paths, markers, and consumer records with the original environment.

## Verify the PR file inventory

Record each inventory's PR identity, exact comparison base and head, source of the
file list, and completeness. Preserve paths as separate values, including paths with
spaces. For renames, retain both the old and new paths when grouping overlapping PRs.
Retain the old path for deletions.

Read all pages and check whether the provider capped the results or the PR moved
during the read. A local comparison can fill a gap when its pinned comparison points
and path coverage can be verified for that PR. A diff of the final union does not
establish what each PR changed. A truncated, stale, or unverifiable inventory stays
incomplete. Keep the affected review or publication readiness unresolved even if a
diagnostic merge is clean.

## Keep path claims with their branches

For Bugs and Chores, keep an owner-held map outside worktrees from each
unit and issue to its branch, reviewed base and head, intended repository,
target ref and publication operations. Start with planned paths and update
from the complete individual comparisons. Keep unresolved planned work,
both sides of renames and behavioral dependencies. Distinguish exclusive
paths from shared ones before using the map to admit later work.

A potentially live writer or incomplete attribution retains the whole
claim. After confirmed stop, keep the unresolved branches, paths they
share and dependent work on hold. To release a settled sibling's exclusive
paths, record independent scope, confirmed publication, required checks
and resource release. Recheck linked work and active claims before reuse.
This changes the run's path reservation only. Preserve the original
attempt and the [publication evidence](github-operations.md#recover-pr-creation).

## Compose the union

Use the exact base and the workflow's ordered list of verified PR heads. Record the
order before composing and keep the base and heads fixed throughout the attempt.
Merge each head in order in the detached integration worktree using ordinary Git
merges. The reference procedure uses non-fast-forward merges for new contributions
and records a head already reachable from the current integration commit as already
included. Disable reuse of recorded conflict resolutions so a conflict stays visible.
Record the current PR and pre-merge commit before each merge, then record its outcome
and observed head before moving to the next PR.

For example, pass these as argument arrays, with absolute paths and full object IDs
in place of the placeholders.

```text
["git", "-C", "<clone>", "worktree", "add", "--detach", "<worktree>", "<base_oid>"]
["git", "-C", "<worktree>", "-c", "rerere.enabled=false", "merge", "--no-ff", "--no-edit", "--no-autostash", "<head_oid>"]
```

On success, record the resulting integration commit and its tree ID along with the
base and ordered PR heads. An integration commit is local evidence. A new attempt
may produce a different commit ID even for the same tree. Bind verification to the
actual source used for each check. A conflict identifies the PR and observed unmerged
paths and stops composition. Keep any partial result as evidence for that attempt.
If interrupted, reconcile the recorded step, current head, and merge state before
resuming or repeating a merge. Leave the result unknown when those observations cannot
settle it. If the workflow later tries a smaller eligible cohort, compose it as a new
attempt with its own roster and verification.

## Reconcile and clean up

Track the primary outcome and cleanup independently. An interrupted merge, test
failure, or successful composition keeps its own outcome if cleanup is pending.
Recheck the original owner's record, Git registration, destination identity, and
consumer state before removing anything.

Use normal Git worktree removal once the owned checkout is safe to remove. If
removal is refused, inspect the recorded attempt and keep the worktree for supported
recovery. Preserve live or replaced worktrees, uncommitted user changes, unpublished
branch work, and unrelated resources. Confirm removal by checking Git registration
and the path. If a ref was reserved solely for the attempt, verify its original
ownership and expected current object ID separately before removing it. An ambiguous
or partial result stays pending or unknown, with the next check recorded.

## Reference operation records

Use structured fields for repository identity, branch refs, object IDs, paths, and
attempt IDs. Pass Git invocations as argument arrays. The following records define what
the workflows exchange. They also work as a guide for a manual adapter.

| Operation | Required inputs | Evidence to return |
| --- | --- | --- |
| Resolve source | Repository slug, clone path, selected remote, base branch, and selected PR numbers or an explicitly selected branch. | Verified binding and pinned base and heads, or the missing or mismatched input. A later comparison records current, moved, or unknown with any observed replacement IDs. |
| Prepare worktree | Verified source, attempt ID, fresh destination, and branch or detached mode. | Registered worktree identity, starting commit, checkout state, and local ownership record. Report blocked or unknown setup with any partial identities. |
| Inspect PR files | PR identity, pinned head and exact comparison base. | Paths and status for each changed entry, both paths for renames, and complete or incomplete inventory with its evidence. |
| Compose union | Original owned worktree, pinned base, and ordered PR identities and head IDs. | Composed, conflicted, or unknown with the observed step, resulting commit and tree when confirmed, and separate cleanup state. |
| Reconcile worktree | Original attempt and ownership record, intended operation, and recorded consumer state. | Verified identity and consumer observations, confirmed cleanup or the remaining ambiguity, and any retained local work. |

## Example · A tool-library maintenance run

- **Paths with spaces.** The clone lives at `/tmp/Tool Library/catalog` and attempt
  `union-4` uses `/tmp/Tool Library/runs/union 4`. Each path is a single argument.
  At base `A`, PR `#31` at `P31` renames `src/Tool list.ts` to `src/Stock list.ts`.
  PR `#32` at `P32` edits the old path. The complete inventories put them in the
  same review group. The union record lists the inputs in order, `#31` then `#32`,
  and records its integration commit and tree if composition succeeds. The labels
  `A`, `P31`, and `P32` stand for full commit IDs.
- **Moved source.** While checks run on that pinned union, `#32` moves to `P32b`.
  A passing check on the original union remains evidence about `A`, `P31`, and
  `P32`. Refresh the inventory and rebuild the affected union for `P32b` before
  using checks to certify the new selection.
- **Interrupted union.** A stop during the second merge leaves composition unknown
  and cleanup pending. Reconcile the original worktree and check whether the merge
  is still active or left an unmerged index. If the same path now has a different
  worktree identity, preserve it and report cleanup as unknown. A later clone can
  reconstruct the source selection but needs the original environment to reconcile
  the interrupted worktree.
