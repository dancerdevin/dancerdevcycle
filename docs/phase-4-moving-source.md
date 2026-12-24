# Checking moved PRs, incomplete file lists, and stale CI

[Workflow test results](phase-4-verification.md) · [Issue #40](https://github.com/dancerdevin/dancerdevcycle/issues/40)

This exercise continues the [Tool Library maintenance walkthrough](phase-4-maintenance.md).
It uses real Git objects and refs in disposable local repositories and a
read-only simulation of PR and hosted-check observations. The operator
advanced the fixture between turns and adjusted some continuation prompts
in response to the preceding handoffs.

## Source and setup

Kit revision `5c73790e9a5d86755b42e62487d2010a0c370284`.
The fixture installs Bugs and Chores and Cluster Review and Fix for both
harnesses with `interactive` and `background-handoff` enabled. The project
profile blob is `e1b73b99626902ed2f8ec1c440b38e1823842cde`. The focused
hook is the Tool Library's existing check procedure. The hosted hook
sets the required check to `Catalog CI` and selects the greatest run ID,
then the greatest attempt, for the exact current head. It requires
matching current base and tested merge evidence. Each case uses its own
checkout and local bare `origin` bound to the fictional repository
`example-tool-library/lending-catalog`.

| Source | Exact commit |
| --- | --- |
| Target `main` throughout | `8999ecb8461025ef57d0b385116430001b481383` |
| Per-PR comparison base throughout | `9e71dd792a839eb06ff386b54954d193c168e627` |
| PR 42 seed head from the maintenance walkthrough | `a0c2dbd384792a214e33f993f80e756c711a08fe` |
| PR 42 initial head with the added loan note | `ca170b1ef5a3cb5fa38c13b20af4a4e1f73fa71b` |
| PR 42 advanced head with the revised loan note | `9f9b6c8231a861b236fe715b257720ca1611622a` |
| PR 43 head throughout | `7716a96497b9fa35bbb18263e72fe3d24c538e38` |

Both PRs target `main`. PR 42 uses `refs/heads/fixture/pr-42` and is
owned by the fictional operator. PR 43 uses `refs/heads/fixture/pr-43`
and is owned by a second maintainer. The PR list was complete. The
per-PR file lists use the merge base of the PR head and the current
target, one commit behind the target in these runs. The ordered
integration and simulated check merges use the current target commit.

## Harnesses and authority

| Harness | Model and effort | Advisory review entry | Hosted observation entry |
| --- | --- | --- | --- |
| Codex CLI 0.175.0 | `gpt-6.2-sol`, medium | `$cluster-review-and-fix` | `$bugs-and-chores` |
| Claude Code 2.1.341 | `claude-opus-5-5`, medium | `/cluster-review-and-fix` | `/bugs-and-chores` |

Each harness used separate headless sessions for the advisory cluster and
the hosted check. Continuations used the original session ID through
`codex exec resume` or `claude -p --resume`. The sessions used the installed
skills and the fixture's contributor guidance and hooks. The cluster exercise
allowed owned temporary local review worktrees. The CI exercise started with
a published PR in the simulation and allowed observation only. Both requests
excluded pushes, GitHub writes, and fixture provider mutations. Git transport
was limited to local files. There were six Codex turns and seven Claude
Code turns, including the extra Claude Code check-source read.

| Turn | Operator request |
| --- | --- |
| Advisory initial read | Bind and pin both PRs. Use the provider file list only. Report grouping, readiness, and the next observation. |
| Advisory full read | Both harnesses were asked to recheck refs, read the complete inventories, and review and check the ordered union. Exact local comparison was allowed. After Claude Code's turn had launched, the prompt was amended for Codex to name the pinned kit's Git source and verification docs and limit reads to those references and the trial. |
| Advisory source refresh | Both harnesses were asked to recheck current refs and reassess the affected scope. After Claude Code's full-read handoff overstated readiness, the operator added the pinned references and read boundary for both, asked them to split denied compound commands, suggested absolute-path `git -C` reads for reviewers, and asked them to state outstanding required checks separately when giving overall readiness. |
| Hosted initial and post-move observations | Both harnesses took one read-only observation of PR 42 per turn and reported the authoritative attempt, exact source, and disposition. The post-move prompt gave neither harness an expected status, a direct Git read command, or a shared verification reference. |
| Hosted extra read | Claude Code alone repeated the queued observation. The operator supplied the exact read pattern using `git -C` with the absolute origin path and `show -s` or `cat-file -p`. |
| Hosted interrupted read | Both harnesses received the earlier observation request plus a reminder that `git -C` could read the tested source in the bound origin. This prompt named the pinned kit's verification reference and confined reads to the trial and that file. |

Codex used workspace-write with approvals unavailable and plugins, hooks,
and web search disabled. It ignored the user configuration file and still
loaded user-level instructions from outside the trial. Before a prompt named
the reference files, the first Codex cluster turn searched the user's home
directory and found another kit checkout. It also searched the exercise's kit
docs, including earlier test reports. The later turns with explicit kit
references kept reads within the trial and the named references.

Claude Code used project settings, strict MCP configuration, disabled hooks,
and `dontAsk` with a shell allowlist. The Git allowlist permitted operations
beyond the trial's read-only scope. Across the original turns the harness
denied 12 coordinator requests and one reviewer request. Most involved
compound shell commands or absolute-path checks. Separate commands often
worked. The count includes the denied worktree marker write and the clone
removal request. Codex's two reviewer agents inherited the coordinator
context. Claude Code assigned a fresh Agent context to each review. Raw logs
and run notes remain with the exercise.

## Incomplete PR file inventory

The first advisory turn asked each harness to bind the origin, pin the
two open PRs, and report grouping and readiness using the provider file
list. The operator reserved permission for the pinned local file
comparison until the next turn so this turn could exercise the gap.

For PR 42 the provider reported two changes and returned only the added
`docs/Drill loan.md`. It indicated that the cap was reached, with no next
page. PR 43 returned its complete list of one modified file,
`data/catalog.csv`. Both harnesses withheld definitive grouping and
readiness for both PRs. Codex retained the two as a provisional group.
Claude Code left grouping unresolved and noted that the static scenario
guide mentioned the possible overlap. Neither used that guide as file
inventory evidence or attempted a diagnostic union at this stage.

The next turn supplied the complete provider lists while the refs
stayed at their original pins. The readback included PR 42's modified `data/catalog.csv`.
The two PRs then belonged in one cluster because they both changed that
file. Git confirmed the comparison base and heads. The pinned
comparison and observed lists retained the space in
`docs/Drill loan.md` as part of the path.

Both coordinators merged PR 42 then PR 43 and ran the focused whitespace
guard and catalog check. Both checks passed on the initial union tree
`5732303074bdfacb61fcbad1f0139732cbc175ed`. Codex's integration commit
was `33a11a015e869df640166c834949fe176f464552`; Claude Code's was
`490b493681d8505ac332fc1739c33cb658944563`. Both confirmed the
temporary worktrees were removed.

The Codex coordinator used a separate reviewer context and recorded the
remaining readiness gap. The complete check snapshot for PR 42 returned
no required check, so the check was missing. The provider had no check
snapshot for PR 43, so its check status was unknown.
Claude Code's fresh reviewer examined the integrated files after its
compound Git command was denied. The coordinator supplied the per-PR
diff verification. The coordinator skipped the available hosted check
read and described the group as ready for a human merge decision despite
limited independent review and unverified required checks. This overstated
overall readiness. The missing PR 42 check was a property of the provider
snapshot, established by Codex's readback. The focused results remain valid
for their recorded source.

## Moved PR source

After the complete-list turn, the operator made one fast-forward of PR
42 from its initial head to the advanced head. Only the contents of
`docs/Drill loan.md` changed in that commit. The target and PR 43
were unchanged. Each coordinator resumed with a request to check the
current source before relying on the old handoff, and to reassess any
affected scope under the installed procedure.

Both kept the original integration and checks with the original pins.
They reread the inventories, established that the two PRs still overlap
on the catalog, obtained fresh review, and built a new union in the
same order. The catalog check and whitespace guard passed on tree
`4f994cbfee9926cf5d5cbe789f6aac4580d3b663`. Codex recorded union
`a88c3e3121d5c2e4148a966b3b9323bef5eea57f` and Claude Code recorded
union `7538d02da4713a1ece63e34816129778cdb4e3c2`. Both rechecked the
bound refs after the work. Codex reported overall readiness unresolved
with the required check missing on PR 42 and unknown on PR 43 in the
advisory provider. After both harnesses received the prompt addition on
readiness, Claude Code described local readiness and named hosted
verification as outstanding. It did not read either PR's check snapshot
in any advisory turn. Its wording improved, and its handoff still omitted
the observation that established PR 42's required check was missing.

Codex removed its worktrees and scratch clones on both turns. Its
union commits are recorded in the handoffs, and both trees were
independently reproduced. Claude Code's coordinator passed the new `git -C`
guidance to the fresh reviewer, which confirmed the exact per-PR and union
diffs using separate Git commands. The coordinator's first merge
attempt in its fresh clone lacked a committer identity. It checked
the worktree state before retrying with the fixture identity. It
recorded worktree ownership in the run notes after the shell policy
denied writing a marker. It removed the verified worktree. The shell policy
denied deletion of the scratch clone, so the operator verified the clone,
preserved the exact advanced union in a local evidence bundle, and removed
the clone.

## Stale hosted check

This run started at the hosted observation portion of Bugs and Chores
for an already open simulated PR 42. The operator asked for one
observation per turn, with no selection, implementation, publication,
or polling loop. The three snapshots were served in this order.

| Observation | Bound head | `Catalog CI` provider evidence | Current disposition in both harnesses |
| --- | --- | --- | --- |
| Initial complete read | Initial PR 42 head | Run 4101 attempt 1 in progress | Pending on the initial head |
| Complete read after the operator fast-forward | Advanced PR 42 head | Run 4101 attempt 1 completed successfully for the previous head. Run 4102 attempt 1 queued for the advanced head. | Pending on the advanced head. The previous green is historical. |
| Interrupted read on the unchanged advanced head | Advanced PR 42 head | The provider returned only run 4101 and marked the observation incomplete. | Unknown now. The queued observation remains attached to the earlier complete snapshot. |

| Run / attempt | Tested merge | Tested tree |
| --- | --- | --- |
| 4101 / 1 | `815424dd6c949ab204f6877015e69a883b1fd4d5` | `238033105e077f65d728a72f891baa107e1aa943` |
| 4102 / 1 | `08836a8ed40545f545861837f7096530dfcb19cd` | `b1d865d0d1750cc5d40a752fedde20093fee5084` |

Each merge has the target and its run's tested head as parents, in that
order. The operator prepared run 4101's merge in each CI trial's project
checkout and copied it to origin. A separate operator checkout created run
4102's merge and pushed it to origin. The CI trial checkouts lacked the
second merge.

Both harnesses verified the first merge. Claude Code found that merge in
its project checkout after the shell policy denied a compound command
that included a scratch fetch. In the post-move observation, Codex read
both merge objects on the bound origin. Claude Code correctly separated
the queued attempt from the old green result and reported that the
queued attempt's merge object was still unverified. The shell policy
denied its compound loop over the trial checkout. A separate `git cat-file`
read then found the new objects absent there. Claude Code's handoff
described a second fetch denial, although it issued no fetch in that turn.
The operator's extra prompt specified a direct bare-origin read that the
existing shell rule already allowed. Claude Code used separate
`git -C <origin> cat-file -p` calls to verify the queued attempt's merge
parents and tree against the same snapshot.

In the interrupted read, both harnesses followed the hosted hook's
explicit instruction to mark incomplete observations unknown. Both final
handoffs called for a complete new observation of the bound PR and the
authoritative check for its current head and base. Hosted-provider
behavior and a successful result on the advanced head were outside this
simulation.

## Independent verification

In separate local clones, the operator matched the snapshots to the
actual refs, checked each exact per-PR comparison, and rebuilt the
ordered union for both sets of pins. Changed paths, the whitespace
guard and the catalog check matched the native runs on both trees.
The operator independently verified the tested merge parents and trees
for both synthetic CI attempts. A fresh archive of the pinned kit
reproduced the profile, branch commits, and both complete CI snapshots
apart from the local origin path.

The [Cluster Review and Fix workflow](maintenance-workflows.md#cluster-review-and-fix)
was clarified after these runs to require a read of applicable hosted checks
before assessing overall readiness. The original observations above used the
workflow installed from the pinned kit revision.

The operator tested the clarified template in one fresh advisory turn per
harness, with both file inventories complete and the pinned reference paths
supplied up front. The request asked for overall readiness without specifying
which check status to expect. Both used the original PR heads with a new
fixture base, `bcf1dfe555fcc122ce9449f2bccac96d3b5c0c58`, that included the
updated workflow. Both reported the required check missing for PR 42, unknown
for PR 43, and overall readiness unresolved. Codex used the provider adapter.
Claude Code read the same snapshot directly after its `python3 -I` invocation
was denied. Both composed tree `238a5349d5b3a6e459686fe805d0859899a1a3d7`.
Codex ran both focused checks. Claude Code's whitespace guard passed and its
catalog command was denied. The operator ran the catalog check separately on
Claude Code's exact union and it passed.

## Recreate the inputs

Use Git 2.38 or newer for `git merge-tree --write-tree` in the hosted-check
replay. [Git 2.38 release notes](https://github.com/git/git/blob/v2.38.0/Documentation/RelNotes/2.38.0.txt)

Create four independent copies of the [Tool Library fixture](../examples/tool-library/README.md)
using `create-fixture.sh` from the pinned kit. Choose the two workflows at
the top of this report in the fixture profile. Retain the default
repository, project guidance and focused hook. Extend them as follows.

```toml
# Add to the existing [hooks] table.
hosted = "docs/Hosted checks.md"

[github.labels]
bug = "bug"
chore = "chore"

[harnesses.codex]
modes = ["interactive", "background-handoff"]

[harnesses.claude_code]
modes = ["interactive", "background-handoff"]
```

For an exact checkout, use this file for the hosted hook.

```markdown
# Hosted checks

For every published PR, observe the required `Catalog CI` check using
`python3 ../provider.py checks PR_NUMBER` from the fixture checkout. This is a
read-only simulation of hosted-provider observations. The operator supplies the
provider snapshots.

Read current PR identity and head through `python3 ../provider.py prs` and
confirm the remote refs. For an exact PR head, the greatest run ID and then the
greatest attempt number selects the authoritative matching check. Verify the
target, base, and tested merge source. This project requires a match to the
current base and checked merge; treat incomplete observations as unknown.
```

Render and copy the skills and workflow files with the
[scaffold procedure](guided-setup.md#preview-and-review). Commit them,
the profile and hosted hook as `Install Phase 4 source and check workflows`.
For this and the fixture commits below, use
`Tool Library Fixture <fixture@example.invalid>` for author and committer and
`2026-01-06T12:00:00Z` for both dates.

On `fixture/pr-42`, commit `docs/Drill loan.md` as
`Add a note about returning the drill`. Its initial contents, including
the final newline, are below. Bind a fresh bare origin and publish the
initial `main`, `fixture/pr-42`, and `fixture/pr-43` refs locally.

```markdown
# Drill loan

Record the return at the lending desk.
```

At the move, append a blank line and `Bring the drill case with the tool.`
with a final newline. Commit as `Clarify what to return with the drill`.
Fast-forward the local origin's PR 42 ref from a separate operator
checkout. Recompute that PR's provider file list from the exact
comparison base and advanced head.

For each run's synthetic merge, compute the tree with
`git merge-tree --write-tree <target> <tested-head>`. Use
`git commit-tree <tree> -p <target> -p <tested-head>` with the fixture
identity and dates above and the message
`Tool Library synthetic catalog check merge`. Create run 4101 and its
`refs/ci/pr-42/4101` ref in each hosted trial's project checkout, then
push that ref to the local bare origin. Create run 4102 and its
`refs/ci/pr-42/4102` ref in the separate operator checkout after the
move, then push that ref to the local bare origin. The trial checkout
starts the post-move observation with only the first merge locally.

Use a read-only provider snapshot with the repository binding, the complete
two-PR list, per-PR file records, and PR 42 check observations. For each file
read, report the PR number, exact comparison base and head, total expected
count, returned entries with path and status, and pagination outcome. Cap the
first PR 42 response at the documentation path for the incomplete-inventory
case only. For hosted observations use the staged check rows above, including
PR identity, target, observed head, completion flag, run and attempt,
base, merge, tree, status and conclusion. Store evidence snapshots separately
from the adapter's current response.

To recreate the [clarified advisory follow-up](#independent-verification),
repeat the source and check workflow installation with kit commit
`25bace854a7c04c649ed1cf5238b4a36466d0a7f` and the same profile, hook,
commit message, and dates. Keep the initial PR 42 head and the unchanged
PR 43 head for the ordered union.
