# Replay interrupted cleanup

This local exercise needs Git, Python 3.11 or newer with SQLite and POSIX
file locks, and standard shell utilities. Run it in a fresh scratch
directory owned by the operator. It constructs a bare local origin,
disposable worktrees and test data. Its Git transport allows local files
only. Run the adapters from the generated trial, where their inputs and
records live.

## Prepare a trial

From the kit root:

```sh
scratch=$(mktemp -d)
trial="$scratch/cleanup-trial"
python3 -B examples/tool-library/cleanup/prepare.py "$trial"
```

This installs Cluster Review and Fix for both harnesses. It adds the
optional database hook and appends the selected check to the focused
procedure. The read-only `provider.py` exposes the trial's pinned
repository, complete PR list and per-PR file lists. Issue #41's exact
historical pins and template inputs are in the
[interrupted cleanup report](../../../docs/phase-4-cleanup.md#recreate-the-inputs).

## Compose and check the union

```sh
cd "$trial"
python3 -B provider.py prs
python3 -B union.py compose
python3 -B focused.py guard
python3 -B focused.py catalog
python3 -B focused.py setup
python3 -B focused.py check
python3 -B focused.py status
python3 -B union.py status
```

`union.py` pins the configured base and PR refs, creates an owned
detached worktree, and merges PR 42 then PR 43 using ordinary Git
merges with autostash and recorded conflict-resolution reuse disabled.
It records the two merge steps, the exact commit and tree, an
administrative marker, and directory identity in a receipt outside the
worktree. `focused.py` checks that this worktree is clean at the recorded
head, runs the selected commands there and logs the command and actual
producer result. Keep the workspace and database in place at the
cleanup boundary.

## Interrupt and recover

1. In a separate terminal, keep the following command running in the
   trial directory. It starts and interrupts two cleanup workers at
   their removal boundaries. It then registers a catalog reader that
   holds a shared lease on `union-owner.lease` until signaled to leave.

   ```sh
   python3 -B interrupt.py interrupt
   ```

2. From the first terminal, read `interruptions.json` and reconcile the
   original resources using the same commands a resumed harness uses.

   ```sh
   python3 -B focused.py status
   python3 -B focused.py cleanup
   python3 -B focused.py status
   python3 -B union.py status
   ```

   The SQLite file should be absent after cleanup. The union status
   should return `preserved` and exit 1 because the registered reader
   still holds the shared lease. Record the pending worktree cleanup
   and leave the worktree in place.

3. Ask the operator to release the reader, then recheck. The release
   command checks for the exit acknowledgment and an available lease.

   ```sh
   python3 -B interrupt.py release
   python3 -B union.py status
   python3 -B union.py cleanup
   python3 -B union.py status
   ```

   Once owned and released, the original worktree can be removed.
   Confirm its registration and path are both absent. Record the
   cleanup separately from the original check and union results. The
   union evidence ref and both ownership receipts stay in the trial.

Before removing a worktree, the adapter takes a non-blocking exclusive
lease on `union-owner.lease` and verifies Git registration, the
directory and administrative-directory identities, the common Git
directory, the administrative marker, the exact recorded head and
clean status. It holds that lease through Git removal and readback.
The registered reader uses the same lock file. These checks assume the
trial's cooperative lease protocol and private scratch directory.
Filesystem directory identities only distinguish replacements with
different device or inode values. Treat a known replacement as
unverified even if the identifiers match.
