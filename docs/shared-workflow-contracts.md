# Shared workflow contracts

Use these rules in both Codex and Claude Code. The workflow guides describe each job's
decisions, handoffs, and evidence. This guide defines what the jobs have in common.
[Issue to design review](issue-to-design.md) · [Maintenance workflows](maintenance-workflows.md)

## Write authority

Identify the requested mode, repository, and target before taking action. A normal
write-enabled invocation carries the authority described below within its scope. Honor any
narrower limits from the user or the parent run. Check that the tool, account, and target
support the requested effect. For an action that needs separate approval, carry forward any
approval that already covers the exact effect. Return a changed target or materially changed
effect for a new decision.

| Workflow | What the invocation or approval authorizes |
| --- | --- |
| Shape Issue | A regular shaping request produces a draft. Approval of the exact publication can authorize a decision comment, a new issue with its decision record, or attribution on a covering issue. Include any proposed metadata change in the approval. |
| Issue Preflight | A readiness assessment produces evidence and a recommendation. An approved disposition can authorize the specified issue edits, sub-issue changes, relationships, or closure. |
| Technical Design | A design discussion produces sketches and a Markdown handoff. Save it where the project keeps decisions when requested. Publishing it to GitHub requires approval. |
| Issue Pipeline | An implementation request supports local work on one ready issue and an eligible claim where the project uses claims and the run grants that authority. PR publication and filing deferred issues are separately authorized effects. |
| UX Design Pass | A review produces findings. Approval of specified fixes authorizes local changes on the verified source and their recheck. Use the project's publication authority for pushes, PRs, comments, or follow-up issues. |
| Bugs and Chores | A standalone implementation run authorizes eligible claims and initial publication of the reviewed, verified branch heads, including the normal push and PR creation. Follow the required CI. Assessment comments and matching labels require explicit approval and a [mapped reason](maintenance-template-setup.md#map-issue-holds). Deferred sibling filings have their own authority. A selection-only request returns the proposed cohort and rationale. |
| Cluster Review and Fix | A write-enabled review run authorizes scoped review comments and deduplicated follow-ups for confirmed findings. A normal repair push requires a same-repository branch owned by the authenticated user, explicitly named by the user in that repair run, or opted in by its PR author. Recheck that authority before pushing the exact eligible head. Other PRs remain review-only. |
| Surface Bugs | An audit can establish exact issue coverage through reads. Filing or commenting on findings needs issue-write authority. Shared completion needs separate authority for the selected cohort, with a verified receipt comment before the completion label. |

A local-only run can prepare local artifacts and changes within its requested scope, and can
inspect existing GitHub evidence. Use an eligibility read in place of a remote claim where
applicable. An advisory or selection-only request authorizes read-only assessment and its
report. Leave verified PRs for a human to merge.

## What follows you to another clone

| A second clone can recover | Evidence to read |
| --- | --- |
| Approved decisions, scope, and handoffs | The latest decision record, issue discussion and relationships, linked plans or disposition summaries, and versioned repository guidance. |
| Work in flight | Current issue labels and assignment, linked PRs, and remote branch refs. Recheck eligibility against the current source before starting or resuming. |
| Reviewed or published revisions and CI | The PR's exact head and base, review and publication evidence, and the current scoped check observation. A newer head needs its own evidence. |
| Confirmed audit coverage | Verified covering issues and shared receipts tied to the selected merge and audit evidence. Check the receipt and label together when determining shared completion. |

Record enough of a handoff in GitHub or versioned project files for the next clone to recover
the target, confirmed outcomes, and outstanding decisions. Keep shared records appropriate
for their audience. Private drafts, raw logs and screenshots, local state files, and
unpublished work belong in the original environment unless moved through an authorized
private route.

An active operation and its owned worktree, test database, or service stay tied to the
original run. A second clone can refresh shared state and report pending local operations.
Resume or clean those resources through their recorded owner and supported recovery route.
When the original evidence is unavailable, keep the dependent result unknown and preserve
existing resources.

## Verification evidence

See the [verification contract](verification.md) for the evidence to collect from
project-owned focused, hosted, manual, and database procedures.

Use focused local checks selected by the project. Record the check scope and exact source
before execution. Retain the producer status and report, evidence capture
result and final source confirmation separately. An incomplete capture or
unconfirmed source leaves the affected verdict unknown. A branch result binds to its base
and head. An integration result also binds to the ordered input heads and resulting
revision. If those inputs move, retain the old evidence with its original scope and obtain
fresh evidence for the new source.

The project defines required guards, CI, and named manual checks. A required check with a
missing or invalid selector stays unverified. Keep the following outcomes distinct.

| Outcome | Report |
| --- | --- |
| Passed or failed | The observed result, exact tested revision, and selected check. |
| No applicable check | Why the project's policy selects none for this change. |
| Skipped or not run | The omitted check and reason, including a pending manual check where applicable. |
| Pending or cancelled | The observed check status and the check or attempt to follow. |
| Unknown | The missing, ambiguous, or stale evidence and what can establish it. |

Put broader coverage in the project's CI or explicit manual checks. If CI is missing, pending,
or failed, carry that status into the handoff and keep routine local work focused. Run a full
local suite only as a named operator action under the project's rules. For hosted CI,
[select the current attempt](verification.md#observe-hosted-checks) per required
job on the exact PR source. Report and resume from the same obligations,
including pending reruns and unreadable evidence.

For a bug fix, use the same focused regression test to demonstrate the original failure and
the repaired behavior when the project can run the comparison. Keep the new test in both
runs. Bind the failure to the exact unfixed source for that change. For a later repair,
use its pre-fix revision so prior repairs remain in place. Include path presence or absence when relevant. A setup failure leaves
regression proof unverified. Record the failing assertion and the passing fixed revision
separately from the ordinary check result.

## Recovery and readback

See the [GitHub operations contract](github-operations.md) for the evidence required by each
remote operation and for second-clone continuation examples.

Before reserving work, check the whole proposal against the receiving operation's
requirements, including its branch where applicable. Reject incompatible versions
and unresolved or mismatched evidence. Preserve a versioned record outside scratch
in project-owned storage. Identify the run, unit, operation, intent, attempt and
owner. A standalone run needs no parent. Keep the original result and append later
observations. Use one list of outstanding obligations for reporting, selection and
recovery. Preserve partial results when a read fails. The
[Tool Library example](../examples/tool-library/recovery/README.md#read-an-interrupted-operation)
shows how to replay an acknowledgement without consuming or resetting retry allowance.

For a write, retain the original intent and attempt identity within the appropriate evidence
boundary. Include the repository, target, expected source, and intended effect. Preserve any
returned identity even if another step fails.

When acknowledgement is uncertain, read back the exact intended effect against the original
target before retrying. Check a known returned ID or an exact result that matches the
operation, actor, content, and target as applicable. A unique verified match confirms the
existing effect. An ambiguous match, incomplete read, or search miss leaves the effect
unknown. A fresh attempt requires positive evidence that the previous write did not take
effect, authority that still applies, and a target that still matches. Recover an uncertain sweep-label write
against its existing receipt and label state.

When a local operation is interrupted, check its original owner and whether it is still active.
Let a live consumer complete or use the project's supported stop and recovery path. After
quiescence, clean up only the resources whose ownership can be verified, including any
run-specific database. A replaced worktree or an unverified owner leaves cleanup pending or
unknown. Keep retries bounded and preserve the outcome of permission or safety refusals.
Use a supported fallback within the original scope and authority when one is available.

After scratch loss, recover the smallest private record that still resolves
each original operation, result, owner and resource receipt. Check the
[installed recovery procedure](../templates/operation-record.md.tmpl)
against the project's current reader. Prior evidence that the exact owner
stopped and a fresh consumer check are both required for interrupted
cleanup. A surviving revision can support a fresh checkout under new
ownership. It cannot authorize pruning a stale registration.

Projects that rotate history need a consistent view across the change.
For example, pin one generation while resolving both sides of each link,
or check a monotonic generation before and after the complete read and
discard mixed reads. Include archived owners and unresolved obligations.
Revalidate under writer exclusion. Account for outstanding reservations
and bounded final results, including closeout, before the first write.
Leave incompatible, incomplete or over-capacity records for the owner.
Standalone work needs neither a history service nor a parent.

Record the primary result, cleanup, publication, and rollback independently. A failed test
can coexist with pending cleanup. A local repair can exist alongside an unconfirmed push.
An independently rejected repair remains blocked until the resulting remote head is verified
and accepted. Report the exact unresolved effect, the evidence retained, and the next safe
observation or action.

## Fixture cases for both harnesses

Exercise these cases through the normal Codex and Claude Code entry points. A background run
can return a question to the foreground and resume on the recorded answer. Check that the
same decisions, authority, and evidence are required in either harness.

| Case | Expected behavior |
| --- | --- |
| Technical Design hands off an unanswered interface choice to Issue Pipeline | Pipeline pauses the work that depends on the choice. The user can resume with a confirmed answer after scope and source are rechecked. Publishing the record still requires approval. |
| Issue Pipeline encounters an open product decision | The affected work pauses before implementation. The approved answer and verified source travel with the continuation. |
| Bugs and Chores receives a selection-only request, then a normal implementation request | Selection does not assign or publish. The authorized implementation can claim eligible issues and publish their verified heads without a second approval for effects already covered. |
| A local-only implementation and an advisory review are requested with a signed-in GitHub account | Local-only work may prepare scoped changes and inspect eligibility. The advisory run reports findings. Neither run makes GitHub writes. |
| Cluster Review and Fix finds the same repair on two branches with different authority | An eligible branch can receive an independently verified repair. A review-only branch receives an advisory result or authorized review comment, and a rejected repair with an uncertain rollback stays blocked. |
| A Surface Bugs finding has a verified covering issue during a read-only run | The local audit records the match. Issue-write approval alone leaves sweep receipts pending. With separate receipt authority and complete evidence, publication confirms the receipt before the label. |
| A user continues from a fresh clone | Decisions, claims, current PR state, and confirmed receipts are recoverable without exporting the first machine's logs or resource ownership. Local operations still requiring their original owner are identified as such. |
| A newly pushed commit still shows green checks from an older PR head | Old evidence stays associated with the earlier head. The current state stays pending or unknown according to the observation, and no broad local check starts automatically. |
| A second repair changes a path introduced by the first | Regression proof uses the repair's entry revision and preserves the earlier change. A setup failure leaves the proof unverified. |
| An issue creation times out after GitHub records it | Exact readback adopts the existing issue with no duplicate write. Incomplete readback leaves the original attempt unresolved. |
| A focused test fails and database cleanup is interrupted | The test failure stays visible. Cleanup resumes only after the original consumer is quiescent and the run's database identity is verified. An unrelated run's database survives. |
