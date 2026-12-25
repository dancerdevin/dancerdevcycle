# Issue to design review

Shape Issue settles what people need. Issue Preflight establishes what work remains.
Technical Design lets you work through code-level decisions before implementation, or use
the same discussion on a code question of its own. Issue Pipeline implements and verifies
one ready issue. UX Design Pass reviews the built experience and verifies approved refinements.

Start at the first stage the project still needs. An issue with a verified scope and settled
decisions can go straight to Issue Pipeline. A built feature can go straight to UX Design Pass
with a verified revision and enough context to identify the user journeys.

The [shared workflow contracts](shared-workflow-contracts.md) cover write authority,
verification, and recovery across both harnesses.
Use the [template render guide](issue-to-design-templates.md) to install these workflows.

## Shape Issue

Start with one issue number or URL, or a raw description. For an existing issue, read the
discussion and related work. Verify the current behavior and look for a covering issue
before proposing new work. Identify the people affected, their goal, the obstacles today,
and what a successful outcome looks like. Compare the current and proposed journeys,
including the failure and recovery states that change what people can do.

The user confirms the problem and scope and settles product or policy choices. Present the
concrete options and tradeoffs for consequential questions. Record each answer with its
reason, and identify who owns any deferred decision and when it is needed. Distinguish
verified current behavior, assumptions, and user decisions. Pause any work that depends on
an unanswered decision. The remaining questions can travel to preflight with their
dependencies visible.

Keep a working draft with the problem, intended outcome, boundaries, journeys, decisions,
constraints, and open questions. For a GitHub write, preview the exact target and content
for approval. The approved action may record decisions on an existing issue, create a new
issue with its decision record, or attribute the request to a verified covering issue. If
the target or content changes, return for approval. Read back the approved GitHub effects
and report confirmed issue or comment links and any pending steps.

Hand off the issue identity and the latest approved shaping record. On GitHub, use a dated
comment with the `<!-- shape-issue -->` marker so later stages can find it. Include the
decisions, constraints the implementation plan must honor, and any unresolved questions. For
private handoffs, give the user a draft reference and record approved decisions in a
project-accessible place when authorized.

## Issue Preflight

Start with one existing issue. Read its discussion, the latest approved shaping record, and
any related plans. Verify the current default-branch revision and compare each requested
outcome with the code, tests, merged work, and related open issues and PRs. Follow the
actual user entry points and consumers. Judge whether each outcome is delivered, still
missing, superseded, or covered elsewhere. Incomplete evidence leaves the affected
conclusion open.

Recommend one of three dispositions.

- **Keep a single issue** when the remaining outcome is cohesive. State the verified scope,
  constraints, prerequisites, and what makes it ready.
- **Split and sequence** when parts can be delivered independently. Identify prerequisites,
  companion work, and later follow-ups. Preserve the original request and approved decisions
  in their new locations.
- **Close** when the work has been delivered, superseded, or is no longer needed. Give the
  reason and supporting evidence.

A readiness assessment can be delivered locally. Apply issue edits, new sub-issues,
relationship changes, or closure only under the approved disposition. Bring conflicting or
unresolved product decisions back to the user and mark the affected work as blocked.
Compare the invocation with the latest approved decisions. If it introduces a material
product choice, ask for explicit confirmation and pause the affected work. For unchanged
scope, use checks that exercise the approved states. Include an additional boundary case
when the user requests it or the approved outcome depends on it.

After the user confirms a new choice, record it with its reason in the assessment. When
another stage or clone needs the shared record, keep dependent work paused until the
authorized update is verified. The receiver reads the approved record before proceeding.
An authorized private handoff can carry this evidence when project policy permits it.

Hand off the verified default-branch revision, issue identity, chosen disposition, scoped
outcomes, dependency order, and relevant decisions and constraints. Include the plan or its
private reference where useful. Record the decisions and readiness evidence needed by the
next stage in the project's handoff. See the [Tool Library scope approval
exercise](phase-5-preflight-scope.md) for the observed behavior in both harnesses.

## Technical Design

Open `$technical-design` in Codex or `/technical-design` in Claude Code. Bring a code
question, a code area, or the handoff from Issue Preflight for a ready issue. Walk through
a small sketch of types, function signatures, or interfaces with a representative input
and failure. Use the examples to settle choices about ownership, guarantees to callers,
and how failures cross boundaries.

The skill returns a short Markdown record with the issue or code scope, source revision,
agreed decisions and reasons, open questions, and verification implications. You can
pass it directly to Issue Pipeline or save it at the project's chosen location. To move
between sessions or clones, give the receiver the record or a reference it can read.
Confirm consequential choices in the discussion and approve any GitHub publication separately.

The [Tool Library Technical Design exercise](technical-design-exercise.md) records the
standalone discussion and the Pipeline handoff in both harnesses.

### Adopt Technical Design from v0.1

