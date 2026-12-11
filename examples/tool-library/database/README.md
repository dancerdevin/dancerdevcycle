# Optional SQLite lending check

This exercise checks that the two sample loans in SQLite agree with the
catalog on the ordered PR 42 and PR 43 union. It uses Python 3 with the
standard library `sqlite3` and POSIX file locks, with no database service.
The default fixture profile and the shell catalog smoke check run as usual.

## Enable the exercise

Create a fresh Tool Library checkout with the fixture script.
Copy `loan_database.py` to `checks/` in that checkout and copy this file to
`docs/Database checks.md`. Add the following to the checkout's existing
`[hooks]` table and include the files in the pinned source.

```toml
database = "docs/Database checks.md"
```

Have the focused procedure select the SQLite lending check when the
controlled union contains both loan PRs (42 and 43) and changes
`data/catalog.csv`. Keep the whitespace and catalog checks in the
focused procedure. Revise its opening to distinguish the file-only catalog smoke
check from the SQLite-backed lending check. A single PR or an ordinary
smoke check uses its usual scope.

## Allocate and check

From the pinned checkout or union, use a fresh attempt directory beneath an
operator-owned scratch directory outside the worktree. Replace the example
path with that dedicated attempt path.

```sh
attempt="/path/to/disposable/scratch/loan attempt"
python3 checks/loan_database.py setup "$attempt"
python3 checks/loan_database.py check "$attempt" --catalog data/catalog.csv
```

Record the check's producer status and reported outcome with the source and
attempt. Record the attempt and database identities returned by setup and
register the check worker in the run record before it starts. The check
holds a shared lease while it reads the database and releases it on exit.
If setup exits unsuccessfully, record the failure and leave the lending
check unrun for that attempt. Use status to inspect ownership for cleanup,
then start a fresh attempt when ready to run the check.

## Recover and clean up

Resume using the original attempt path and receipt. Confirm the recorded
consumers have exited or released their leases. The `status` and `cleanup`
operations acquire an exclusive lease before observing the database; cleanup
holds it through removal and readback. They also verify the attempt directory
and lease identities, database file identity, and in-database ownership
token. The file identity detects a replacement with a different device or
inode. A byte-for-byte copy placed at a reused inode can match both the file
identity and token. Keep the scratch directory private to the cooperating
run, use the same lease protocol for every consumer, and preserve the
receipt. Treat any known replacement as unverified even if the recorded
identifiers match.

```sh
python3 checks/loan_database.py status "$attempt"
python3 checks/loan_database.py cleanup "$attempt"
python3 checks/loan_database.py status "$attempt"
```

An `owned` read with a released consumer allows cleanup. A successful removal
reports `cleanup: removed` with `database: absent`. Keep the receipt and lease
file with the local run evidence, and verify absence again with `status`.
If resuming after a lost acknowledgment, `absent` establishes the current
state. Use the recorded intent and earlier observations to describe what
happened. A held lease or identity discrepancy leaves the resource
preserved with the reason. Record the next step to check the consumer or
original owner. Track cleanup separately from the lending check result.
