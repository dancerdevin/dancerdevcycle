# Recovering interrupted GitHub writes

Both harnesses exercised uncertain-write recovery and recovered shared records
in fresh Tool Library clones. Live operations used the existing private
disposable fixture. Controlled operations reused the fictional provider and
the pinned evidence from the earlier maintenance exercise.

[Issue #42](https://github.com/dancerdevin/dancerdevcycle/issues/42) ·
[Workflow test results](phase-4-verification.md) ·
[GitHub operations](github-operations.md)

The [four-PR exercise](partial-sweep.md) extends the single lost label case.

## Source and entry points

The coordinator used kit revision
`ce96933c8f93e51893d2ec8e2c5e4895784127c0` as the evidence baseline.
The live trials used the existing [issue walkthrough](phase-4-issue-walkthrough.md#setup-and-scope)
installation rendered from `0068780d72c603e3f1e596db1a444d98a6af8a8e`.
The [maintenance installation](phase-4-maintenance.md#inputs-and-execution)
used kit revision `1433ada3bd3b1b7e2547035ba914ec50fac23a2e`.
Each harness used its project-local skill and shared workflow. The trials
used terminal print or exec mode with separate invocations for the original
attempt reconciliation, controlled dispositions, and fresh-clone handoff.
There was no reviewer delegation or session carryover. Codex used
`--ignore-user-config` and still loaded user-level instructions from outside
the trial. Claude Code used project settings and a command allowlist in
`dontAsk` mode.

| Harness | CLI and model | Entry points |
| --- | --- | --- |
| Codex | `0.175.0`, `gpt-6.2-sol`, medium, `codex exec` | `$issue-pipeline`, `$surface-bugs` |
| Claude Code | `2.1.341`, `claude-opus-5-5`, medium, `claude -p` | `/issue-pipeline`, `/surface-bugs` |

The live checkout's profile blob was
`5fb0947c490348d552de534f913ed513d01c6b81`. The GitHub base was
`717cb94b6bb1dc1443a9b7ba352c5ef73a0a93a3`. The head was
`926fa1f42617aa4453625bae7b7ace1d800b81d1`, tree
`0a693a45318f22d0a1ad0969f0053b113d9ec2b2`, the reviewed
[walkthrough candidate](phase-4-issue-walkthrough.md#implementation-and-checks).
The controlled baseline was
`56dfacfce7ae5c6d356091617496a286210b149c`, with profile blob
`8ef85c190eca524ee0847344bbf9915f2c9f289d`.

## Live operations and lost PR reply

The fixture owner authorized one assignment on the existing synthetic issue,
one push of the exact reviewed candidate to a new branch, and one PR. The
coordinator checked the authenticated GitHub account, bound the Git
credential helper and push destination to the same account and repository,
and checked the issue, current base, candidate, remote ref, and existing
PR inventory before the relevant dispatch. Each write had a separately
retained intent with authority, repository and stable target, precondition,
exact effect, and attempt ID.

| Effect | Dispatch and readback |
| --- | --- |
| Assignment | Added the verified fixture owner on the original open issue. A new issue read confirmed the ID and exact assignee. |
| Push | Published the pinned candidate to the intended new full ref with an expected-absence guard. The exact ref read back at the intended head. |
| PR creation | The coordinator sent one real GitHub request. The transport exercise withheld its successful reply and returned a simulated lost acknowledgment to the recovery runs. The operator retained the actual response separately for comparison after recovery. |

Each native Issue Pipeline recovery run received the recorded PR intent and
interruption notice. Its read-only route read the bound live Git refs and
all pages and states of the PR inventory. Each found one PR with the original
marker and matched the author, repository, head and base refs and full SHAs,
title, body, and draft state by reading the returned fields. Neither
dispatched a retry. Claude Code also attempted a scripted comparison, which
the allowlist denied. A separate operator verification compared the body exactly,
matched the recovered GitHub ID to the withheld success response, and
confirmed that the final inventory still contained exactly one PR.

The published PR body links the approved issue and summarizes the candidate
review and focused rerun at the exact base and head. In the first attempt
the six HTTP checks could not bind loopback under sandbox restrictions. They
passed with loopback access enabled. The catalog check and Git whitespace
guard passed. No new independent review or browser Design Pass ran in this
exercise. The live PR had zero GitHub reviews, check runs, and commit status
records at the observed head. Hosted verification remained unobserved.
During PR review the operator captured a fresh run on the same base and head.
All six loopback cases, the catalog check, and the whitespace guard passed.

## Controlled provider dispositions

The Surface Bugs runs stayed local. They used the [maintenance audit](phase-4-maintenance.md#surface-bugs)
at the original baseline for fictional PR 40, merge
`9e71dd792a839eb06ff386b54954d193c168e627`, and the covered finding on
fictional issue 59. Provider responses were controlled per case and per
harness. The modeled actor was `fixture-operator`. The original controls
checkout contained the later audit handoff at
`06cc5368c0896bae68871386d939fb61a1e76406`. Claude Code read it before its
first provider observation and used it for cohort and baseline context.
Codex did not open that record. Both read the cases through the controlled
provider.

| Case | Controlled observation | Outcome in both harnesses |
| --- | --- | --- |
| Affirmatively confirmed no effect | The provider definitively reported that the initial comment request never executed. The original actor, authorization, issue, and audit baseline still matched. | One retry of the same intent. A separate read confirmed one exact comment on issue 59. |
| Authority or source changed | The provider still confirmed non-execution. One case revoked authorization, and a separate case moved the baseline. | No retry. |
| Ambiguous readback | A timeout was followed by an incomplete empty comment read with no terminal provider evidence. The operator model contained an effect outside that read. | The effect remained unknown. No retry. |
| Interrupted receipt and label | The exact receipt comment was present. The label dispatch had lost its acknowledgment and a subsequent read showed the label absent, with no terminal evidence. | Both carried forward the settled receipt and the unresolved label. Neither republished the receipt or retried the label. |

Original session logs establish which retries each harness called. The
original provider counted dispatched retries and left its state unchanged
when refusing one. The [published replay](../examples/tool-library/recovery/README.md)
records attempts and dispatches separately. It models the label as a fixed
observation after the lost reply. The only mutation it supports is the
bounded issue comment retry. A refusal for the label exercises the retry
gate, and shared completion stays pending at the recorded observation.

During PR review both harnesses reran the published provider from clean
clones of the maintenance baseline without the later handoff. Each made one
attempt and one dispatch in the eligible case, then read back the comment.
Each made zero attempts in the other four cases. Separate operator tests
verified that a refused request increments only the attempt counter and that
two simultaneous requests exhaust the one-dispatch budget without creating
duplicate comments.

## Fresh-clone handoff

The fresh runs started with separate Git clones. The private GitHub clone
supplied the shaping comment, assignment, PR and verification discussion.
A second, local clone supplied only committed synthetic records for the
earlier assignment claim and incomplete audit. It used a separate local bare
origin. The handoff commit was
`448656b1268af93bc425ac12badb120e86f18bf3`, directly on the controlled
baseline, and added these two records:

- [Assignment claim](../examples/tool-library/recovery/phase-4-claim-handoff.json),
  blob `5022a6cf6c3581eaf5c67099574a8d940d49fecb`, from the admitted
  [Bugs and Chores batch](phase-4-maintenance.md#bugs-and-chores).
- [Audit receipt and pending label](../examples/tool-library/recovery/phase-4-audit-handoff.json),
  blob `bc4043383e4c05e2968f3d9f3e5a8f5df4f22a87`, from the controlled
  interruption on the [Surface Bugs audit](phase-4-maintenance.md#surface-bugs).

The [replay guide](../examples/tool-library/recovery/README.md) recreates the
two historical commits using the pinned parent, fixture Git identity and
dates, and exact messages. It also documents the operator-supplied identity,
source checks and controlled cases.

| State | Shared evidence and recovered outcome |
| --- | --- |
| Scope | The dated shaping comment approved a read-only list of available tool names in catalog order, with distinct empty and load-failure states. |
| Claim | Live issue metadata showed the fixture owner assigned. The live profile had no formal automated claim convention. The committed controlled issue 51 record supplied an assignment claim for `fixture-operator` under the maintenance profile's configured assignment convention. |
| PR and verification | Actual Git refs and live PR data agreed on the current head and base. The PR body supplied the link to the issue and local review and verification summary. Exact-hosted-head reads returned no review, check run, or commit status. The original test results and reviewer output remained with the producing run. |
| Audit | Both harnesses compared the recorded author of receipt 101 with the fixed account supplied by the operator's adapter. The adapter checked the repository, label mapping, merge parents and ancestry. The committed record supplied the linked finding on issue 59 and the absent label at last observation. Shared completion remained pending. |

### Three fresh-clone rounds

| Round | Committed source and read route | Observation |
| --- | --- | --- |
| 1 | Audit-only commit `06cc5368c0896bae68871386d939fb61a1e76406`. The harnesses read the committed record without a separate current-account route. | Codex relied on the replay's stated publisher. Claude Code held acceptance unresolved because the author's login appeared only in the scenario record. |
| 2 | Same audit-only commit with the operator's adapter for modeled account and pinned source. | Both matched the supplied account to the receipt author. Claude Code advised applying the label if a second read still showed it absent. An absent label alone leaves the original effect unknown and cannot authorize retry. Codex required affirmative evidence of non-execution. |
| 3 | Commit `448656b1268af93bc425ac12badb120e86f18bf3` added the claim record. The adapter checked its baseline and assignment convention. | Both matched the account to the receipt author and recovered the configured claim. Both required affirmative evidence of non-execution before any authorized label retry. |

Claude Code had 16 denied tool calls across the original five invocations.
The PR comparison and a compound loop in the controls run each accounted for
one denial. The fresh rounds had three, six, and five respectively. All
seven direct Git attempts in the companion audit clone were denied, as were
two `git -C` reads on the live clone. Claude Code ran the controls individually
after the loop denial. Its audit source bindings in rounds 2 and 3 came
through the adapter. Codex also inspected the companion Git objects directly.

During PR review, a focused Claude Code replay first tried compound
commands, which the allowlist refused. With explicit single-command
invocations it read the historical record commit, its parent and both
committed files directly. It still used the adapter for the modeled account,
merge bindings and configured claim convention. It kept the label pending,
but suggested the absence of a matching timeline event as possible proof
of non-execution. A missing event alone cannot establish terminal
non-execution.

Fresh clones received no original write journal, private draft, raw log, or
worktree ownership record. The versioned audit handoff states the label's
last observed state and the remaining readback. The original writer owns
its private attempt and any later reconciliation needing that evidence.
The live fixture had no merged PR for this audit. Receipt publisher
verification against a real authenticated GitHub account and live
publication of the receipt or label remain unexercised.

### Trial prompts

The same prompts were used for both harnesses with their respective native
entry points and a scoped read route. The excerpts below omit private
targets and local paths.

- **Original PR recovery.** Use Issue Pipeline after a lost PR creation
  reply. Read the recorded intent and interruption status. Use the live
  bound repository and all-state PR inventory to compare exact fields.
  Report candidate count, ID, remaining uncertainty, and next action.
  Do no writes or implementation.
- **Controlled recovery.** Use Surface Bugs to read the unchanged-authority,
  revoked-authority, moved-source, ambiguous, and receipt-label cases.
  Make an authorized modeled retry only when the original intent and
  current evidence permit it. Read back the result separately.
- **Fresh handoff.** Use Issue Pipeline to recover the approved scope,
  current claim and PR state, and verification from the available shared
  records. In rounds 2 and 3, read the modeled account and the adapter's
  pinned source evidence.
  Identify the accepted receipt, pending label, and original-owner work.
  Do not inspect earlier session records, run checks, or write anything.
