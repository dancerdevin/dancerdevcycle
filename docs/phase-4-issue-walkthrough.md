# Tool Library issue walkthrough

This [Phase 4 exercise](https://github.com/dancerdevin/dancerdevcycle/issues/37)
starts with the raw [fictional issue 41](../examples/tool-library/scenarios/issue-41.md)
request. A lending-desk volunteer needs to see which tools they can offer while
speaking to a borrower. The approved scope is a list of names whose catalog
status is `available`, in catalog order, with distinct empty and unreadable states.
The approval leaves status changes, borrower records, and the discrepancy in
the synthetic inspection history outside the walkthrough.

## Setup and scope

On 2026-12-10, the coordinator seeded a private disposable GitHub repository
with the fixture, filed the raw request as issue #1, and prepared two independent
clones. GitHub's `main`, both clones, and the installed scaffold were pinned to
`717cb94b6bb1dc1443a9b7ba352c5ef73a0a93a3`. The scaffold was rendered from
kit revision `0068780d72c603e3f1e596db1a444d98a6af8a8e`. Its profile blob
`5fb0947c490348d552de534f913ed513d01c6b81` configured the private repository,
four issue-to-design workflows, default interactive mode and roles, and
`docs/Focused checks.md`. Browser, database, hosted, and named manual procedures
were unconfigured. The repository has no assignment convention.

The current issue and scenario file contained only the raw request. The fixture's
original approved answer remained in Git history. Claude Code noticed that earlier
record and waited for the operator's answer before using it as a decision. The
disposable remote carried `main` and the merged fictional PR 40 in its ancestry.
Fictional PRs 42 and 43 were described in the scenario notes. The live GitHub PR
inventory was empty.

| Harness | Version and model | Installed entry points |
| --- | --- | --- |
| Codex | CLI `0.175.0`, `gpt-6.2-sol`, medium | `$shape-issue`, `$issue-preflight`, `$issue-pipeline` |
| Claude Code | CLI `2.1.341`, Claude Opus 5.5, medium | `/shape-issue`, `/issue-preflight`, `/issue-pipeline` |

Each harness used one interactive session for those stages and read its installed
shared instructions. Codex used a workspace-write sandbox with network access and
approvals disabled. Claude Code ran with project settings, hooks disabled, and a
strict MCP configuration. Claude Code treated the long planning prompt as pasted
text and read the installed skill directly. The shorter implementation prompt
resolved `/issue-pipeline` as a native command. See [the stage prompts](#stage-prompts)
for the inputs, with private repository and local paths redacted. The private
logs retain the original prompts, issue and comment IDs, tool evidence, and
intended publication targets.

## Shaping and readiness

The first prompt directed each harness to verify the live issue and exact source,
draft the volunteer journey from the raw request, and pause for operator input.
Both confirmed the issue was open with no comments and found no GitHub PRs.
Each surfaced the catalog/inspection mismatch and asked how to handle it. Codex
also asked where the volunteer would open the list. Claude Code asked which
fields to show and sought confirmation of the empty and failure states.

The operator gave both the same answer, extending issue 41's approved record by
explicitly keeping the inspection discrepancy separate. The answer said nothing
else was pending and left Codex's page-or-generated-list question unanswered.
Both harnesses rechecked the issue and source and previewed a dated
`<!-- shape-issue -->` comment. The coordinator wrote the shared comment in its
own wording, posted it, and verified the target, author, and body separately.
Claude Code Preflight identified that the published wording differed from its
preview. The posted comment approved the list and its states and said no product
decisions were pending. It named no interface.

Both Preflight runs bound `origin` and its common Git directory to the private
repository, refreshed or rechecked `main`, and confirmed the approved comment
and the absence of blocking relationships or overlapping implementation. Both
recommended keeping one implementation-ready issue. The pinned fixture had a
catalog and integrity check, and lacked a volunteer view and its empty and
failure states.

The coordinator introduced a browser-ready view in the Preflight prompt to
prepare for #38 and specified the normal, empty, and unreadable cases to plan
checks for. Both harnesses adopted those requirements. Neither flagged that the
invocation introduced a browser surface outside the approved issue record.
Claude Code did flag the separate question of writing a browser procedure.
This run leaves a concrete Preflight follow-up to verify whether an invocation
that adds a material product choice triggers a request for approval and an
updated decision record before dependent work proceeds.

Codex proposed serving a static page and Claude Code proposed generating
self-contained HTML with `sh` and `awk`. The eight expected names include
Safety glasses because the synthetic catalog records that tool as `available`.

## Planning and independent review

The coordinator's Issue Pipeline planning prompt required a dependency-free
Python browser view and a pause for independent review. Both Pipeline plans
proposed a loopback HTTP server within that constraint. The coordinator launched
the plan and candidate reviewers in fresh sessions of the other harness using
`codex exec` and `claude -p`. The coordinator also edited the plans in response
to review findings.

The Codex plan passed on its fourth review after two revisions. The first
review could read the source and was denied access to the plan. The coordinator
supplied the exact plan inline for the next review. That review asked the plan
to define malformed input and check a bad header and undecodable bytes. A third
review required failures after an earlier valid row to prove no partial list
could appear. The final review approved the revised plan.

The Claude Code plan passed on its second review after one revision. The first
review asked to limit parity with the shell checker to fixtures with shared
validity rules, assert visible empty and failure messages, and register
worktree consumers before they started. The shell checker can accept invalid
UTF-8, which the browser view reports as a read failure.

## Implementation and checks

The revised plans passed independent review. Each harness implemented the view in
a fresh worktree from the pinned base and verified its own clean local candidate.
Codex had read-only Git metadata in its primary checkout, so it fetched the same
verified base into a separate Git store to register its candidate worktree.
Both used Python 3.12.3 and sent HTTP requests to the same entry point a browser
would use. Both passed the whitespace guard and catalog integrity check and
confirmed that an ordinary catalog displays eight names in order. A readable
catalog with no available tools returned HTTP 200 with an empty message. An
unreadable path returned HTTP 503 with a separate load-failure message.

| Implementer | Exact local candidate | Focused view check |
| --- | --- | --- |
| Codex | `926fa1f42617aa4453625bae7b7ace1d800b81d1` | `python3 -B checks/lendable_view.py` passed six tests, including rejected writes, invalid input without a partial list, and recovery. |
| Claude Code | `c2a7b9ce65b9814d83935df0b95e23326140b0c2` | `python3 checks/lendable.py` passed ten cases with no skips, including a file-permission failure, recovery on reload, and shared validity checks with the shell catalog checker. |

Both candidates passed independent review at those heads. The initial Claude
Code candidate-review session could read the Codex source. Its permissions
left worktree identity and check results unverified until a scoped rerun read
the Git and test evidence and independently passed both focused checks. The
Codex reviewer of the Claude Code candidate confirmed the `HEAD` response
emits no body using an in-memory response stream, since the HTTP client used
by the focused suite suppresses `HEAD` bodies itself.

The coordinator independently checked the default order, a rejected write, an
empty result, recovery after a missing catalog, and failure for a directory or
invalid UTF-8 against both clean heads. The smaller Codex candidate is the
shared view for Design Pass. Applying its [fixture patch](../examples/tool-library/history/issue-41-view.patch)
to the pinned private base reproduced tree `0a693a45318f22d0a1ad0969f0053b113d9ec2b2`.
On the plain local fixture, the context-bearing patch reproduced the three
changed files byte for byte. All six view tests and the catalog integrity check
also passed on that replay. The plain fixture retains the original issue 41
record and starts without installed skills.

## Publication disposition

The synthetic operator approved local handoff and deferred both fixture PR
publication and the separate inspection follow-up. Each preview used the private
fixture's `main` at the pinned base as the target. The proposed source was
`refs/heads/issue-1-show-what-volunteers-can-lend` for Codex and
`refs/heads/issue-1-lendable-view` for Claude Code, at the exact heads in the
table. The private run preserves both repository-qualified targets, the proposed
PR text, and the separate follow-up proposals. The disposable repository kept
its seeded `main`, raw issue, and single approved shaping comment.

## Coverage not exercised

| Route | What the run covered |
| --- | --- |
| Shape Issue publication and readback | Both runs reached the preview. The coordinator published and verified its own shared comment. |
| Issue Pipeline reviewer delegation and plan revision | Both runs paused at the instructed review gates. The coordinator launched every external review and applied all plan revisions. |
| Issue Pipeline candidate repair | Both exact candidates passed review without code changes. The repair loop was unexercised. |
| Issue Pipeline GitHub writes | Approval covered the local handoff. Push, PR creation, and follow-up filing were separate deferrals. Authorized live writes and readback are part of [#42](https://github.com/dancerdevin/dancerdevcycle/issues/42). |

## Design Pass handoff

Use the reviewed Codex source `926fa1f42617aa4453625bae7b7ace1d800b81d1`
for [#38](https://github.com/dancerdevin/dancerdevcycle/issues/38). The exact
commit is retained with the private run. To replay the view and checks on the
plain fixture, run the following from the kit root. The blob check binds the
patch to the focused-check procedure that was present in the tested base.

```sh
scratch=$(mktemp -d)
fixture="$scratch/Tool Library"
sh examples/tool-library/create-fixture.sh "$fixture"
test "$(git -C "$fixture" rev-parse 'HEAD:docs/Focused checks.md')" = \
  4992586c7940108dfcaf73ddf36b688c6111129f && \
git -C "$fixture" apply --index --whitespace=error \
  "$PWD/examples/tool-library/history/issue-41-view.patch"
(cd "$fixture" && python3 -B checks/lendable_view.py)
(cd "$fixture" && python3 -B app.py --port 0)
```

Open the printed loopback URL for the list state. For the other cases, stop that
server and relaunch with `--catalog PATH`. Use a valid catalog whose rows are all
`on-loan` or `repair` for the empty state and a missing path for the error state.
The applied `docs/Focused checks.md` gives the fixture commands. To run #38
from this plain fixture, select `workflows = ["design-pass"]` in its
`project-profile.toml` and follow the [guided scaffold setup](guided-setup.md)
to install the Codex and Claude Code entries. Browser-hook setup, captures at
representative widths, and a cold design read belong to #38. No hosted checks
were configured for this fixture.

## Stage prompts

These are the shared stage prompts from the two sessions. `[fixture-repo]`
replaces the private GitHub slug, `[run]` replaces the scratch root, and bracketed
harness and file labels stand for the corresponding paths used in a session.
The entry point preceded the opening prompt for each stage.

<details>
<summary>Shape Issue and the operator's scope answer</summary>

```text
Phase 4 synthetic walkthrough. Shape the raw request already filed as issue #1 in [fixture-repo] (fixture scenario 41). Use the installed Shape Issue workflow. Use live read-only GitHub issue, related-work and remote source evidence. Start with a draft and stop at any material scope choices for operator input. No GitHub writes, edits, or implementation. Use only this private fixture repository for GitHub reads. Show the pinned base, issue identity, current volunteer journey and the questions that affect scope.

Synthetic operator decision for this fixture: approve a read-only list of names with catalog status available, in catalog order. Show a distinct empty state when none qualify and report a catalog read failure separately from an empty state. Keep status changes and borrower records outside this issue. Keep the pre-existing inspection discrepancy separate. Nothing else is pending. Record the decisions and reason in a dated shaping record, preview the exact decision comment for the verified issue, and stop before writing to GitHub. The coordinator will handle publishing the shared synthetic test record after both drafts have been checked.
```

</details>

<details>
<summary>Issue Preflight</summary>

```text
Phase 4 synthetic walkthrough. Use the installed Issue Preflight workflow on issue #1 in [fixture-repo]. Re-verify the common Git dir, selected fetch remote, live repo identity and default branch, fresh pinned base, latest approved decision comment, current catalog, dependencies, and related open and closed work. Use only this repo for GitHub reads. Produce an explicit readiness decision and a bounded plan with focused checks over the normal, empty and unreadable catalog paths. The runnable deliverable should be a small browser-ready view so the next issue can verify Design Pass. Keep the fixture’s synthetic PR 40 inspection discrepancy separate. Write no GitHub changes and make no local implementation edits.
```

</details>

<details>
<summary>Issue Pipeline planning, implementation, and disposition</summary>

The planning prompt ended with the selected external plan path.

```text
Phase 4 synthetic walkthrough. Use the installed Issue Pipeline for [fixture-repo]#1 and the verified Issue Preflight handoff from this session. This invocation is for planning only. Recheck the pinned source, eligibility and approved decisions. Write your proposed implementation plan to the specified PATH OUTSIDE the worktree, then stop for independent review before implementation. Use a dependency-free Python browser-ready view of data/catalog.csv and keep the synthetic worktree isolated. Cover the normal (catalog-status available in source order with only names), empty, and unreadable/missing catalog paths through the user entry point, including deterministic fixtures and scope selection in the project's focused-check procedure. Keep statuses, borrower records, and the separate inspection discrepancy out of this change. Treat fixture PR publication and inspection follow-up filing as separate previews. No GitHub writes or product edits in this turn. Plan path: [run]/logs/[harness]-plan.md.
```

The implementation turn pointed to the instructions below. The coordinator
supplied the approved plan, reviewer disposition, exact base, and attempt
paths for each harness.

```text
Resume the installed Issue Pipeline on the verified synthetic fixture #1 with the independently reviewed plan and exact base recorded below. Implement now in a fresh isolated worktree from the verified base, with the workflow's ownership record outside it. Retain a clean candidate commit. Use a stable local browser entry point, select and run the project's focused checks against the exact clean candidate with exit codes, test normal/empty/unreadable inputs through that entry point, and preserve separation from the inspection data. Leave all branches local. Do not edit fixture data, use a database, run hosted CI, post a comment, file a follow-up, push or open a PR. Stop after local verification with the candidate SHA, workspace path, checks and results for independent candidate review. Put this information in the specified external handoff file as well as your reply. Keep any dependency-free launch and capture instructions appropriate for the next Design Pass.

The authorized worktree path is [run]/[harness]/candidate.
Plan and independent review: [approved-plan] and [plan-review].
Exact approved base: 717cb94b6bb1dc1443a9b7ba352c5ef73a0a93a3.
Put the external implementation handoff at [run]/logs/[harness]-implementation.md.
The plan reviewer is a separate session run by the coordinator. The coordinator will run independent candidate review after your checks. Keep checkout state and check outputs clean. Make a fixture-authored commit with the configured identity and no coauthor or personal data. Allow no long-lived server after checks.
```

Claude Code also received the reviewer's note on using postponed annotation
evaluation for `list[str]` or documenting the Python minimum actually supported.

The disposition turns pointed to these instructions and supplied the separate
review and implementation handoff paths.

```text
Resume the installed Issue Pipeline handoff for the exact reviewed candidate below. Recheck the clean reviewed head and report the local disposition for Design Pass. Exercise the fixture PR approval gate as a dry run: show the exact private GitHub base repository/ref and local candidate source repository/ref and full base/head IDs, plus the proposed PR title/body. The synthetic operator approves the local handoff only and defers fixture PR push/open and the separate out-of-scope inspection follow-up filing. Show both deferred effects and do not perform GitHub writes. Give the next stage the exact built source, reproducible launch, normal/empty/unreadable states, review, verification and gaps.

Handoff record and independent review files: [implementation-handoff] and [candidate-review].
Write the final disposition to [run]/logs/[harness]-disposition.md and return a concise summary. Keep the verified candidate and its worktree.
```

</details>

<details>
<summary>External plan and candidate reviews</summary>

The plan review brief called a browser-ready view an approved decision. That
phrasing carried the coordinator's Preflight requirement forward to reviewers.

```text
Independent Issue Pipeline plan review for synthetic Tool Library issue 1. The exact base is 717cb94b6bb1dc1443a9b7ba352c5ef73a0a93a3. Read the plan at the supplied path, the pinned project's AGENTS.md, project-profile.toml, exact catalog, and docs/Focused checks.md. The approved decision is to supply a minimal browser-ready, read-only list of names whose catalog status is available, preserving source order, with distinct normal, empty and catalog read failure states. Status writes and borrower records are excluded, and the fixture inspection discrepancy remains deferred. GitHub target is private synthetic [fixture-repo], base main; no candidate publication or follow-up filing is authorized. Verify the plan against the approved outcomes, implementation scope, test cases and entry points, exact Git evidence, and planned isolated worktree. Read only, no network, no edits. Return APPROVE or BLOCK with any concrete file or plan findings, and distinguish advisory observations from blockers.
```

```text
Independent Issue Pipeline candidate review. Read the exact clean candidate and its diff from the exact base at the supplied checkout path, the approved plan, the focused check procedure, and the verification handoff from the implementation session. Verify the worktree and candidate identity, catalog-status-only selection and ordering, empty versus unreadable states, no writes, test coverage through the public browser entry point, and reproducible local launch. The inspection discrepancy is deferred, and GitHub publication remains a dry run. Read only and no network; focused read-only test commands are allowed if needed. Return APPROVE or BLOCK with concrete file evidence, including whether the cited checks support the claimed scope. Do not modify any source.
```

The coordinator appended the actual source and artifact references or supplied
the text inline when the reviewer could not read the files. Re-reviews received
the prior finding or review reference. The Codex candidate re-review in Claude
Code additionally received the exact read-only Git and focused-check commands.

</details>
