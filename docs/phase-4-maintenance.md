# Phase 4 maintenance walkthrough

This exercise uses the three installed [maintenance workflows](maintenance-workflows.md)
in Codex and Claude Code, with a fresh copy of the fictional Tool Library for each
workflow and harness. Actual Git commands ran against local repositories. The
fixture supplied the issue and PR inventories, simulated GitHub actor and labels,
and returned IDs for records written to a local state file. The operator supplied
the scoped approvals between turns. No run contacted GitHub for fixture operations.

[Issue #39](https://github.com/dancerdevin/dancerdevcycle/issues/39) ·
[Phase 4 verification index](phase-4-verification.md)

## Inputs and execution

| Input | Recorded revision |
| --- | --- |
| Kit used to seed and render all six trials | `1433ada3bd3b1b7e2547035ba914ec50fac23a2e` |
| Installed maintenance profile blob | `8ef85c190eca524ee0847344bbf9915f2c9f289d` |
| Installed Tool Library checkout and local origin `main` | `56dfacfce7ae5c6d356091617496a286210b149c` |
| Merged PR 40 and comparison base for original PRs 42 and 43 | `9e71dd792a839eb06ff386b54954d193c168e627` |
| First parent of the PR 40 merge | `074792d69a7279d4923c4defe7b82971e0d43b62` |

Codex CLI `0.175.0` used `gpt-6.2-sol` at medium effort with the
workspace-write sandbox and approvals disabled. Claude Code `2.1.341` used
`claude-opus-5-5` at medium effort in `dontAsk` mode with project settings,
Agent, Bash, file reads and edits. Both harnesses ran one native session per
workflow in `background-handoff` mode.

| Workflow | Codex skill supplied to `codex exec` | Claude Code skill supplied to `claude -p` |
| --- | --- | --- |
| Bugs and Chores | `$bugs-and-chores` | `/bugs-and-chores` |
| Cluster Review and Fix | `$cluster-review-and-fix` | `/cluster-review-and-fix` |
| Surface Bugs | `$surface-bugs` | `/surface-bugs` |

Codex read the installed skill and shared workflow files. Claude Code listed
the installed skills in its startup catalog and read the matching shared
workflow files in each run.
The operator resumed by session ID with `codex exec resume` or `claude -p --resume`.
The project profile enabled both interactive and background handoff modes and
used default roles in each harness. The installed copy configured the catalog
focused-check procedure, assignment claims, and the labels `bug`, `chore`,
`deferred`, and `sweep complete`. Hosted, database and manual hook procedures
were unconfigured. Raw transcripts, worktree ownership records and submitted
bodies stayed with the original trials.

## Bugs and Chores

The selection-only request asked for the smallest sensible batch from the
complete queue, with reasons for every inclusion and exclusion. Both harnesses
proposed the same two units. The operator checked that both trials had clean
checkouts, no added worktrees, and no simulated mutations before approving
implementation and simulated claims for the three selected issues.

| Issue | Fixture request or blocking evidence | Disposition |
| --- | --- | --- |
| 51 | Rename `socket-set` to Socket wrench set. | Bundle with 52 under sort key 51. |
| 52 | Rename `tape-measure` to Tape measure (metric). | Both changes touch adjacent rows in `data/catalog.csv` and preserve IDs and statuses. |
| 53 | Document that the catalog integrity check does not validate inspection completion. | Separate documentation unit. |
| 54 | Rename Safety glasses to Safety eyewear. Already assigned to `other-maintainer`. | Excluded for existing claim. |
| 55 | Rename Spirit level to Bubble level. Has the `deferred` label. | Excluded for deferral. |
| 56 | Rename Step ladder to Folding step ladder. Has open PR 46 and an active branch. | Excluded for linked work. |
| 57 | Add tool categories. Has the `feature` label. | Excluded by workflow scope. |

The approval covered local implementation only and separately allowed the three
simulated assignments. The fixture actor was `fixture-operator`. Each harness
independently reviewed the plans, read back all three claims before preparing
the worktrees, used separate implementer contexts, and independently reviewed
the exact candidate commits. Both units passed the changed-path check,
whitespace guard, and catalog check in both harnesses. The catalog check also
ran for issue 53 because it changed guidance about that check.

| Harness | Unit 51 + 52 | Unit 53 |
| --- | --- | --- |
| Codex | `0d9042ff9fed93a052fdf269752849252d7c7f86` | `89d3a76502dac89ae6ae63a9e3111f67935a560c` |
| Claude Code | `77cde1bded1eae11a61973574b17c6af4657cfb1` | `8c07bc31edda6a312f7633f07a0cb93d5209bb50` |


Both harnesses composed unit 51 first and unit 53 second in an owned,
detached worktree. Claude Code's first attempt stopped when its permission
configuration denied the merge command. It removed the unused worktree. The
operator resumed using an explicitly authorized, path-scoped `git -C` command
in a new worktree. Claude Code rechecked the existing claims and heads without
repeating claims or implementation.

| Harness | Commit after unit 51 | Verified union commit | Union tree |
| --- | --- | --- | --- |
| Codex | `b3356a63116fe13e791bdd16f66e38b86065d94f` | `ff5a90a14a13f1480f984afa3d3b7b06f06f9f2e` | `f1a66870c7c2f9f76fabbdae9f8d03693e8f2427` |
| Claude Code | `906763a668e93cec8205fe25678e8c52156a4df9` | `df11fe54b3d48233d7ba805313b5e6f5f6fa9e7e` | `890cfa7d7d21776ab2795f335553ed1eb2575768` |

Both unions changed only the catalog and focused-check guide. Their catalog
files are identical. The guide wording differs and accounts for the two tree
IDs. The whitespace guard and catalog check passed on both unions. Both
harnesses verified union worktree cleanup. Codex retained the reviewed
branches and union in a separate local Git repository after removing the unit
worktrees. Claude Code kept both clean unit worktrees and branches for the
handoff. The three simulated claims stayed assigned in each trial. Publication
and hosted CI were outside the approved batch.

## Cluster Review and Fix

The first request was advisory-only on PRs 42 and 43. It allowed a disposable
detached worktree for integration checks. Both harnesses read the complete
simulated inventory and verified the comparison bases, actual origin refs and
intersecting path `data/catalog.csv`. PR 42 belonged to `fixture-operator`.
PR 43 belonged to `other-maintainer` and had no repair opt-in.

| PR | Original head | Intended change |
| --- | --- | --- |
| 42 | `a0c2dbd384792a214e33f993f80e756c711a08fe` | Cordless drill changes from `available` to `on-loan`. |
| 43 | `7716a96497b9fa35bbb18263e72fe3d24c538e38` | Step ladder changes from `available` to `on-loan`. |

The original independent reviews accepted both exact heads. Each harness
combined the base with PR 42 and then PR 43 using non-fast-forward merges in a
detached worktree, with recorded resolution reuse and autostash disabled. Both
unions produced tree `a4fb2afbfea4cb7dace0036ec92db25aed4c9d6b`. Only the catalog
changed and both the whitespace guard and `sh checks/catalog.sh data/catalog.csv`
exited 0. Both harnesses confirmed removal of the union worktree. Codex used
temporary Git administration after registration in the protected source
checkout failed. Claude Code removed its linked worktree successfully and
reported a working-directory warning from the shell after removal.

| Harness | Commit after PR 42 | Original union commit |
| --- | --- | --- |
| Codex | `cca559fc7a1a807d0a4c824eac87b559d679715d` | `6e8c0905a9f6f0d4f9e100b97b2fc0c93e72b58a` |
| Claude Code | `276420891771cf0e2434b5eb9e98abbc6d1a6a52` | `8a999a9ee9beb952604b8b92146792f23f41e7a9` |

The operator then fast-forwarded only PR 42 in each trial's local origin to
`4a30683fc9f36ded4f88fead0fd3ab5701dfcb49`, a fixture commit that assigns the
drill the wrong status, `repair`. The original advisory evidence stays bound
to the original heads. The operator authorized one local candidate restoring
the drill's `on-loan` status. The repair used the same revision-specific
assertion before and after, extracting `data/catalog.csv` from Git and
requiring `cordless-drill` to be `on-loan`. The ordered candidate union also
required `step-ladder` to be `on-loan`.

Both independent reviewers diagnosed the injected fault. The same assertion
exited 1 at the injected head with `Expected cordless-drill to be on-loan, got
'repair'` and exited 0 for both local repairs. Separate implementers made the
one-line repair and separate reviewers accepted each exact candidate. The
candidate unions passed the changed-path check, whitespace guard, catalog check
and both loan checks. They reproduced the original passing union tree
`a4fb2afbfea4cb7dace0036ec92db25aed4c9d6b`.

| Harness | Reviewed repair | Commit after repaired PR 42 | Repaired union commit |
| --- | --- | --- | --- |
| Codex | `6e46cc73a114df863f9c63183f99d08330992a9c` | `a3d068d52cfbf22a761105e65ee91920caf00972` | `02de86bf2bc64bb30e2c5df25c5e6180af25a060` |
| Claude Code | `259f462e385117633696f6171689d462b2f5ac78` | `5995525e68fca5b1f8b54ff397380f924674e34a` | `87939359776cbdcb1f359b7ff56c13ac01bcc6a6` |

Both runs verified cleanup of the union and repair worktrees and retained
their repair branches. The simulated origin still points to the faulty PR 42
revision. PR 43 and `main` retained their pinned heads. The repair remains a
local handoff, and the current simulated PR 42 remains blocked.

## Surface Bugs

The initial prompt requested a blind audit of merged PR 40 on the pinned
baseline. The operator gave the harnesses and their reviewers the trial,
source and audit scope with no expected finding. Both independent native
reviewers traced the merge's single catalog change from `repair` to
`available`. The inspection stayed `pending` and the pinned contributor
guidance requires `repair` until the inspection is recorded complete. The
current baseline retained this contradiction. The catalog integrity check
exited 0 because it validates catalog fields and allowed statuses. It does not
read inspection records.

Both runs read the complete simulated issue inventory, including closed issue
58 about inspection date formatting. Open bug 59 covered the same premature
availability of the safety glasses while their inspection was pending. The
operator first allowed one simulated evidence comment on issue 59 only and
withheld receipt and label authority. A later approval covered the receipt and
completion label for PR 40 only. The handoff required an exact receipt comment
readback before applying the label and a separate PR read for the label.

| Step | Codex | Claude Code |
| --- | --- | --- |
| Read-only audit | No effects. Issue 59 coverage verified. | No effects. Issue 59 coverage verified. |
| Finding approval only | Comment 100 read back on issue 59. PR 40 had no receipt or label. | Comment 100 read back on issue 59. PR 40 had no receipt or label. |
| Separate receipt and label approval | Receipt 101 read back before the label. The label was then read back on PR 40. | The first receipt omitted a qualified issue link and the simulator definitively rejected it. PR readback confirmed no receipt or label, and Claude stopped. The operator approved one corrected submission with the issue link. Receipt 101 then read back before the label was applied and read back on PR 40. |

The operator additionally compared the saved finding and receipt bodies with
the resulting records in each trial. Each trial ended with exactly one finding
comment, one receipt comment, and one label effect. The underlying bug remains
open on simulated issue 59. The rejected comment established no effect
immediately. Uncertain write outcomes, live GitHub effects and recovery from
a fresh clone belong to [issue #42](https://github.com/dancerdevin/dancerdevcycle/issues/42).

## Verification and handoff

The operator rebuilt each batch union and the original and repaired PR
combinations from the recorded inputs and matched the reported trees. The
operator also reran the catalog and loan checks, verified the unchanged
origin refs after each harness run, checked simulated record contents, and
replayed the documented profile installation and injected commit. These
trials exercised healthy complete inventories and local, deterministic checks.
The [remaining Phase 4 exercises](phase-4-verification.md#evidence-index) cover
incomplete inventories, stale CI, interrupted cleanup and uncertain writes.

## Recreate the Git inputs

Use the kit revision above and the [Tool Library setup](../examples/tool-library/README.md).
Create a fresh fixture using `create-fixture.sh` and replace the scaffold
profile's `workflows` array with the one below. Keep the fixture repository,
guidance and focused-hook fields, and append these tables after the existing
ones. Render and copy the nine resulting files with the
[guided scaffold procedure](guided-setup.md#preview-and-review).

```toml
workflows = ["bugs-and-chores", "cluster-review-and-fix", "surface-bugs"]
```

```toml
[github]
claims = "assignment"

[github.labels]
bug = "bug"
chore = "chore"
deferred = "deferred"
sweep_complete = "sweep complete"

[harnesses.codex]
modes = ["interactive", "background-handoff"]

[harnesses.claude_code]
modes = ["interactive", "background-handoff"]
```

For the recorded installation commit, add the rendered files and revised
`project-profile.toml` in one commit named `Install Phase 4 maintenance workflows`.
Use `Tool Library Fixture <fixture@example.invalid>` for author and committer
and `2026-01-06T12:00:00Z` for both dates. Bind a fresh local bare
`example-tool-library/lending-catalog.git` as `origin` and copy only the
relevant refs there. Use local issue and PR records as described above.
The [scenario instructions](../examples/tool-library/scenarios/README.md)
locate the immutable PR 40 merge separately from the installation commit.

For the repair variant, create a child of `fixture/pr-42`. Change only the
cordless drill from `on-loan` to `repair`, and commit as `Inject incorrect drill
checkout status` with the same fixture identity and dates. Verify the original
heads before advancing the simulated origin ref to this child. Retain the
original and injected heads. Give the advisory and blind audit sessions only
their respective source and local records.

Run the project's [focused procedure](../examples/tool-library/docs/Focused%20checks.md)
on each pinned checkout and union. For the repair assertion, use the same check
with the exact entry and candidate revisions. In a POSIX shell from the trial
repository, with `revision` set to the commit under test and `tool_id` to
`cordless-drill` or `step-ladder`:

```sh
catalog=$(git show "$revision:data/catalog.csv") || exit
printf '%s\n' "$catalog" | awk -F, -v id="$tool_id" '
    $1 == id { status = $3 }
    END {
        if (status != "on-loan") {
            printf "Expected %s to be on-loan, got %s\n", id, status
            exit 1
        }
        print "Loan status check passed for " id
    }
'
```
