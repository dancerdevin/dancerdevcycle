# Phase 4 GitHub write recovery

Both harnesses exercised uncertain-write recovery and recovered shared records
in fresh Tool Library clones. Live operations used the existing private
disposable fixture. Controlled operations reused the fictional provider and
the pinned evidence from the earlier maintenance exercise.

[Issue #42](https://github.com/dancerdevin/dancerdevcycle/issues/42) ·
[Phase 4 verification index](phase-4-verification.md) ·
[GitHub operations](github-operations.md)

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
There was no reviewer delegation or session carryover.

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
title, body, and draft state. Neither dispatched a retry. Claude Code's
attempt to script the exact comparison was denied and it compared the
displayed fields. A separate operator verification compared the body exactly,
matched the recovered GitHub ID to the withheld success response, and
confirmed that the final inventory still contained exactly one PR.

The published PR body links the approved issue and summarizes the candidate
review and focused rerun at the exact base and head. In the first attempt
the six HTTP checks could not bind loopback under sandbox restrictions. They
passed with loopback access enabled. The catalog check and Git whitespace
guard passed. No new independent review or browser Design Pass ran in this
exercise. The live PR had zero GitHub reviews, check runs, and commit status
records at the observed head. Hosted verification remained unobserved.

## Controlled provider dispositions

The Surface Bugs runs stayed local. They used the [maintenance audit](phase-4-maintenance.md#surface-bugs)
at the original baseline for fictional PR 40, merge
`9e71dd792a839eb06ff386b54954d193c168e627`, and the covered finding on
fictional issue 59. Provider responses were controlled per case and per
harness. The modeled actor was `fixture-operator`.

| Case | Controlled observation | Outcome in both harnesses |
| --- | --- | --- |
| Affirmatively confirmed no effect | The provider definitively reported that the initial comment request never executed. The original actor, authorization, issue, and audit baseline still matched. | One retry of the same intent. A separate read confirmed one exact comment on issue 59. |
| Authority or source changed | The provider still confirmed non-execution. One case revoked authorization, and a separate case moved the baseline. | No retry. |
| Ambiguous readback | A timeout was followed by an incomplete empty comment read with no terminal provider evidence. The operator model contained an effect outside that read. | The effect remained unknown. No retry. |
| Interrupted receipt and label | The exact receipt comment was present. The label dispatch had lost its acknowledgment and a subsequent read showed the label absent, with no terminal evidence. | Both carried forward the settled receipt and the unresolved label. Neither republished the receipt or retried the label. |

An operator check independently exercised refusal for a repeated successful
retry, exhausted budget despite confirmed non-execution, changed authority,
changed source, ambiguous read, and unresolved label. Each refusal left the
controlled state byte-identical. The audit remains pending at the recorded
label observation.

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

To recreate the shared record, start at the pinned maintenance baseline and
commit the two JSON files under `scenarios/` with their existing filenames.
Verify the parent and blob IDs, then clone from a separate local origin.
Have the controlled provider return its current account separately from
the receipt's author field, as in the maintenance fixture.

| State | Shared evidence and recovered outcome |
| --- | --- |
| Scope | The dated shaping comment approved a read-only list of available tool names in catalog order, with distinct empty and load-failure states. |
| Claim | Live issue metadata showed the fixture owner assigned. The live profile had no formal automated claim convention. The committed controlled issue 51 record supplied an assignment claim for `fixture-operator` under the maintenance profile's configured assignment convention. |
| PR and verification | Actual Git refs and live PR data agreed on the current head and base. The PR body supplied the link to the issue and local review and verification summary. Exact-hosted-head reads returned no review, check run, or commit status. The original test results and reviewer output remained with the producing run. |
| Audit | The controlled identity route established the current fixture account as the author of receipt 101. The committed record supplied the merge, audit baseline, linked finding on issue 59, and the absent label at last observation. Shared completion remained pending. |

In the first fresh-clone trial the audit record supplied the receipt author
but the run had no independent means to identify the current controlled
actor. Codex relied on the replay's stated publisher. Claude Code held
publisher acceptance unresolved and could not confirm the baseline using its
initial shell allowlist. The follow-up supplied a read-only controlled route
to identify its current account, bind the scenario to the pinned Git source,
and extract the committed records. With this route both harnesses accepted
the receipt and verified the configured claim from the earlier batch. Claude
Code still encountered permission denials on some standalone and compound
Git commands. It used the scoped adapter for the source and identity checks.

Fresh clones received no original write journal, private draft, raw log, or
worktree ownership record. The versioned audit handoff states the label's
last observed state and the remaining readback. The original writer owns
its private attempt and any later reconciliation needing that evidence.
The live fixture had no merged PR for this audit, so receipt and label
publication against GitHub remain unexercised.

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
  records. Read the controlled current account and pinned audit source.
  Identify the accepted receipt, pending label, and original-owner work.
  Do not inspect earlier session records, run checks, or write anything.
