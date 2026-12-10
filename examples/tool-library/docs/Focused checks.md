# Focused checks

Run this procedure from the root of the disposable checkout. It uses Git,
`sh`, and `awk`. The sample catalog is a local text file and requires no
database or setup service.

Use the pinned base and candidate commits for an issue branch or an ordered PR
union. Confirm the checkout is clean and at the candidate before using the
result as revision-specific evidence. Set `base` and `candidate` to the full
commit IDs for that run. First list the changed paths and run the whitespace
guard for every change.

```sh
git diff --name-only "$base" "$candidate"
git diff --check "$base" "$candidate"
```

Run the catalog check when the change touches `data/catalog.csv`,
`checks/catalog.sh`, or contributor guidance for the catalog. The check
validates the header, unique IDs, nonempty names, and allowed statuses. For a
fresh checkout, you can run it directly as a smoke check.

```sh
sh checks/catalog.sh data/catalog.csv
```

For changes outside that scope, record that the catalog check does not apply.
Record the base and candidate, paths that selected each check, and the command
outcomes and exit statuses. The whitespace guard succeeds silently. The
catalog check prints its success message only after validation and returns
a nonzero status on invalid input or a read error.
