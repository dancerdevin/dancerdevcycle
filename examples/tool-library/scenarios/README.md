# Local workflow scenarios

Use [fictional issue 41](issue-41.md) and its approved decision for an
issue-to-design handoff. Use the following snapshot for maintenance practice.
The issue and PR numbers identify records in this fixture. Other kit examples
use their own fictional histories.

| PR | State | Title | Target | Local head |
| --- | --- | --- | --- | --- |
| 40 | Merged | Mark inspected safety glasses available | `main` | `fixture/pr-40` |
| 42 | Open | Record the cordless drill loan | `main` | `fixture/pr-42` |
| 43 | Open | Record the step ladder loan | `main` | `fixture/pr-43` |

Both open PRs branch from the seeded `main` tip, and both change
`data/catalog.csv`. The edits are on different rows and compose cleanly in
order 42, 43. Each records one checkout and leaves the other tools alone.

For a merged-change audit, locate PR 40 by its `Merge fictional PR 40`
commit message on the first-parent history of `main`. Its first parent is
the pre-merge base. Installing the scaffold adds a later commit to `main`.

```sh
git log --first-parent --merges --grep='^Merge fictional PR 40$' --format=%H main
```
