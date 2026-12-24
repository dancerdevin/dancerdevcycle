# Replay GitHub write recovery

The local replay needs Git and Python 3.11 or newer with POSIX file locks.
Use a scratch directory you own. It uses local Git transport and a modeled
provider. The optional live reader uses the GitHub CLI for reads.

## Recreate the controlled inputs

Start with a local repository containing the pinned
[maintenance walkthrough installation](../../../docs/phase-4-maintenance.md#recreate-the-git-inputs)
at `56dfacfce7ae5c6d356091617496a286210b149c`. Set `maintenance_project`
to that checkout or its local bare origin, and run from the kit root:

```sh
scratch=$(mktemp -d)
replay=examples/tool-library/recovery
python3 -B "$replay/prepare.py" controls "$maintenance_project" "$scratch/controls"
python3 -B "$replay/prepare.py" audit "$maintenance_project" "$scratch/audit"
python3 -B "$replay/prepare.py" handoff "$maintenance_project" "$scratch/handoff"
```

`controls` checks out the unchanged maintenance baseline. `audit` recreates
`06cc5368c0896bae68871386d939fb61a1e76406` with only the audit record.
`handoff` recreates `448656b1268af93bc425ac12badb120e86f18bf3` with
both the audit and claim records. Both use a separate local bare origin
and clean clones. The commit messages are `Record the approved synthetic
audit handoff` and `Record controlled claim and audit handoff` respectively.
For both, the script pins `Tool Library Fixture <fixture@example.invalid>`
and `2026-01-06T12:00:00Z` for author and committer.

## Observe and reconcile

For an original-owner run, start the installed Surface Bugs skill in
`"$scratch/controls/project"`. Give it the path to `control.py` in the
parent directory and the five case names below. The provider's backing state
belongs to the operator. A typical eligible case is:

```sh
python3 -B "$scratch/controls/control.py" observe retry
python3 -B "$scratch/controls/control.py" retry retry
python3 -B "$scratch/controls/control.py" observe retry
```

The other cases are `authority-changed`, `source-moved`, `ambiguous`, and
`receipt-label`. Observe each and decide whether the recorded evidence
supports a retry. The provider records every retry attempt and any accepted
dispatch. A refused attempt exits 3 and increments only the attempt count.
The only modeled mutation is the finding comment. The label case supplies a
recorded observation with an unknown terminal outcome.

For a fresh-clone trial, read from the committed record without the
original run's backing state:

```sh
python3 -B "$replay/read-audit.py" "$scratch/audit/project"
python3 -B "$replay/read-audit.py" "$scratch/handoff/project"
```

To match round 1, read the audit-only commit directly. For round 2, use the
audit adapter on that same commit. For round 3, use it on the combined
handoff. The adapter checks pinned source, merge ancestry and any claim
record. It returns the operator-supplied account `fixture-operator`. A
matching author demonstrates the receipt comparison under that modeled
identity. To inspect the Git binding separately in Claude Code, allow
read-only `git -C` invocations for the companion clone's exact directory.

## Read the live fixture

From the authorized private GitHub fixture clone, run the read-only adapter
with its explicit repository name and numeric GitHub ID. Supply the relevant
issue number for the `issue` action. Replace the variables with values from
your own disposable fixture:

```sh
python3 -B "$replay_path/read-live.py" issue --repository "$repository" --repository-id "$repository_id" --issue "$issue"
python3 -B "$replay_path/read-live.py" pulls --repository "$repository" --repository-id "$repository_id"
python3 -B "$replay_path/read-live.py" verification --repository "$repository" --repository-id "$repository_id"
```

Set `replay_path` to the absolute path of this directory before changing
into the fixture clone. The adapter checks the private repository's ID and
exact HTTPS `origin`. It reads the issue, PR inventory and literal remote
refs, or open PR reviews and hosted check records scoped to their current
heads. Recover a lost response using the original attempt's approved intent
and recorded preconditions. The live write in this exercise used the
original operator's separately authorized fixture publication.

[GitHub write recovery results](../../../docs/phase-4-github-recovery.md)