To adopt this workflow from v0.1, add `technical-design` to your intended profile and
follow the [scaffold upgrade review](scaffold-upgrades.md#preview-and-review-an-upgrade)
from your recorded baseline to a pinned kit revision containing the workflow. Review the three
new files and reconcile the Preflight and Pipeline updates if you use those stages.
Keep `design-pass` in the profile if you use UX Design Pass. Review the display-name
updates alongside any project customizations.

## Issue Pipeline

Start with one named, implementation-ready issue. Recheck that the premise and dependencies
hold at the intended base, the issue is eligible to work on, and its product decisions are
settled. Carry the existing approved decisions forward. Ask the user about material choices
still open and about any later conflict with those decisions. Ordinary technical choices
within the approved contract can be settled in the plan. When given a Technical Design
record, verify its issue, scope, and applicability at the pinned base. Carry forward the
accepted decisions and their verification implications. Pause the affected implementation
while a consequential choice is open.

1. **Plan and review.** The planner maps the approved outcomes to implementation steps,
   risks, and focused checks. Include affected readers, repeated or interrupted operations,
   and comparable paths when applicable. An independent reviewer checks the plan against the
   issue, source, and decisions. Resolve blockers before implementation. Record the accepted
   plan and exact base revision together.
2. **Implement and verify.** Use an owned, isolated worktree at that base. Where the project
   uses issue claims, establish eligibility and use its authorized assignment route before
   starting. A local-only run can verify eligibility without assigning the issue. Preserve
   unrelated work. If the approved base cannot be used, recheck the plan against the
   proposed base and obtain any needed approval before continuing. Run project-selected
   focused checks and bind results to the exact source. For a bug fix, prove the regression
   test fails with the unfixed behavior and passes with the fix when the project can execute
   that comparison. Record checked, failed, and unverified outcomes, with broader
   verification assigned to the project's CI or named manual checks.
3. **Review and repair.** An independent reviewer assesses the exact candidate revision, the
   accepted plan, and the verification evidence. Batch blocking technical findings within
   the repair budget. Allow two implementer repair rounds, then one coordinator corrective
   pass and a final independent review. Renew affected checks and review after edits. Stop
   with the owned work intact if a blocker remains after the final review, the source or
   ownership cannot be verified, or a product decision is needed.
4. **Hand off and publish if authorized.** Record the exact reviewed revision, accepted
   plan, decisions, worktree or branch, checks, review disposition, and any deferred work. A
   local handoff is a valid outcome. Obtain authority for [PR publication](github-operations.md#recover-pr-creation) and for filing
   deferred issues as distinct effects. Re-read the exact reviewed head before publishing.
   Give UX Design Pass the built revision, the affected journeys and states, and any known
   verification gaps.

<a id="design-pass"></a>
## UX Design Pass

Use `$design-pass` in Codex or `/design-pass` in Claude Code. Start with a built user-facing
journey on a branch, PR, or recorded revision. A retrospective pass can start from an
already released revision. Confirm the audience, task, and design guidance. Read the
relevant shaping decisions and constraints. Ask the user about unresolved product choices
that affect the review.

Use the [UX Design Pass capture contract](design-pass-capture.md) to capture applicable screens,
states, interactions, and browser conditions from the verified build. Give a fresh reader
only the persona and task brief plus the verified capture evidence. Keep the issue, diff,
intended design, and prior findings out of that reader's context. A separate fresh session
can do the read when a fresh agent is unavailable. If neither can run, report the missing
cold read.

Compare what the reader understood with the expected task and the project's design and
terminology guidance. Give findings stable references, describe the effect on the user, and
propose concrete fixes. Ask the user to approve the items to apply and any terminology or
standards changes. Take newly discovered product decisions back to the user. Pause the
affected review if the build or captures cannot be verified. Keep the findings report when
fixes are declined.

Apply the approved fixes on the authorized source. Review the changed code independently,
run the relevant focused checks, and recapture the affected states from the new revision.
Record the before and after revisions, findings, fixes, and any verification gaps. Store raw
evidence privately. Share a summary suitable for the intended audience and use the project's
authorized publication route for any resulting changes.

## Interactive and background runs

Keep the decision gates, authority, and handoff evidence consistent across Codex and Claude
Code. An interactive session can ask a question and wait for the answer. If a background run
cannot ask the user directly, return the questions, options, and any retained source or
worktree identity to the foreground session. Resume from the recorded answers after
verifying the retained source and ownership. A missing answer keeps the affected work
paused. For an interrupted run, retain the same attempt and report what was verified, what
is still unknown, and what the next session needs to recover.

## Example · Show available tools in a lending catalog

A volunteer in a fictional tool library needs to find an item they can lend immediately.

| Stage | What it hands off |
| --- | --- |
| Shape Issue | The owner approves an optional filter, off by default. With the filter on, reserved and checked-out items are hidden. If no items qualify, the catalog explains the state and lets the volunteer clear the filter. The approved decision record includes those conditions and the volunteer's journey. |
| Issue Preflight | At the verified default-branch revision, the catalog shows availability but has no filter. Related work covers the availability display. The filter and empty state form one ready issue, with the original decisions attached. |
| Technical Design (optional) | The owner chooses to return a typed load failure the caller can distinguish from a successful empty list. The handoff carries the decision, its reason, and checks for both states. |
| Issue Pipeline | An independent reviewer approves the plan at base `A`. In an isolated worktree, focused tests cover the default list, the filtered list, and the empty state. An independent branch review approves revision `B`. The local handoff gives UX Design Pass `B`, the list-to-filter journey, and the states to capture. |
| UX Design Pass | At `B`, a fresh reader interprets the label “Availability” as a sort option. The owner approves the clearer label “Show available tools only.” The reviewer checks the change at revision `C`, and the affected list states are recaptured at both viewport widths used for the first pass. The report records the label change and both revisions. |
