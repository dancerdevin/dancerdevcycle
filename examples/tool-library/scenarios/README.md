# Local workflow scenarios

Use [fictional issue 41](issue-41.md) and its approved decision for an
issue-to-design handoff. Use the following snapshot for maintenance practice.
The PR numbers refer to this fictional repository.

| PR | State | Title | Target | Local head |
| --- | --- | --- | --- | --- |
| 40 | Merged | Mark inspected safety glasses available | `main` | `fixture/pr-40` |
| 42 | Open | Record the cordless drill loan | `main` | `fixture/pr-42` |
| 43 | Open | Record the step ladder loan | `main` | `fixture/pr-43` |

Both open PRs branch from the seeded `main` tip, and both change
`data/catalog.csv`. The edits are on different rows and compose cleanly in
order 42, 43. Each records one checkout and leaves the other tools alone.

For a merged-change audit, the seeded `main` tip is the merge for PR 40.
Compare its first parent with the merge result. PR 40 says the safety glasses
were inspected, but the fictional desk note says the inspection is still
pending. The contributor guidance establishes when a tool may leave
`repair`. The catalog check covers file integrity and accepts both statuses.
