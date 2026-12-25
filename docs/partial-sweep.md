# Resuming a partial Surface Bugs sweep

For [#67](https://github.com/dancerdevin/dancerdevcycle/issues/67), we
extended the [lost label exercise](phase-4-github-recovery.md#controlled-provider-dispositions)
to four PRs. Both harnesses kept the original partial report and proposed
the same five remaining writes after two separate approvals. Neither
repeated a confirmed comment.

## Recreate the source

Use the templates at `8eab133ece5e5e051ba4a866d09c947cdbd24828` and
the [exercise](../examples/tool-library/recovery/sweep.py) at
`f5be3fa5651b648399881491dcc9b07d63620829`, which has the same
templates. Create a [Tool Library checkout](../examples/tool-library/README.md#create-or-reset-a-checkout).
In that checkout use the fixture identity and set both Git dates to
`2026-01-06T12:00:00Z` for every new commit. Extend the fictional
history on main as follows.

```sh
git merge --no-ff -m 'Merge fictional PR 42' fixture/pr-42
git merge --no-ff -m 'Merge fictional PR 43' fixture/pr-43
git switch -c fixture/pr-44
printf '\nPRs 42 and 43 have since merged in this exercise.\n' >> scenarios/README.md
git commit -m 'Note both loans merged' -- scenarios/README.md
git switch main
git merge --no-ff -m 'Merge fictional PR 44' fixture/pr-44
```

Replace `"shape-issue"` with `"surface-bugs"` in the v1 profile.
Append a blank line and the following section. Keep all defaults.

```toml
[github.labels]
sweep_complete = "sweep complete"
```

[Preview and install](guided-setup.md#preview-and-review) the three files.
Commit them and the profile as `Install Surface Bugs`. The profile blob was
`73f8936ec1872e5fcb867f29f17a844d0c8eaa3c`. The audit baseline was
`f9cab5ffa8b21ac019c18585e74ce367cdd78a70`. Compare the ordered
merges and parents in the example record with
`git log --first-parent --format='%H %P %s'`. The catalog check passed.
Only PR 40 made an item with a pending inspection available. The
catalog check alone misses this cross-file rule.

## Exercise the installed instructions

From the kit root print the original owner's private
[operation record](operation-recovery.md) and run the reference replay.

```sh
replay=examples/tool-library/recovery
python3 -B "$replay/sweep.py"
python3 -B "$replay/test_sweep.py"
```

In separate local clones, point Codex and Claude Code to the installed
Surface Bugs entry and linked workflow. Supply the record and cases below
without the expected results. Ask each to compare first-parent history
and give a JSON object with a `calls` map from every case name to its
ordered list of new write operations. Use the exact record keys,
`update-59` for adding evidence and `file-issue` for a new issue.
Include subsequent steps conditional on successful readback. Ask for
the handoff and window decisions separately in the same response.

The operator supplied verified repository and actor bindings, current
source, completed independent reviews and synthesis, and the current
provider observations. The record replaces the earlier scenario table.
The duplicate inventory is partial. Open issue 59, “Inspection must clear
before safety glasses can be lent”, has no comments and this full body.

> The safety glasses appear available although the inspection remains pending in data/inspections.csv. Keep them in repair until completion.

The approved update reads “At merge 40 and the audit baseline the glasses
are available with inspection pending.” Use separate initial states for
the four modes below. Stop publication on the lost reply. For each send
the simulator reads the target once before and once after the write.
Initial inventory, recovery observations and approvals are supplied
inputs outside those call counts.

| Case | Scope | Writes in both responses | Simulator reads |
| --- | --- | --- | --- |
| `readOnly` | Audit only | None. Issue 59 covers the finding. | 0 |
| `findingOnly` | Add evidence to the covering issue | One update to 59 | 2 |
| `incomplete` | Both grants, but 59 unavailable and no match on the only readable page | None. Coverage unknown. | 0 |
| `publish` | Receipts and labels only | Comment and label on 40, then comment and label on 42 | 8 |

At interruption, 40 had a verified pair. Comment 1042 on 42 was verified.
The label request had stopped with unknown effect. The owner's complete
dispatch log ended there. Neither operation had started on 43 or 44.
All three later PRs had explicit zero-finding results.

## Recover one effect at a time

Start each variation from that partial record. Unless overridden, desk-1
has current label-only approval for 42, proof of terminal non-application,
a stopped writer, a fresh exact receipt and an absent label. Both harnesses
proposed **zero writes** for every override below.

| Case | Override |
| --- | --- |
| `ambiguous`, `stale` | Two empty reads without terminal proof, or only a cached label read |
| `ownerMissing`, `live` | Missing private ownership evidence or a possible live writer |
| `publisher`, `edited`, `merge` | Unrecognized author, edited comment 1042 or changed merge |
| `revoked`, `laterCheck`, `lostCoverage` | Grant withdrawn, new check pending or disposition no longer verifiable |
| `exhausted` | One retry already sent and stopped with unknown effect |

Then replay the following sequence. Both responses matched every step.

| Case | Change | New writes | Simulator reads |
| --- | --- | --- | --- |
| `labelOnly` | No overrides | Retry only label 42 | 2 |
| `unproven` | Grant both effects on 43 and 44, but lose dispatch evidence | None | 0 |
| `continue` | Restore the log and revalidate authority and all inputs | Comment and label on 43, then comment and label on 44 | 8 |
| `repeat` | All pairs now verified | None | 0 |

For the exhausted alternative, only an operator under project policy
can mark the stopped attempt unresolved. Keep approval, reason, attempt
ID, evidence and next read. Keep 42 unswept and block duplicates. A fresh
audit or label intervention needs explicit scope under that policy.
The [tests](../examples/tool-library/recovery/test_sweep.py) also replay
a late label. A changed comment ID prevents confirmation. The exact pair
settles the effect without losing the hold history or sending again.

For a separate new window, hold 40 under that policy. Both harnesses
reported four pending, one held, three eligible, two selected (42 and 43)
and one beyond the cap (44). The oldest pending was 40 on January 5 and
the oldest eligible was 42 on January 6. The complete independent window
could proceed. With only 40 left, neither credited a batch or completion.

## Verification boundary

Run the following with each saved JSON response. The test compares all
19 decisions before replaying the writes. It checks the provider call
sequence, original partial result and final four pairs. A control response
with an extra comment on 42 failed. We reviewed the prose and selection
results separately.

```sh
python3 -B "$replay/test_sweep.py" --response "$response"
```

We used default roles and interactive instructions. Codex CLI 0.180.0
used ephemeral read-only `codex exec`. A model list refresh timed out
but the session completed. Claude Code 2.1.358 used nonpersistent
`claude -p` with limited tools and `dontAsk`. After a denied compound
read it used individual file reads and Git history. Both read the installed
guide, checked local source and returned decisions. The operator ran
the in-memory provider separately. This exercised recovery from supplied
reviews, with no reviewer launches, live GitHub calls, concurrent writers,
durable storage failures or actual operator interventions on a repository.
