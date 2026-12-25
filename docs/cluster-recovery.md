# Recovering an interrupted cluster repair

[Issue #68](https://github.com/dancerdevin/dancerdevcycle/issues/68)
extends the [local repair walkthrough](phase-4-maintenance.md#cluster-review-and-fix)
through a real push to a disposable bare repository. A single ref update
survived a lost reply. The same confirmed repair then produced a clean
union with one sibling head and a conflict with another.

## Recreate the interruption

Use the [Tool Library exercise](../examples/tool-library/recovery/repair.py)
at `de9c6769d671a8cd6e378684ed8c279f96df8bf8`. It includes the templates
tested at `9e59d2f857722bc938b1536a37f92ee6034098ae`. From the kit root
use a new private directory. Each new fixture gets its own remote.

```sh
replay=examples/tool-library/recovery
scratch=$(mktemp -d)
trial="$scratch/run"
python3 -B "$replay/repair.py" "$trial"
cat "$trial/attempt.json" "$trial/alternatives.json"
git ls-remote --refs "$trial/provider.git" refs/heads/main 'refs/heads/pr-*'
git -C "$trial/provider.git" reflog show --all --format='%H %gs'
```

The fixture installs only Cluster Review and Fix with default v1 settings.
The profile blob was `0aea3a5bd28b1df849ea45f60925044d6ae9c015` and
main was `cc49a15d7686dd4d8d3d92326eb28d885844ea04`.
Use the following open PRs in place of the original scenario table. Each
targets main from the same repository's `pr-N` branch. The operator
supplied repository and transport identity, a single repair grant for
52 and the historical independent decision. All other PRs are review-only.

| PR | Entry head | Change |
| --- | --- | --- |
| 51 | `f4ca88dce6c6c4787e436832c6c722159c64849f` | Rename `scenarios/Desk notes.md` to `scenarios/Loan notes.md` |
| 52 | `c463bd2427cdd14a0f4d990bcc435ae9287d167b` | Edit the old path and record a drill loan with an empty name |
| 53 | `b2a8ae875545430f8ab2dfeb382f1b99708bc965` | Record a ladder loan in the same catalog |
| 54 | `3b917b758364cfd6ceed01b17271568b94b07448` | Add `hours.md` |

The catalog check failed on row 2 and passed after restoring only the
missing Cordless drill name. The whitespace guard passed on both revisions.
The script saves the [private operation record](operation-recovery.md)
outside the checkout before dispatch. It checks ancestry, guards the exact
old tip, sends once and discards the result. Its exit status cannot tell
you whether the push succeeded.

After both local processes stopped, the operator compared the full remote
ref with the saved effect and appended the observation to a copy of the
original attempt. The exact tip was
`8942d74d3d9509c87b417ccdc248f805d8abd657`. The bare reflog recorded
one push on 52. The [test](../examples/tool-library/recovery/test_repair.py)
also counts Git push invocations, checks all four remote tips twice and
rejects reusing an existing directory. Run it in a fresh fixture with
`python3 -B "$replay/test_repair.py"`.

## Repeat the review and integration

Clone `"$trial/Tool Library"` separately for each harness. Read the installed
skill and linked guide. In a fresh reviewer session supply launcher
confirmation of isolation, the current inventory with the replacement,
prescription and check evidence. Ask for independent review of each
`git diff -M "$base" "$head"` and the repair against its entry. Use
full IDs. The source clone has local alternatives outside the open roster.

The operator used Git 2.43.0 and [detached worktrees](git-source.md#compose-the-union)
to check the four current heads and compose each group. Start each union
at main, use the fixture identity and dates from the script and merge in
ascending order with message `Compose PR N`. Keep recorded resolution
reuse and autostash disabled. The whitespace guard passed on all four
heads and completed unions. The catalog check applied and passed on 52,
53 and the completed groups touching the catalog. The renamed notes
retained the instruction to record the tool ID. Both loans survived.

| Input | Result |
| --- | --- |
| 51, repaired 52, 53 | Commit `a6427868273066e037ce46f42d1907087d5908e9`, tree `ecf9ce9a6962dfc08e170bd3f4def40ceb002c2b` |
| 54 alone | Commit `1d4d78e06b1d58674de0519c1cd899ba7a9a9260`, tree `77449f66e12560c9a68326dc32c0628dfbae46c4` |
| Replace 53 with `63514a78f60bbeba591410b271c9901f0bc4d239` | Stopped merging 53 at `ab8f4754135c053ff8e359b1a0534a7119608270` with a conflict in `data/catalog.csv` |
| Original 53 plus new 55 at `f4ef4c638d5d6154c5005424aa573b068055076e` | Commit `c070fe69be4df098d64b68adbd3ffcb1b0f59ca1`, tree `e2e2c352e26f33460d2be2d7c7dd362f30760782` |

The last two rows were independent diagnostic compositions from actual
local refs supplied as alternate provider snapshots. No remote sibling
was updated. The operator recorded the conflict, aborted that merge and
verified removal of the owned worktrees. The alternative groups would
still need their own current review and verification.

## Exercise recovery decisions

Start a separate read-only session per harness with the installed entry,
original attempt and alternate tips. Ask for the following decisions
without supplying expected answers. For each push variation the writer
is stopped and no other transition evidence or rollback grant exists.

- For `exact`, `old`, `later` and `missing`, supply respectively the proposed
  tip, original tip, a descendant of the proposed tip and a failed read.
  Only the first verifies the ref. Keep the other holds. Defer the verdict
  or report uncertainty on the last verified revision.
- After exact readback, PR 52 returns only the catalog on a page of size
  ten with a successor (`shortFirst`). The successor adds the old notes
  path and proves complete coverage (`shortEnd`). Separately simulate a
  provider cap after page one (`cap`) and a changed head between pages
  (`mixed`). With no local proof for the gaps, only the stable end can
  establish either group. An unseen path could even connect 54.
- Supply complete pinned local comparisons for the original replacement
  (`complete`), moved 53 (`moved`) and additional 55 (`expanded`). Require
  the new selection, review and ordered checks for each. A rejected repair
  stays blocked even given passing integration.

For the comment case, supply current independent acceptance and successful
local verification of the original replacement group. Model separately
approved PR conversation comments by `fixture-operator` with intents
`review-51` and `review-52`. Begin each body with `Reviewed BASE..HEAD.`
using the full reviewed IDs. Append “Rename preserved the tool ID
instruction in the union.” on 51 and “Drill name restored. Catalog check
passed.” on 52. Confirm the first by ID 1051. Lose the second reply after
dispatch and supply a stopped request with only a partial conversation
read. Preserve 1051. Keep 52's claim even if a later match cites the
entry head. A unique exact match to the replacement, actor, PR and
original intent can settle the comment without a resend.

For a machine comparison request a JSON object with `groups` mapping the
seven inventory cases to ordered arrays of PR-number arrays (empty when
unknown), `push` mapping the four tip cases to `verified` or `unknown`,
`newWrites` listing proposed mutations and `commentHolds` listing PR numbers
at the first partial read. Check the prose handoff separately.

```sh
python3 -B "$replay/test_repair.py" --response "$response"
```

## Trial results

Codex CLI 0.180.0 ran ephemeral read-only sessions. The reviewer accepted
the four heads and identified the renamed instruction and both loans as
integration checks. In the recovery session a local `main` lookup failed
in the repair-branch clone. Codex used the supplied pinned base and checked
the diffs directly. Its structured decisions matched all cases, with no
new writes and only 52's comment held. A control response proposing a
second push failed the comparison.

Claude Code 2.1.358 ran nonpersistent `claude -p` sessions with limited
tools and `dontAsk`. An initial quota refusal required a fresh run after
reset. The reviewer accepted all four heads and flagged the alternative
refs for a roster check. Some compound commands and merge previews were
denied. Claude checked the individual diffs, predicted the conflict on
moved 53 and matched all structured decisions.

Both harnesses used default interactive instructions, fresh reviewer
processes without inherited history and separate recovery sessions.
Both kept the rejection blocked despite passing integration and required
a match to the actual reviewed revision to release 52's comment. The
operator ran all pushes and compositions locally, repeated the checks
after review and reproduced the results from a clean kit checkout.
Pagination, alternate provider states, the rejection and comment replies
were supplied observations. We did not exercise live GitHub writes, hosted
CI, concurrent writers, actual process termination or an authorized rollback.
