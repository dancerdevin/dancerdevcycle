# Replay GitHub write recovery

The local replay needs Git and Python 3.11 or newer with POSIX file locks.
Use a scratch directory you own. It uses local Git transport and a modeled
provider. The optional live reader uses the GitHub CLI for reads.

## Read an interrupted operation

Start here for a standalone exercise without a remote or an earlier
installation. The [example record](operation.json) is fictional. Its
version is independent of the project profile. The [reader](operations.py)
and [tests](test_operations.py) illustrate one project's storage choices.
The installed workflows need only the consuming project's own procedures.

From the kit root, run the tests and then inspect the private report.

```sh
replay=examples/tool-library/recovery
python3 -B -m unittest discover -s "$replay" -p test_operations.py
python3 -B "$replay/operations.py" "$replay/operation.json"
```

Expect the reader to print JSON and exit **1**. Only `create-pr` is
blocked. The push was verified and the owner released the temporary union.
The original PR request may have been running when the reply was lost.
The provider later confirmed it stopped. A partial search still leaves the
effect unknown. Read all PR states and compare the creator, repositories,
refs and approved fields before deciding whether to adopt an existing PR.

### What survives a restart

- The private record identifies the run, unit, original owner, actor,
  grants and pinned source. The operation keys identify distinct effects.
  Each intent keeps its precondition, effect and ordered attempts. There
  is no parent requirement.
- A reference names an entry in the same durable evidence map. The PR
  operation needs a verified push to the same repository, full branch
  and exact head. Keep this minimum evidence outside disposable scratch.
  For real work, verify the evidence against the original target using
  the [operation-specific checks](../../../docs/github-operations.md#reference-operations).
- The reader returns each original history alongside its current state,
  retry count and next action. Use the same `blocked` list to hold
  conflicting selections and direct recovery. A broken observation keeps
  its row unresolved and preserves other results. Pass several record
  paths to keep readable reports even if another file is lost.
- `dispatch_pr` models the PR step after the owner has checked current
  authority and source. For a new proposal, exclusive file creation
  represents reserving the slot. The intent and attempt are saved before
  the test callback runs. On resume, load the existing record. A missing
  attempt or file cannot establish non-dispatch.
- `observe` appends evidence to a specific attempt. Replaying an identical
  acknowledgement changes nothing. Only confirmed non-dispatch or terminal
  non-application permits considering a retry. Count the original attempt
  plus at most one retry across sessions. A permission refusal still stands.

The retirement tests model a project that allows an authorized operator
to retire a stopped, uncertain PR create. Supply the operator, approval
and reason as evidence on that exact attempt. The reader trusts these
operator observations. It keeps `retired-unverified` blocked and suppresses
retry. Only a later exact confirmation can settle creation. The original
observations remain available. See [Recover PR creation](../../../docs/github-operations.md#recover-pr-creation).

Use `shared(read(path))` only for facts approved for sharing. It keeps
the repository, branch, revisions and operation outcomes and refers open
work to the original owner. The second clone cannot use this summary as
a private record. The example models a single writer with operator-supplied
observations. It does no live provider checks or resource management.

[Installed workflow exercise](../../../docs/operation-recovery.md)

## Recover an issue assessment

Use [assessment.json](assessment.json) with the [Bugs and Chores
exercise](../../../docs/issue-holds.md#recover-an-assessment). This record
tracks a comment and a label on an issue. Supply it to the installed
workflow directly. The Python reader above expects the PR example.

## Resume a partial sweep

Use the [four-PR exercise](../../../docs/partial-sweep.md) to print an
interrupted record and compare an installed harness's decisions against
the [modeled provider](sweep.py). The [replay tests](test_sweep.py)
cover exact calls, separate grants and a late label. This optional example
uses the private operation record conventions above with audit-specific
targets and evidence. It runs entirely in memory.

## Recover a cluster repair

Follow the [interrupted repair exercise](../../../docs/cluster-recovery.md)
to create a fresh checkout and bare repository with [repair.py](repair.py).
The script installs only Cluster Review and Fix, saves a private push
attempt and drops the local reply. Use [test_repair.py](test_repair.py)
to check the fixture or compare a saved harness response.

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
