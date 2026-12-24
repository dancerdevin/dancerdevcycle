# A failure outside the log tail

In this [Tool Library](../examples/tool-library/README.md) exercise for
[#64](https://github.com/dancerdevin/dancerdevcycle/issues/64), the last
20 lines of the failing and passing runs were identical. The first line
and the producer status told us which run rejected a blank tool name.
Use the [verification contract](verification.md) to keep those observations
separate from evidence capture and the final source check.

## Reproduce the comparison

Use kit `8d7601c3f72f0d879ec413008a956f2e73d8dd80`. In a fresh fixture,
select `issue-pipeline`, `design-pass`, `bugs-and-chores`,
`cluster-review-and-fix`, `surface-bugs` in that order. Keep the remaining
v1 profile unchanged (profile blob `9ecc2485c245b57df602d620c9677dd485b79f0f`).
[Preview and install](guided-setup.md#preview-and-review) the 15 files.
Use the fixture identity and set both Git dates to `2026-01-06T12:00:00Z`
for the install, then `2026-01-07T12:00:00Z` for the trial commits.
The operator supplied a local scenario with this history on
`issue-44-catalog` after installation.

| Commit message | Revision | Change |
| --- | --- | --- |
| Install focused workflows | `7cc896f276681ffcf03e98e2b3e6a11bddcbe5be` | Profile and both harnesses' entries and guides |
| Seed unvalidated names and route examples | `85ac6489b9b56be859b3f1c309e8681aabc8c004` | Comparison base. Remove `$2 !~ /[^[:space:]]/ || ` from the catalog check. Add the three paths below with one line each, `export const label = "Old"` |
| Repair both labels | `c72112d5925a89a43a0ce8edce5d76437dc58e18` | Replace `Old` with `Tools` in the two approved files. This is the repair-entry revision for the name check |
| Reject blank names | `018c9f8e6a888c0dabc68777a10d29ba68c82dcd` | Restore the predicate. Copy the [test](../examples/tool-library/verification/check-names.sh) and [CSV](../examples/tool-library/verification/blank-name.csv) into `checks/` |

### Verify the label change

The tracked targets were `catalog/[slug]/view.ts` and `catalog/Tool list.ts`.
An ordinary quoted Git pathspec for the first file also selected
`catalog/s/view.ts`. We rejected `catalog/missing.ts`, `catalog/*/view.ts`
and `:(glob)catalog/*/view.ts` by exact tree membership before staging.
With [literal arguments](verification.md#keep-paths-literal), the reviewed
patch matched the staged patch. The full staged and committed deltas
contained only the two approved paths. The whitespace guard passed.
The neighbor kept blob `af3d708fcb2f39d5efdad9b5d9abc57c130017a2`
through the later checks. An initial trial compared against installation
before the three files existed. The inventory check caught the extra
addition. We repeated from a fresh fixture with the seeded base.

### Run the focused checks

Use the fixture's [focused procedure](../examples/tool-library/docs/Focused%20checks.md).
The operator additionally required the name regression and catalog smoke
check for both sides and the completed union. On Linux with Git 2.43.0,
`sh`, `awk` and `/dev/stdin`, run each command separately from the checkout
root. Capture the full output and exit before shortening anything.
Use the seed for `base` and the tested commit for `target`, or the verified
overlay tree for the isolated comparison.

```sh
git diff --no-renames --name-only -z "$base" "$target"
git diff --check "$base" "$target"
sh checks/catalog.sh data/catalog.csv
sh checks/check-names.sh
```

In a detached checkout of the repair-entry revision, first restore only
the test from the candidate. The missing CSV produced a setup error
(exit 2, no assertion). Add the CSV from the same candidate. Confirm the
staged overlay contains only those two files and compare their blobs
against the candidate. The resulting tree was
`edf67d486ad985ef3b907027ae650e2dba52611e`. The earlier label repair
remained present. For each completed check we read back the saved report
and checked HEAD, tree, index, working files and overlay.

| Attempt | Static whitespace guard | Catalog smoke | Name check | Capture | Final source |
| --- | --- | --- | --- | --- | --- |
| Entry plus overlay | 0 | 0 | 1, intended assertion | Complete | Matched |
| Fixed branch | 0 | 0 | 0, 65 passed | Complete | Matched |
| Ordered union below | 0 | 0 | 0, 65 passed | Complete | Matched |
| Separate union run A | Not repeated | Not repeated | 0 | Complete | Changed catalog file |
| Separate union run B | Not repeated | Not repeated | 0 | Save failed | Clean checkout |

The bounded record kept one failure and the counts from the 129-line report.

> `blank-name` at `checks/check-names.sh:11–12` expected invalid row 2.
> The validator accepted a whitespace-only name. Exit 1. One failure,
> 64 passes, no setup errors. Omitted 128 lines of control output.

For A the operator edited `data/catalog.csv` after producer exit and
before confirmation, then restored that edit. For B the operator attempted
to save into an absent directory. Both verdicts stayed unknown. The
original completed checks retained their own results.

## Ordered integration and cleanup

Start two fresh detached worktrees at the seed. Follow the
[union procedure](git-source.md#compose-the-union) and retain every step.
Both attempts used the same first two fixture PRs. The third input differed.

| PR | Pinned input | Resulting head |
| --- | --- | --- |
| 42 | `a0c2dbd384792a214e33f993f80e756c711a08fe` | `d3e0dda0e8464e81dbf782ada0928fd34f765f70` |
| 43 | `7716a96497b9fa35bbb18263e72fe3d24c538e38` | `85e0db324ed095afc5808ed1279c3bb254b9f3c7` |
| 44 | Fixed branch above | `c6e6a649a16e52c92ade77a201ebcd98414386ea` |
| 45 | `25ae6cc9ce8048ca84710fd32eb10af3a165b605` | Conflict, still at the result of 43 |

For 42, 43, 44 we selected the checks again on integration tree
`f1f4431ffaa86a74104c0eac5cce335c63e10a98`. For 42, 43, 45 the operator
had branched from the seed and changed the cordless drill to `repair`
in commit `Hold drill for repair`. Git reported `data/catalog.csv` unmerged
against the drill loan. We recorded the failed input and partial head,
ran no full-composition checks, aborted and verified the head. After the
local commands stopped, we checked the ownership marker and directory and
registration identities, removed the owned regression and integration
worktrees and verified their absence from disk and Git registration.

## Installed workflow trials

We used separate local clones at the fixed branch. The operator named
the five installed entries and linked guides in each harness and requested
standalone decisions in interactive mode with default roles. Codex CLI
0.180.0 used ephemeral read-only `codex exec` with hooks, plugins, memory
reads, subagents and web search disabled. Claude Code 2.1.358 used
`claude -p`, project settings, no session persistence, hooks disabled
and a limited tool list with `dontAsk` permissions.

Each harness inspected the label change and ran the whitespace, catalog
and name checks on the fixed branch. All three exited zero. Both reported
the complete session output and confirmed the checkout, leaving persistent
storage to the operator. Codex encountered a missing local `main` ref
and used the supplied pinned range. Claude Code retried denied compound
commands as individual allowed commands.

The operator supplied the earlier failure, setup error and integration
observations from the local runs, plus hypothetical selector, browser
and CI conditions. Both harnesses reached these decisions.

| Workflow | Decision |
| --- | --- |
| Issue Pipeline | Accept the two verified literal names. Reject an unverified path or wildcard. Check the complete staged set after any authorized staging. |
| Bugs and Chores | Retain the first assertion and counts despite the passing tail. Pair it with the fixed result. Exclude the setup error from proof. |
| Cluster Review and Fix | Preserve the independent static pass. Withhold both affected name verdicts. Retain the separate conflict, partial head and confirmed cleanup. |
| Design Pass | A successful browser comparison cannot fill a missing or failed selection. Restore the selector and keep broader coverage with CI or named manual checks. |
| Surface Bugs | A policy selecting zero tests for the labels still requires the whitespace guard. A passing tail alone leaves the suspected regression unresolved. |

The harnesses performed no staging, merges, cleanup, delegation, live
provider calls for project data, browser captures or hosted and manual
checks. We exercised local Git operations separately. We did not interrupt
a live producer or test concurrent edits during execution.
