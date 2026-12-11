# Optional SQLite lending check

This exercise checks that the two sample loans in SQLite agree with the
catalog on the ordered PR 42 and PR 43 union. It uses Python 3 with the
standard library `sqlite3` and POSIX file locks, with no database service.
The default fixture profile and the shell catalog smoke check run as usual.

## Enable the exercise

Create a fresh [Tool Library checkout](../README.md#create-or-reset-a-checkout).
Copy `loan_database.py` to `checks/` in that checkout and copy this file to
`docs/Database checks.md`. Add the following to the checkout's existing
`[hooks]` table and include the files in the pinned source.

```toml
database = "docs/Database checks.md"
```

For the controlled PR 42 and PR 43 union, add to the focused procedure:
“When the selected union contains both loan PRs and changes
`data/catalog.csv`, also run the SQLite lending check from the configured
database hook.” Keep the whitespace and catalog checks in the focused
procedure. A single PR or an ordinary smoke check uses its usual scope.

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

## Recover and clean up

Resume using the original attempt path and receipt. Confirm the recorded
consumers have exited or released their leases. The `status` and `cleanup`
operations acquire an exclusive lease before observing the database; cleanup
holds it through removal and readback. They also verify the attempt directory
and lease identities, database file identity, and in-database ownership
token. Keep this scratch directory within the cooperating run. Other actors
should use the same lease protocol and preserve the receipt.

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
