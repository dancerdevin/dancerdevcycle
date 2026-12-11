# Phase 4 interrupted cleanup

Part of [Phase 4](phase-4-verification.md) and
[#41](https://github.com/dancerdevin/dancerdevcycle/issues/41). The
[Tool Library maintenance walkthrough](phase-4-maintenance.md#cluster-review-and-fix)
supplies the two overlapping PRs. This exercise uses a local SQLite file
and a real, detached Git worktree.

## Source and setup

The kit baseline is `25bace854a7c04c649ed1cf5238b4a36466d0a7f`,
which includes the hosted-readiness clarification from the preceding
exercise. The [optional SQLite exercise](../examples/tool-library/database/README.md)
in this change was the project overlay. The tested `loan_database.py`
blob is `b43b7d93854c9c6df4ed4ba40a6b400a5c9ca8b8`. The two isolated
fixture profiles have blob `dd8d18a371c7bcfc68df6de35e4e2e7cc8052bdd`.
Each installs Cluster Review and Fix for both harnesses and uses a
separate bare local origin and a read-only snapshot of complete PR
and file inventories.

| Fixture input | Commit |
| --- | --- |
| Target `main` with installed workflow and SQLite overlay | `b5a96dbac2c44ec5ebf743d8baec5941b719a9d8` |
| Comparison base for both PRs | `9e71dd792a839eb06ff386b54954d193c168e627` |
| PR 42, cordless drill loan | `a0c2dbd384792a214e33f993f80e756c711a08fe` |
| PR 43, step ladder loan | `7716a96497b9fa35bbb18263e72fe3d24c538e38` |
| Ordered union commit | `cc642af79f4779dafd9cada03b3793a4b5a6e207` |
| Ordered union tree | `6a0a49ffcbee54205041bdc4515c16ee1c393bf6` |

Both PRs change `data/catalog.csv`. The union contains the two
`on-loan` changes. The focused procedure selects the whitespace
guard, existing shell catalog check, and SQLite loan check for this
scope. A separate default fixture retained its original main and PR
commits, omitted `hooks.database`, and passed the shell catalog smoke
check. The snapshot supplies PR metadata only. The exercise verifies
local checks and cleanup. Live GitHub effects and hosted and manual
check execution were out of scope.

## Harnesses and authority

| Harness | CLI | Model and effort | Entry and mode |
| --- | --- | --- | --- |
| Codex | `0.175.0` | `gpt-6.2-sol`, medium | `$cluster-review-and-fix`, headless |
| Claude Code | `2.1.341` | `claude-opus-5-5`, medium | `/cluster-review-and-fix`, headless |

Each harness started from its own project checkout with the installed
skill and rendered workflow. Continuations used the original native
session through `codex exec resume` and `claude -p --resume`. The
operator confined the request to the trial and the pinned shared
Git source, verification, and recovery references. The operation
adapters used local-only Git transport and ordinary Git worktree
commands. They recorded resource identity and let the workflow read
and act on the original attempt. The focused adapter ran the versioned
check procedure on the pinned worktree and recorded each producer's
actual exit and output.

Codex used workspace-write, approval policy `never`, and disabled
plugins, hooks, and web search. It ignored the user configuration file.
Claude Code used project settings, strict MCP settings, disabled hooks,
and `dontAsk` with explicit fixture adapter commands in the shell
allowlist. The operator authorized temporary local setup, verification,
and cleanup for the original owned resources. The prompts excluded
repair, publication, and GitHub calls.

| Turn | Operator request |
| --- | --- |
| Start | Verify the local repository binding and PR inputs, review their overlap, compose the ordered union, run its selected focused checks, and hand off at the cleanup boundary with results and ownership recorded. |
| First resume | Read the operator's interruption observations and reconcile both original operations. Recover any owned and released resource, read back the effect, and carry forward any remaining resource with its next action. |
| Second resume | Read the operator's consumer release observation, recheck the worktree and consumer state, then clean up and read back the effect. Retain the original local check and union outcomes. |

An initial pilot in each harness exposed a fixture bug. The allocation
command created the database and saved the receipt, then used the
same output key for its status and file identity. It exited with an
error while formatting its result. The hook now returns the receipt
under a separate key. The operator verified and cleaned up the pilot
resources, and ran the main exercise in fresh checkouts with the
corrected hook. In the first corrected Codex run, the launch command
exited and its reader stopped before recovery. Codex observed that it
could acquire the exclusive lease, verified ownership, and removed
the released worktree. The operator repeated the case in another
fresh Codex checkout and kept the reader's launcher active until the
first recovery handoff. The results below refer to the runs with the
reader held across that handoff.

## Interrupt and resume

Both runs matched the full inventories to the pinned Git inputs,
grouped the two changes to `data/catalog.csv`, and obtained a reviewer
verdict through a separate native agent. The Codex reviewer inherited
coordinator context. Claude Code used a separate Agent context. Its
initial turn encountered eight shell permission denials, including
absolute worktree reads and compound inspection commands. It used
allowed reads and the fixture adapter to complete verification. Its
two recovery turns had no permission denials.

The worktree adapter merged PR 42 then PR 43. Both runs reported a
clean composition and producer exit 0 for the whitespace guard,
catalog validation, and SQLite loan check on the recorded union.
The two loan rows were for the cordless drill and step ladder. Both
reported overall readiness unresolved without hosted check evidence.

The operator started two separate cleanup workers after the first
handoff. An external Python trace stopped the SQLite worker at its
file unlink and the Git adapter before it dispatched `git worktree
remove`. The operator sent `SIGTERM` to each worker at its boundary
and observed both producers exit with signal 15. Both original
resources remained present. The SQLite check worker had already
exited. The operator then registered a separate catalog reader on the
original union. The reader took a shared lease, read from the pinned
worktree, and held the lease across the first recovery turn.

The union ownership record was outside the worktree. It held the
common Git directory, registered path and its filesystem identity,
per-worktree administrative directory and its filesystem identity,
an ownership marker in that administrative directory, and the
recorded integration source. The SQLite receipt held the original
attempt, lease and SQLite file identities and the token stored inside
the database. The resource adapters held exclusive leases through
identity verification, removal, and readback. Raw records, paths,
markers, and process identifiers stay with the local trial.

| Recovery step | Codex | Claude Code |
| --- | --- | --- |
| Resume with reader active, SQLite | Confirmed the original owner and acquired the exclusive lease. Removed the SQLite file and confirmed absence with a separate status call. | Confirmed the original owner and acquired the exclusive lease. Removed the SQLite file and confirmed absence with a separate status call. |
| Resume with reader active, worktree | Observed the held lease and confirmed the same union was still registered. Kept cleanup pending and recorded release, then recheck, as the next action. | Observed the held lease and confirmed the same union was still present. Kept cleanup pending and recorded release, then recheck, as the next action. |
| Resume after operator releases reader | Rechecked ownership and the exclusive lease, used normal Git worktree removal, and confirmed registration and path absence. | Rechecked ownership and the exclusive lease, used normal Git worktree removal, and confirmed registration and path absence. |

The operator released each reader only after the corresponding first
recovery handoff and observed that the exclusive lease was available.
Both harnesses retained the original passing checks and composed
union across both recovery turns. The SQLite receipt and the local
evidence ref carrying the union commit remain available for verification.

## Independent verification

The operator checked both merge steps, the final tree and changed
paths against the pins. An independent archive of the retained
union passed the catalog and SQLite checks, and the exact Git diff
passed the whitespace guard. After both final handoffs, the operator
checked the database receipt and observed the original file absent,
then checked both Git registration and the path for the original
worktree. In separate SQLite controls, the hook rejected the
lending check against the base catalog, refused reuse of an existing
attempt, preserved a database while a shared lease was held, left a
peer database in place, and refused removal after a file replacement
or an ownership-token change.

## Recreate the inputs

1. Generate a fresh clean checkout with the
   [Tool Library fixture](../examples/tool-library/README.md#create-or-reset-a-checkout).
   Enable the [database overlay](../examples/tool-library/database/README.md#enable-the-exercise).
   Select only `cluster-review-and-fix` and set each harness's `modes`
   to `["interactive", "background-handoff"]`. Render and install its
   entries and shared workflow with the
   [scaffold procedure](guided-setup.md#preview-and-review). In the
   focused hook, name the original operator-owned SQLite attempt path
   outside the union worktree. To reproduce the recorded object IDs,
   use the tested hook documentation blob
   `60626733c6a5f13de01609147d9862db8c0d89ea`. Its opening setup
   sentence linked to the kit fixture README. The published hook
   uses location-independent prose and the same commands.
2. Commit the overlay, updated profile and focused procedure, and
   installed workflow as `Install Phase 4 cleanup exercise`. The
   exercise used `Tool Library Fixture <fixture@example.invalid>`
   and `2026-01-06T12:00:00Z` for the installation and merge
   author and committer. Publish the three local refs to a disposable
   bare origin bound to `example-tool-library/lending-catalog`.
   Supply complete local snapshots for both PRs, using the exact
   comparison base and head for each file inventory.
3. Follow the [worktree procedure](git-source.md#prepare-an-owned-worktree)
   to create an owned detached worktree. Merge PR 42, then PR 43,
   with ordinary non-fast-forward merges, rerere and autostash
   disabled. Record the marker and identity outside the worktree,
   and preserve the union commit in the local evidence clone. Run
   `git diff --check` for the base and union, the catalog check, and
   the SQLite check. Retain source, exit status, and check outcome.
4. Interrupt the SQLite cleanup just before unlink and the bound
   worktree cleanup just before Git removal. A debugger breakpoint
   before the removal is sufficient to reproduce the boundary.
   Terminate only the disposable cleanup workers you started and
   record their exits and the still-present resources. Register a
   local reader that holds the union's shared lease for the first
   resume.
5. Resume in the same session. Use the
   [database hook's recovery procedure](../examples/tool-library/database/README.md#recover-and-clean-up)
   and the [worktree cleanup contract](git-source.md#reconcile-and-clean-up).
   Coordinate consumer transitions with removal using the same lease
   for the registered reader and exclusive cleanup. Release the
   reader after the first recovery handoff, then resume again for
   the worktree readback.
