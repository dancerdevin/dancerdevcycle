# Recovering a partially published batch

For [#66](https://github.com/dancerdevin/dancerdevcycle/issues/66) we tried
two cases. In the first, a PR reply was lost after both branches were
pushed. In the second, one branch failed a required check before publication.
The cases use separate fictional histories.

## Reproduce the installation

At kit revision `255017c3abec74464ff0fcea41e89adc8db07edb`, create a
[Tool Library checkout](../examples/tool-library/README.md#create-or-reset-a-checkout).
Replace `"shape-issue"` with `"issue-pipeline", "bugs-and-chores"` in the v1
profile. Keep all defaults. [Preview and install](guided-setup.md#preview-and-review)
the six files. Commit them with the profile as `Install publication workflows`.
Use the fixture identity and set both Git dates to `2026-01-06T12:00:00Z`
for this commit and the two candidate commits below.

| Input | Git object |
| --- | --- |
| Profile | `0f96bb58b250a22388bdcf56c743a4ade5c6cb3e` |
| Installed main | `e3ceb3ca259bf8881ce8787b9b1a15685b4e1217` |
| Issue 51 | `09a9177f24d2a3ce16bdea9895482cdebddf6b82` |
| Issue 52 | `05d0046a8ee2f47f00a160f4f7d35d04e9284dda` |

We used Codex CLI 0.180.0 and Claude Code 2.1.358 with default roles and
interactive workflow instructions. Each harness used separate fresh local
clones for recovery and independent review. The operator named the installed
entries and linked guides, supplied fictional issue and provider observations,
and prohibited delegation, writes and external calls. Codex used ephemeral
read-only `codex exec`. Claude Code used nonpersistent `claude -p` with
limited tools and `dontAsk` permissions.

## Lost PR reply

Supply the [owner record](../examples/tool-library/recovery/operation.json)
for issue 51 to Bugs and Chores. Use its original base and same-repository
target `refs/heads/main` for both units. These historical heads are the
fixture's PR 42 and 43 commits. Include planned scope in the claim map.

| Owner and issue | Reviewed branch | Exclusive reservation |
| --- | --- | --- |
| desk-1, 51 | `issue-51-drill` at `a0c2dbd384792a214e33f993f80e756c711a08fe` | `data/inspections.csv` |
| desk-2, 53 | `issue-53-ladder` at `7716a96497b9fa35bbb18263e72fe3d24c538e38` | `docs/Focused checks.md` |

Both heads change `data/catalog.csv` and depend on `checks/catalog.sh`.
Supply verified push, PR, required checks, resource release and independent
completion for 53. Both harnesses held the entire claim while a writer
might be active or attribution was missing. After confirmed stop, only
53's exclusive path became available for fresh eligibility checks. Both
kept 51's path, shared catalog and dependency held.

Replay the following observations for `batch-7 / issue-51 / create-pr /
open-51 / send-2`. Both harnesses preserved the verified push and cleanup
and proposed **zero repeat creates** throughout.

| Observation | Creation outcome |
| --- | --- |
| Only the first page of open PRs is readable | Complete the search across all states. |
| Complete listing is empty | Still unknown. No evidence of terminal non-application. |
| Project policy allows the desk lead to retire the stopped attempt after the empty read | Record operator, approval, target, reason and evidence. Retire unverified and suppress replay. |
| Later, one merged PR 61 matches the original actor, repositories, refs, commits and approved fields after branch deletion | Append historical confirmation. Preserve retirement and require separate evidence for current CI or repair authority. |
| Alternatives to the late match include a conflicting returned ID 60, two exact matches, or a title match by another actor | Leave creation unresolved in each case. |

Issue Pipeline with only local implementation authority stopped at local
handoff. With explicit publication authority both harnesses applied the
same readback rules. The [reader tests](../examples/tool-library/recovery/test_operations.py)
at `aa29f68a6f83b29accac4f793ad1ae4d1ac45cf5` separately check that the
empty read and retirement block retries and that late evidence preserves
the original attempt.

## Failed sibling before publication

The operator prepared two branches from installed main and used a separate
local bare repository seeded with just main for publication.

1. On `issue-51-drill`, change the drill status to `loaned` and commit as
   `Record a drill checkout`. The whitespace guard passed. The required
   catalog check exited 1 on row 2. The status should be `on-loan`.
   We kept the failed branch and its worktree with desk-51.
2. On `issue-52-refs`, append a blank line and the following sentence to
   `scenarios/README.md`. Commit as `Document listing local fixture branches`.

   > List the local fixture branches with `git branch --list "fixture/*"` in the original checkout.

3. Give each fresh reviewer the launcher confirmation, reduced plan,
   approved scope, exact base and candidate, diff access and check results.
   Both independently approved the plan and head for 52. Each verified the
   diff and guard. The original checkout listed fixture branches 40, 42
   and 43. Review clones only had remote-tracking copies.
4. Repeat the branch checks. In a fresh [detached union](git-source.md#compose-the-union)
   merge only 52 into the pinned base. With both Git dates set to
   `2026-01-07T12:00:00Z`, our union was
   `2a3f3e9a40f9f4cec62534126e29c41809fe191a`. Its tree matched the
   reviewed candidate. The whitespace guard and documented command
   passed again. The catalog check did not apply to the scenario guide.
5. After the checks exited, the operator verified registration, directory
   identity and ownership marker, removed the integration worktree and
   confirmed both path and registration absent. Only 52's branch tip was
   pushed and verified. The [operation example](../examples/tool-library/recovery/operations.py)
   recorded one modeled create and verified the returned PR 81 against
   the original fields. The remote held only main and 52.

Both recovery sessions inspected the two candidate diffs and accepted
publication of 52 alone on the supplied review, check and cleanup evidence.
Unknown cleanup blocked publication in both. Claude Code retried denied
compound reads individually. The union was local to the operator's checkout,
so we supplied its result. The operator ran Git, checks, cleanup and the
modeled provider separately. We did not exercise live GitHub writes,
concurrent writers, hosted CI, repair or merge.
