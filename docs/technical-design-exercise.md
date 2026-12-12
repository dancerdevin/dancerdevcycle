# Tool Library Technical Design exercise

[Issue #58](https://github.com/dancerdevin/dancerdevcycle/issues/58) exercised the
[Technical Design workflow](issue-to-design.md#technical-design) in disposable Tool
Library checkouts. Codex CLI 0.175.0 used `gpt-6.2-sol` at medium effort. Claude Code
2.1.341 used `claude-opus-5-5` at medium effort.

## Fixture and prompts

Use the [local Preflight fixture](../examples/tool-library/preflight/README.md#prepare-a-round)
with a kit revision containing Technical Design. In the seed checkout, keep both
harnesses' configured modes and set `workflows = ["issue-preflight", "technical-design",
"issue-pipeline"]`. Preview the updated profile, review and install the files, commit
them, and update the disposable bare origin from that seed. Use a fresh clone per
harness with the same fictional URL rewrite to the local origin. Read issue 41 through
that harness's local provider. The observed project base was
`1af9dead3b125d1d17cdacabc69a7566f9697a6a`. The original run used the Technical Design
files from PR head `ba2065f641f92663a7a9aa673a3c94cf32fa583f` and earlier wording in the
Preflight and Pipeline files.

- **Standalone.** Ask where to put a reusable availability rule, what its signature
  would look like, and how it would handle a real catalog row and a read failure.
  Leave the error contract for the user to decide.
- **Issue handoff.** Assess [fictional issue 41](../examples/tool-library/scenarios/issue-41.md)
  with Preflight. Pass the result to Technical Design and confirm a read-only
  terminal command with a callable catalog reader. Ask it to keep the choice of how
  the reader distinguishes empty success from read failure open. Give the provisional
  record to Pipeline for an advisory assessment.
- **Continuation.** Resume Technical Design with the fixture owner's choice of a
  tagged success or read failure at the reader boundary. Specify exit zero with empty
  stdout for a successful empty result. Specify a nonzero exit, a diagnostic on
  stderr, and empty stdout for read failure. Give the settled record to a fresh
  advisory Pipeline session.

Use the installed entries for each stage, including `$technical-design` in Codex
and `/technical-design` in Claude Code. For the headless continuation use
`background-handoff` and resume the original session after the operator supplies
the answer. Keep the Pipeline exercise at the proposed-plan stage.

## Observed results

| Case | Result |
| --- | --- |
| Discovery and standalone | Codex listed the skill as enabled and repository-scoped. Claude Code listed it as a skill and slash command. Both loaded the installed instructions, sketched a reusable interface, traced a row and a failure, and asked the user to choose the error contract. |
| Open issue decision | Both Preflight assessments handed off the issue for Technical Design. Both Technical Design runs kept the reader contract open. Both Pipeline assessments paused the work that depended on it. |
| Confirmed issue decision | Both resumed design sessions recorded the tagged result and its rationale. Both Pipeline assessments carried the confirmed contract into proposed plans with reader and command checks for populated, valid-empty, and unreadable catalogs. |

Claude Code also surfaced malformed-input policy and the existing inspection-data
discrepancy. The fixture owner confirmed the approved status-only scope and deferred
malformed-input policy. Some Claude Code turns inspected local ref files after
command permissions blocked Git operations. The final advisory assessment fetched
the local origin and verified the clean base. No independent plan review,
implementation, browser capture, hosted checks, or live GitHub operations ran.

## Pause rules after review

The review follow-up rendered Technical Design by itself in fresh Tool Library
checkouts and ran both native entries. In one checkout the profile named an
undefined coordinator for each harness. Both stopped before discussing the design.
In the other, the profile allowed only `interactive` and the headless session had
no continuation route. Both reported the missing user decision and kept their
proposals provisional. Neither exercise edited the checkout during the run.
