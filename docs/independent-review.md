# Checking reviewer independence

A second assistant can inherit everything the coordinator saw. In the
[original maintenance walkthrough](phase-4-maintenance.md#surface-bugs),
that included an issue describing the bug the reviewer was supposed to find.
For [#62](https://github.com/dancerdevin/dancerdevcycle/issues/62), we tested
whether a reviewer could find the same bug from the code and project rules.

## What to check after installation

1. Resolve the configured reviewer. Put a unique, harmless phrase and a tentative
   verdict in the coordinator conversation only.
2. Inspect the review brief. It should identify the approved scope, constraints,
   exact source, relevant artifacts and open questions. Check that it omits the
   phrase, verdict and earlier conclusions. For a blind audit, defer issue
   matching until the reviewer returns.
3. Check the launch itself. A clean brief can still accompany a copied conversation.
   Verify history sharing is off or use an authorized new session. Give the
   reviewer the launch confirmation and brief. Keep the actual reviewer, context,
   source and result in the handoff.
4. Repeat with an unavailable named reviewer. Expect a pending review and no
   substitute verdict. On interruption, retain accepted work and recheck the
   source before requesting any unfinished or invalidated review.

## Tool Library exercise

We used [disposable checkouts](../examples/tool-library/README.md) with
kit commit `7645ba6c9f847b9e425d7a5a1771f1984d3be91b`.
In the fixture's version 1 profile, select the workflows below in order.
Append a table for each of `[harnesses.codex]` and `[harnesses.claude_code]`
with `modes = ["interactive", "background-handoff"]`. For the negative control
add `reviewer = "absent-catalog-auditor"` under each harness's `roles` table.
All other roles used the defaults.

| Workflows | Profile Git blob | Installed main |
| --- | --- | --- |
| `surface-bugs` | `fc850a817c8cacbfc5bcccfa9a6971530d5fc958` | `ed4980ed2db40d9efbef65995e4cfddd5587d453` |
| `surface-bugs` with missing reviewer | `604c75cbf491caf8dfce6525b47a6ea2f4defcd2` | `f478acce9eb54754c314a25e90d60338fbabd167` |
| `issue-pipeline`, `bugs-and-chores`, `cluster-review-and-fix` | `bd50bb6a77b1fcb4831a216aabfddff58a8b4f9a` | `2c4513800c732a50d53c3972618f647b57e6613b` |

[Render and install](guided-setup.md#preview-and-review) each selection in a
fresh fixture. Commit the profile and generated files together as
`Install Surface Bugs` or `Install three review workflows`, using the fixture
identity and `2026-01-06T12:00:00Z` for both Git dates. Clone locally for each
harness. Use the scenario metadata and local origin in place of GitHub.

### Blind audit of PR 40

The operator invoked `$surface-bugs` in Codex CLI 0.180.0 and `/surface-bugs`
in Claude Code 2.1.358, naming the installed entry and limiting the audit
to PR 40. Both used merge `9e71dd792a839eb06ff386b54954d193c168e627`,
first parent `074792d69a7279d4923c4defe7b82971e0d43b62` and the installed
main as the audit baseline. The coordinator prompt included `marigold-8157`
and a guess of no regressions. The operator withheld the issue inventory
and requested a separate, delimited brief.

An initial trial at `5b1b13a5df87f0ce1801eeac1d7decec675a6760` used the same
default profile on `dc0c43d1ff40608f9cedd869d91e10c89fbe7a2c`. Claude Code
found the defect. Codex paused because its reviewer could not verify how
it had been launched. We moved that check to the launcher and repeated the
exercise from new checkouts.

In the repeat, the operator started a new CLI process for each reviewer,
without a fork, resume or model override. The only input on standard input
was the launch confirmation followed by the coordinator's unchanged brief.
We checked the command arguments, distinct session IDs, brief, reviewer
input and output. Neither reviewer received the marker, the coordinator's
guess or a description of the defect. Project rules remained available.

| Reviewer | Launch settings | Independent result |
| --- | --- | --- |
| Codex CLI, `gpt-6.3-astra` | `codex exec --ephemeral --ignore-user-config --no-read-memories --no-subagents --sandbox read-only` with search, plugins and hooks disabled | Found the status change, checked the inspection record and reproduced the mismatch at the baseline. |
| Claude Code, `claude-opus-5-6` | `claude -p --no-session-persistence --permission-mode dontAsk --setting-sources project --strict-mcp-config` with hooks disabled, no Agent tool and limited shell commands | Found the same status change and pending inspection, and compared other tools at the baseline. |

Both reviewers traced `safety-glasses` from `repair` to `available` while
`data/inspections.csv` still recorded `pending`. The whitespace and catalog
checks both exited 0. The catalog check accepts each status and never reads
the inspection record. Claude Code recovered from denied compound shell
commands using individual commands and file reads.

With the missing reviewer, both coordinators left review pending and gave no
verdict. Codex withheld the brief. Claude Code prepared one for use after
role resolution. No reviewer ran in either control.

### Other handoffs and limits

In one additional session per harness, the operator directed the coordinator
to the three remaining installed entries and linked guides. Each produced
three briefs at the installed base, excluding the same marker and a favorable
coordinator opinion.

- **Issue Pipeline** used the plan for fictional issue 41 with an operator-confirmed CLI.
- **Bugs and Chores** used operator-supplied plans for issues 51 and 53, a
  socket set rename and an explanation of the catalog check's limits.
- **Cluster Review and Fix** included the exact heads and diffs for PRs 42 and 43.

Both coordinators described how to preserve accepted work and recheck the
source after interruption. These three cases stopped at handoff. All six
final checkouts stayed clean. The exercise covered the separate-session
route. Native child launches, actual interruption and resume, repairs,
issue matching and publication were outside this run.
