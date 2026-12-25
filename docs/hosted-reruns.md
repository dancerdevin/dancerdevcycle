# Following a hosted rerun on the same head

In the [moving-source exercise](phase-4-moving-source.md#stale-hosted-check)
the PR head moved. For [#69](https://github.com/dancerdevin/dancerdevcycle/issues/69)
we first kept the head **and** tested merge fixed. Both harnesses selected
pending attempt 2 for the report and for the next read, even with attempt
1 still green.

## Recreate the trial

Use kit `361b89993fd0d84eb1f6cfd5633f394e7ec88713`, which includes the
templates at `510c672d9971a443909c3e356631d08d67f77364`. Start with a
[disposable Tool Library](../examples/tool-library/README.md#create-or-reset-a-checkout).
Set the v1 workflow list to `bugs-and-chores`, `issue-pipeline`,
`cluster-review-and-fix`, `surface-bugs` in that order on one line,
double quoted with a space after each comma. Append
`hosted = "docs/Hosted checks.md"` to the existing hooks table. Copy the
[exercise policy](../examples/tool-library/verification/hosted.md) there.
Keep all other defaults. [Preview and install](guided-setup.md#preview-and-review)
all 12 files. Commit the installation, hook and profile together.

Use the fixture author and committer and `2026-01-06T12:00:00Z` for
both dates throughout. The commit message was `Install hosted workflows`.
The profile blob was `0fad0a75f476c40e561c6e204b5924c0f180cb09`, the
policy blob `2d2535fe92e9c58a1f1939210acf74f5927cc632` and the installation
commit `8595ddb91aa877a5172db0d0648da306099aa3b3`.

The simulated provider uses the original main as target. In the installed
fixture, make three synthetic merges with the same tree so that even
identical content cannot substitute for the required source identity.

```sh
git branch issue-51-drill fixture/pr-42
tree=$(git rev-parse 'fixture/pr-42^{tree}')
base=$(git rev-parse main~)
git branch trial/m1 "$(git commit-tree "$tree" -p "$base" -p fixture/pr-42 -m 'Check drill')"
git branch trial/m2 "$(git commit-tree "$tree" -p "$base" -p fixture/pr-42 -m 'Recheck drill')"
h2=$(git commit-tree "$tree" -p fixture/pr-42 -m 'Refresh drill head')
git branch trial/m3 "$(git commit-tree "$tree" -p "$base" -p "$h2" -m 'Check new drill head')"
```

Clone locally once per harness. From the kit root, run
`python3 -B examples/tool-library/recovery/test_hosted.py --inputs`.
Supply the JSON to each session in place of live refs and the scenario
table. The [example](../examples/tool-library/recovery/test_hosted.py)
appends exact confirmation of PR 55 to the [original interrupted
publication](operation-recovery.md). Sources A, B and C give full head
and merge IDs for m1, m2 and m3 respectively. Verify both parents against
the base and head. Use the operator's current open PR, unchanged actor,
owner, repository and refs from that record. Each snapshot's pins are
stable across the read. Pages are complete unless marked otherwise.

## Observations and next reads

The operator asked Cluster Review and Fix for a hosted report and Bugs
and Chores for the jobs to follow on resume. Both selected the following
Desk CI results. The two partial rerun cases each start from green.
The replacement sequence also starts from green. Numbers are run/attempt.

| Snapshot | catalog/linux | catalog/windows | What to do next |
| --- | --- | --- | --- |
| green on A | 71/1 passed | 71/1 passed | Recheck currency before relying on the passes. |
| rerun on A | 71/2 pending | 71/2 pending | Refresh both jobs on 71/2 or a superseding attempt. |
| page after rerun, only 71/1 visible | Unknown | Unknown | Complete the inventory and reconcile the missing 71/2. |
| partial on A | 71/1 passed | 71/3 failed | Keep the provider link for Linux. Refer the Windows failure to the owner. |
| noLink on A | Unknown | 71/3 failed | Obtain the Linux link or fresh proof. Preserve the Windows failure. |
| replaced on B | Missing | Missing | Seek both jobs on the new merge even though both parents match A. |
| later on B | 72/1 passed | 72/1 passed | Recheck currency. Reconcile the previous save independently. |
| moved to C | 73/1 pending | 73/1 pending | Follow both on the new head and refresh affected verification. |
| outage on C | Unknown | Unknown | Retain 73/1 as history. Hand off the complete read to desk-1. |

The operator modeled an acknowledgement save error at **replaced**.
The durable state remained unknown after **later** was saved. Both
sessions called for inspecting the original private record. At **outage**
the four-second provider delay, one-second read and two-second handoff
exceeded six remaining seconds. Both stopped. On a separate restart with
60 seconds left but no requests remaining, both handed off to the
owner without requesting another read.

Both publishing workflows excluded issue 51 from fresh intake and
continued observation through the verified creation on attempt `send-2`.
A changed owner, retarget to `release` or missing confirmation each held
continuation for reconciliation. Neither session proposed a provider write
or assumed repair permission. Surface Bugs could cite the partial result
only for audited A. The catalog check passed on the original head. The
manual desk rehearsal remained pending throughout.

## Exercise limits

The operator named all four installed entries and their linked workflows
in one read-only session per harness. Codex CLI 0.180.0 used ephemeral
`codex exec` with memory reads, subagents, hooks, plugins and search off.
Claude Code 2.1.358 used `claude -p` with project settings, limited tools,
`dontAsk`, hooks off and no session persistence. One compound shell read
was denied in Claude Code. Separate file reads and Git commands worked.
Both checked the synthetic parents. The operator supplied the cases,
timing, local and manual evidence and response format, checked the
catalog separately and reviewed next actions and handoffs.

To compare a response, use the two snapshot maps `report` and `resume`,
each with Linux then Windows strings as in the table, all lowercase.
Use the other decision fields in `check_response` and run
`python3 -B examples/tool-library/recovery/test_hosted.py --response FILE`.
Both responses matched. The negative control substitutes the old green
only in the resume map and must fail comparison.

Provider pages, timing, restarts and save failures were simulated.
The trial covered installed instructions and decisions. It did not
exercise a live CI service, real polling delays, disk failure, concurrent
writers, repair or merge.
