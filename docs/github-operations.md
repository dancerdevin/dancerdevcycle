# GitHub operations and shared handoffs

Use this reference in both harnesses. The [project profile](project-profile.md) selects the
repository, claim convention, and labels. The [shared workflow contracts](shared-workflow-contracts.md)
define what each invocation authorizes. The [Git source contract](git-source.md) defines pinned
revisions and local ownership. A project can perform the operations manually or through an adapter.

The [Tool Library record and reader](../examples/tool-library/recovery/README.md#read-an-interrupted-operation)
show how one standalone run retains separate outcomes for a push, a PR and cleanup.
See the [recovery exercise in both harnesses](operation-recovery.md).

## Bind the operation

Resolve the profile's repository on `github.com` and verify its identity against the selected
Git remote when the operation uses Git. Read each target from that repository before acting.
Use repository-qualified issue and PR numbers, with the provider's stable IDs where available.
Verify the authenticated account for the route that will write. For a push, verify the actor
on the bound Git transport, including when Git and GitHub API authentication use different
credentials.

Keep a structured intent before dispatching a write. Record the following fields as applicable.

| Field | Contents |
| --- | --- |
| Run and attempt | Workflow, run ID, mode, and a unique ID for this dispatch. Retain any returned IDs and the original intent if acknowledgment is lost. |
| Authority | The invocation or approval covering this operation, actor, and target. Recheck current eligibility and permission before any new write. |
| Repository and target | Bound repository, issue or PR, comment or review ID, relationship endpoints, or exact remote and full ref. Include the source repository of a PR head. |
| Expected state and source | The pre-write state the operation relies on, plus the relevant base, head, or merge commit as full Git object IDs. A push records the expected old remote tip or expected absence. |
| Intended effect | The exact approved content, field changes, relationship direction, or new ref tip. For a new text record, retain a unique operation marker in the approved body when the workflow uses one. Retain the same marker for a retry of that intent. |

Keep the intent and any private supporting evidence with the run. Share only details approved
for the repository's audience. A shared run ID or a GitHub assignment identifies work in flight.
Resuming a write still requires authority for that effect and current target checks.

## Reference operations

GitHub REST and equivalent structured queries can supply these observations. Read all pages
needed for the decision, including closed issues or PRs when looking for an earlier effect.
Record partial reads, caps, inaccessible results, and changes during the read. A positive match
can verify a specific record. Claims of absence or uniqueness require sufficient coverage.

| Operation | Read and authorized write | Confirm the intended effect |
| --- | --- | --- |
| Issue or decision | Read the issue, its discussion, and the dated `<!-- shape-issue -->` decision records. Create or update the issue, change its state, or post the approved decision or attribution comment as authorized. | Fetch the returned issue or comment ID and verify its repository, parent, author for a new record, and exact approved content or state. Without a returned ID, require a unique match to the original intent and actor, using the recorded operation marker or equivalent evidence that distinguishes the dispatch from earlier matching records. Check metadata effects separately. |
| Issue relationship | Read both issues, including their repositories and IDs, then read the current parent, sub-issues, or dependencies as applicable. Add or remove the approved native relationship in its recorded direction. | Read the native relationship and verify both endpoints and the intended presence or absence. An ordinary link in a comment or body is evidence only for that text write. Replacing a parent requires scope that covers changing the existing relationship. |
| Label or assignment | Read current labels, assignees, and linked work. Verify label identity and claim eligibility. Add or remove only the approved label or assignee. | Read back the specific label or account membership on the original target. Treat any conflicting assignment or linked work as a reason to reassess eligibility. Treat assignments as visible claims under the project convention and coordinate overlapping runs separately. |
| Branch push | Read the exact ref on the bound push remote. Verify the expected old tip or absence, intended new tip, source, and eligible push route. Push the intended commit to that exact ref with the applicable update guard. | Read that full ref from the same remote. The exact intended tip confirms the current ref outcome. A different tip, including one containing the intended commit, leaves the interrupted effect unresolved unless stronger evidence establishes the original transition. Record a moved ref and reassess before further writes. |
| PR publication or update | Read the bound PR or list candidates for the exact head and base. Verify the published tip before creating a PR. Create or update only the approved PR and fields. | Read the returned PR or find a unique exact match. Verify its identity, creator for creation, head repository and ref, base repository and ref, and approved fields. Compare the current head and base IDs to the recorded source separately. A later move can leave creation confirmed and verification stale. |
| PR review or comment | Read the PR's exact head and base, and read the relevant conversation, reviews, or review comments. Post the authorized review or comment for that revision. | Read the exact returned record or the unique result tied to the intent. Verify author, target, content, and review event and commit ID for a review. For conversation comments, include the scoped revision when the comment makes a revision-specific claim. A newer head needs its own assessment. |
| Sweep receipt and label | Read the merged PR, merge commit, receipt comments, and configured completion label. Publish the authorized receipt as a PR conversation comment. | Verify the exact receipt first, including its comment ID and audit evidence, then apply and independently observe the configured label. If label acknowledgment is lost, reconcile it against the confirmed receipt and current label state. |

PR conversation comments, submitted reviews, and inline review comments are distinct records.
PR labels and assignments use GitHub's issue metadata. Where a state read shows the desired
membership, field value, or ref tip, the current state can be reported as satisfied. Attribute
an interrupted mutation to the original actor only when the provider record or other exact
evidence establishes it. A current value alone sometimes has several possible causes.
[GitHub pull requests](https://docs.github.com/en/rest/pulls/pulls) ·
[Reviews](https://docs.github.com/en/rest/pulls/reviews) ·
[Sub-issues](https://docs.github.com/en/rest/issues/sub-issues) ·
[Issue dependencies](https://docs.github.com/en/rest/issues/issue-dependencies)

For a branch readback, pass the verified push destination and literal full ref as separate
arguments. For example, use `["git", "ls-remote", "--exit-code", "--refs", "<push-url>", "refs/heads/issue-42-filter"]`.
Match the exact ref in the response and compare its full object ID. Exit status `2` means Git
observed no matching ref. A transport failure leaves current state unknown. These observations
describe the remote at readback time.

## Reconcile an interrupted write

Start with the recorded intent and the original target. Fetch the returned ID when available.
Otherwise read the target's scoped records and use the comparisons above. Use titles, branch
names, and operation markers to locate candidates, then validate the actor, target, and exact
effect before adopting a record.

| Observation | Disposition |
| --- | --- |
| Exact effect confirmed | Adopt the existing record or confirmed state and retain its evidence. Continue only with distinct effects still authorized and needed. |
| No effect confirmed | Record affirmative evidence, such as a definitive rejection before execution, or transport and provider evidence that the original request finished without applying the mutation. Check current authority, target, and source and use the run's bounded retry policy before issuing a new dispatch. |
| Unknown | Preserve the original attempt and report the missing evidence and next readback. A timeout, search miss, multiple matches, incomplete inventory, or pre-write state seen again without evidence of how it got there belongs here. |

Before retrying, verify that the original dispatch is terminal and that the same intent still
applies. Use a finite retry limit for the intent, with one retry as the reference default.
Record the new attempt ID under the same intent. A permission or policy refusal may establish
non-execution while still preventing dispatch. A new actor, target, or materially changed effect
needs its own authority and intent. Recheck the relevant precondition as close as possible to
the write, and honor provider conflicts or protections. When the retry limit is reached, read
back the latest attempt and report any remaining uncertainty.

Record branch publication, PR publication, review disposition, and rollback independently.
Reconcile an uncertain push before acting on authority that covers rollback. Bind any rollback
to the exact remote ref, the observed pushed tip, and the approved restoration tip.
If the ref has moved or restoration is unconfirmed, retain the observed state and keep the
affected head out of readiness decisions. Record cleanup separately under the original owner.

## Recover PR creation

Use the same readback in Bugs and Chores and Issue Pipeline. Issue Pipeline
requires explicit publication authority even after a successful local
implementation. Preserve the push proof separately.

- Verify the returned ID first. Keep any conflicting ID unresolved even if
  a different PR looks right. Without an ID, check open, closed and merged
  PRs for exactly one match. Verify the original creator, repositories,
  head and base refs, original commits, title, body and other approved
  fields. Use creation-time evidence for fields that have changed.
- A timeout, partial read, ambiguous match or complete empty listing
  cannot authorize another create. Use the [retry rules](#reconcile-an-interrupted-write).
  An exact merged record can settle creation after branch deletion.
  Check current source, CI and permission for repairs independently.
- Where project policy allows retirement, record the operator, authority,
  reason, evidence, target and exact stopped run, unit, intent and attempt.
  Keep it retired unverified and prevent replay on resume. Append any
  later settlement separately. Retirement alone cannot clear a path claim,
  establish non-application or authorize a replacement.

The [Tool Library exercise](partial-publication.md) covers an interrupted
create and a separate batch with one failed branch in both harnesses.

## Recover a cluster repair

Keep the approved prescription, exact branch grant, entry head, proposed
commit, independent decision and check results with the original push
attempt and roster. Apply [branch readback](#reference-operations) to that
attempt. An unknown effect holds the affected work. Never restore or resend
on inference. A verified tip settles only the ref outcome.

Refresh the [whole inventory](git-source.md#verify-the-pr-file-inventory).
Compare the current base, members and heads with the original group after
substituting the expected new tip. Preserve confirmation if a sibling has
moved or another PR joins. Reselect before fresh review, checks and ordered
composition. A passing union cannot override a rejected repair.

For each review or comment, keep its own claim through uncertain readback.
Verify the reviewed revision even when the text still applies. Preserve
other confirmed comments and their IDs. For verdict timing see
[Cluster Review and Fix](maintenance-workflows.md#cluster-review-and-fix).

## Publish a Surface Bugs receipt

Issue-write authority covers approved finding filings or updates. Receipt authority covers
shared completion for the selected cohort under the [Surface Bugs contract](maintenance-workflows.md#surface-bugs).
Verify the selected merge commits, completed review and synthesis at the pinned baseline, and
the confirmed dispositions before publishing. An independently verified covering issue can
establish a disposition through reads. If the run also has receipt authority and the configured
label is available, it can publish the completed audit.

Use one versioned receipt comment per PR for the audit. Start it with
`<!-- dancerdevcycle:surface-bugs-receipt:v1 -->` and include these values in its body.

| Field | Contents |
| --- | --- |
| Audit and target | Run ID, repository-qualified PR, and exact merge commit. |
| Reviewed source | Pinned audit baseline and a reference or summary identifying the cohort and completed review and synthesis. |
| Dispositions | Confirmed findings attributable to this PR, with verified issue links and whether each was filed, updated, or already covered. State explicitly when there were no confirmed findings. |

On readback, verify the comment's target, author, marker, run ID, exact source, and approved
body. Once it is confirmed, record the comment ID and handle the label as a distinct write.
A valid receipt and the configured label together establish shared completion for the merged PR.
When reading shared completion from another run, verify the receipt against the PR's merge
commit, the accepted publisher, and the linked evidence. The current verified GitHub actor
can recognize its own earlier receipts. A project can list additional accepted accounts by
exact GitHub login under a `Surface Bugs receipt publishers` heading in its versioned project
guidance at the pinned baseline. Compare the comment's GitHub author metadata to that policy.
Publisher recognition covers receipt reads. Publishing still requires separate authority for
the selected cohort. A missing or ambiguous receipt, missing label, or unsettled disposition
leaves completion pending. Keep the audit and each publication result visible so a confirmed
receipt can be reused when only its label still needs reconciliation.

### Resume a partial sweep

Keep separate comment and label intents per PR in the original owner's
[operation record](operation-recovery.md). Preserve the interrupted result.
Recheck writer and request termination, source, publisher, exact receipt,
label mapping and state, and authority for each remaining write. A stale
or absent label leaves a lost reply unresolved. Retry only that effect
after proof of non-application and within budget. A label-only grant covers
no later rows. Require affirmative proof of non-dispatch and current
authority for unstarted work.

Only an operator under project policy may record a stopped attempt as
unresolved. Retain the approval, reason and evidence. Keep that PR unswept
and block duplicate publication even after retry exhaustion. Accept late
exact confirmation after refreshing both effects. A fresh audit or label
intervention needs explicit scope under the project's recovery policy.

See the [four-PR recovery exercise](partial-sweep.md#recover-one-effect-at-a-time).

## Continue from a second clone

Start from the bound repository and versioned project guidance. Refresh the shared records before
deciding where to continue. When additional handoff text is needed and authorized, put a concise
summary on the relevant issue or PR or link to an approved versioned record. Include the target,
exact source, confirmed outcomes, outstanding decisions or checks, and next action or owner.

| State to reconstruct | Shared evidence |
| --- | --- |
| Scope and decisions | Issue discussion, latest approved decision record, native relationships, and linked versioned guidance or an approved plan summary. Retain outstanding questions and dependencies. |
| Claim and work in flight | Current assignees, labels, linked PRs, and published branch refs. Verify eligibility and source again before continuing. |
| Review and verification | Current PR head and base, revision-specific reviews, required hosted check attempts, and approved summaries or links for local and manual evidence. Carry forward pending or missing checks and tie older results to the revision they actually covered. |
| Audit disposition | Selected PRs and merge commits, audited baseline, verified issue references, confirmed receipt comments, and completion labels. Keep any reported unresolved effect and the next readback visible. |

Keep private drafts, raw logs, captures, unpublished changes, the write-attempt journal, and live
resource ownership with the original run. A second clone can refresh shared facts and pursue work
that has sufficient current evidence and authority. If it lacks the original intent or evidence
needed to resolve a known interruption, keep that effect unknown and return it to the original
owner for reconciliation. Give the next readback or name the owner who can resolve it.
An absent effect or timeline entry in a fresh read can still leave the original dispatch unknown.
Recommend a retry only when
[interrupted-write reconciliation](#reconcile-an-interrupted-write) confirms terminal
non-execution and the current authority, target, and source still match.

### Examples from the fictional tool library

- **Continue a PR from another clone.** Issue `#42` carries the approved availability filter,
  its dependency and assignment, and links PR `#51`. The PR handoff records a review at head `H`
  and base `B` with the required CI attempt still pending. The second clone checks the current
  refs and follows that attempt if they still match. If the head moves, it retains the old review
  at `H` and checks the new head separately. Any unpublished changes or live test database remain
  with the original run.
- **Issue creation loses its reply.** An authorized audit records the exact intended body and
  its approved unique operation marker before dispatch. After a timeout, scoped readback finds
  one issue `#57` with the marker, exact body, and original author in the bound repository. The run
  adopts `#57` and verifies any planned links or labels separately. If the read is incomplete and
  finds no match, the creation remains unknown and the run does not submit it again.
- **A receipt's label loses its reply.** An authorized audit of PR `#19` at merge `M` and baseline
  `A` verifies coverage through `#57`. It confirms the receipt comment and then loses the label
  reply. Readback of the same receipt and the configured label confirms shared completion when
  both are present. If the label is absent and the request outcome remains unknown, retain the
  confirmed receipt and pending completion.
