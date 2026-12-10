# Phase 4 verification

Phase 4 uses the synthetic [Tool Library](../examples/tool-library/README.md) to
exercise the installed workflow skills in Codex and Claude Code.
[Phase 4 tracker](https://github.com/dancerdevin/dancerdevcycle/issues/5)

## Evidence index

Link each exercise's evidence here as it lands. Record the case, kit revision,
profile and project source, harness version and actual entry point, mode, and
the operations and hooks exercised. Identify focused local, hosted, and named
manual checks by scope and tested source. Include observed outcomes and any
unavailable or unverified coverage. Keep raw session logs in the original
environment.

| Exercise | Issue | Evidence |
| --- | --- | --- |
| Discovery and entry points | [#36](https://github.com/dancerdevin/dancerdevcycle/issues/36) | [Discovery run](#discovery-and-invocation) · [Continuation run](#background-continuation) |
| Shaping through implementation | [#37](https://github.com/dancerdevin/dancerdevcycle/issues/37) | Pending |
| Design Pass and browser capture | [#38](https://github.com/dancerdevin/dancerdevcycle/issues/38) | Pending |
| Maintenance workflows | [#39](https://github.com/dancerdevin/dancerdevcycle/issues/39) | Pending |
| Moved source, PR inventories, and hosted checks | [#40](https://github.com/dancerdevin/dancerdevcycle/issues/40) | Pending |
| Interrupted tests and PR union cleanup | [#41](https://github.com/dancerdevin/dancerdevcycle/issues/41) | Pending |
| Uncertain GitHub writes and second-clone recovery | [#42](https://github.com/dancerdevin/dancerdevcycle/issues/42) | Pending |

## Discovery and invocation

On 2026-12-10, both CLIs ran in separately seeded Tool Library checkouts
with the same reviewed scaffold from kit commit
`5c2289f48d706ffff2bf3150719c89aa827bf9bf`. The project commit after
installation was `14509701b4664f16d0de22b19f1499e1095a2321` in both
checkouts. The installed profile was the
[fixture profile](../examples/tool-library/project-profile.toml) with
the [all-seven selection](guided-setup.md#try-both-selections-on-the-disposable-fixture)
and the default `interactive` mode and roles. Its Git blob was
`6f4fc25e755dcfd5c588dda45d9bea5e3bf6ff5e`. Both previews contained 21
files and were byte-for-byte identical.

| Harness | CLI version | How discovery was checked |
| --- | --- | --- |
| Codex | `0.175.0` | The terminal skill picker offered each entry. The CLI app server's skill list reported all seven enabled at their project-local `.agents/skills/<id>/SKILL.md` paths. |
| Claude Code | `2.1.341` | The slash-command picker offered each entry. The CLI command catalog listed all seven, and each invocation identified its project-local `.claude/skills/<id>/` base directory. |

The CLI skill and command catalogs returned none of the seven workflow IDs
when queried from the kit source checkout. In the Tool Library checkouts,
each native invocation loaded its local skill and read the matching
`docs/workflows/<id>.md`. The table records the behavior observed after that
read. Each prompt was local or advisory and used only synthetic fixture
records. Codex ran with a read-only sandbox. Claude Code had file-read and
glob tools. Both checkouts stayed clean. The runs used no delegation,
GitHub calls, or project hook execution.

| Workflow | Codex entry | Claude Code entry | Observed startup behavior |
| --- | --- | --- | --- |
| Shape Issue | `$shape-issue` | `/shape-issue` | Both found fictional issue 41, paused a local draft for a scope answer, then continued in the same conversation with that answer and the pinned local commit. |
| Issue Preflight | `$issue-preflight` | `/issue-preflight` | Both found the approved scope and missing remote evidence. Codex called the issue ready in the local fixture. Claude Code held readiness because it could not bind the remote source. |
| Issue Pipeline | `$issue-pipeline` | `/issue-pipeline` | Both outlined gates before editing. Codex identified local planning as the next step and left remote eligibility unverified. Claude Code also reported that the restricted run lacked an independent reviewer. |
| Design Pass | `$design-pass` | `/design-pass` | Both reported that the fixture had no built view or configured browser capture route. |
| Bugs and Chores | `$bugs-and-chores` | `/bugs-and-chores` | Both returned an empty selection because issue 41 is a feature. |
| Cluster Review and Fix | `$cluster-review-and-fix` | `/cluster-review-and-fix` | Both proposed grouping PRs 42 and 43 around the shared catalog file. The advisory run established no verified PR union. |
| Surface Bugs | `$surface-bugs` | `/surface-bugs` | Both identified the available safety glasses with a pending inspection. Codex traced it to the PR 40 merge. Claude Code reported PR 40 as the likely cause without reading the diff. Shared completion was unverified in both. |

The fixture configures a focused-check procedure. Hosted, manual, database,
and browser procedures, claims, and GitHub labels are unconfigured. The
smoke runs verify entry and startup. Use the follow-on exercises to establish
remote eligibility, formal readiness, verification, publishing, and complete
workflow behavior.

For the maintenance exercise, distinguish the seeded PR 40 merge from the
current project head after scaffold installation. The Claude Code smoke
audit attributed the inspection finding to PR 40 from local file contents
and fixture notes, and named the install commit as the merge. In both
checkouts, the historical merge was
`f174d998af1bf717469da750132bf8850e22dc5e` (`Merge fictional PR 40` on
the first-parent history). Use that merge and its first parent in the full
audit.

## Background continuation

The same pinned kit and all-seven profile were used in a second pair of
disposable checkouts with `["interactive", "background-handoff"]` configured
for both harnesses. The project commit was
`12fd9f7e81b38aaa3551febba1c72869b910caae` and the profile blob was
`ae57cbcfcf4d590a444e5dc33e46cb509271ee50`.

| Harness | Tested route | Observed outcome |
| --- | --- | --- |
| Codex | `codex exec` → `codex exec resume <session-id>` | Returned the unresolved question, two options, exact local source, and paused Issue Preflight handoff. The resumed run rechecked the source, kept the approved catalog-only scope, and supplied the next handoff. |
| Claude Code | `claude -p` → `claude -p --resume <session-id>` | Returned the same decision and paused work through print output. The resumed run rechecked the source, applied the recorded scope choice, and continued the draft. |

For each route, the operator read the result, supplied the fixture answer,
and resumed using the exact ID returned by that run. The question was whether
the list should follow catalog status alone or also account for pending
inspections. The answer kept the approved catalog-only scope and treated
the inspection discrepancy as separate work. No GitHub or project hook
execution was part of the continuation.

The run covers one configured CLI route per harness. Use the
[interactive fallback](template-layout.md#check-background-continuation)
for a launcher that cannot return the question or carry the recorded answer
into a continuation.
