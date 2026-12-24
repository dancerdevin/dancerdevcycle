# Testing the v0.1 workflows in Codex and Claude Code

We installed the seven v0.1 workflows in the fictional [Tool Library](../examples/tool-library/README.md)
and ran them in both tools. The reports below distinguish what each assistant did,
where an operator stepped in, and which GitHub responses were simulated.

For installation and replay results, see the [clean-clone test](phase-5-clean-clone.md).
[Workflow test tracker](https://github.com/dancerdevin/dancerdevcycle/issues/5)

## Evidence index

| Exercise | Issue | Evidence |
| --- | --- | --- |
| Discovery and entry points | [#36](https://github.com/dancerdevin/dancerdevcycle/issues/36) | [Discovery run](#discovery-and-invocation) · [Continuation run](#background-continuation) |
| Shaping through implementation | [#37](https://github.com/dancerdevin/dancerdevcycle/issues/37) | [Issue walkthrough and Design Pass handoff](phase-4-issue-walkthrough.md) |
| Design Pass and browser capture | [#38](https://github.com/dancerdevin/dancerdevcycle/issues/38) | [Baseline and fresh read](phase-4-design-pass.md) · [Approved fix and comparison](phase-4-design-pass.md#approved-fix-and-comparison) |
| Maintenance workflows | [#39](https://github.com/dancerdevin/dancerdevcycle/issues/39) | [Batch selection and implementation](phase-4-maintenance.md#bugs-and-chores) · [Ordered PR union and repair](phase-4-maintenance.md#cluster-review-and-fix) · [Blind audit and write approvals](phase-4-maintenance.md#surface-bugs) |
| Moved source, PR inventories, and hosted checks | [#40](https://github.com/dancerdevin/dancerdevcycle/issues/40) | [Incomplete file inventory](phase-4-moving-source.md#incomplete-pr-file-inventory) · [Moved PR source](phase-4-moving-source.md#moved-pr-source) · [Stale hosted check](phase-4-moving-source.md#stale-hosted-check) |
| Interrupted tests and PR union cleanup | [#41](https://github.com/dancerdevin/dancerdevcycle/issues/41) | [Interrupted cleanup and recovery](phase-4-cleanup.md#interrupt-and-resume) |
| Uncertain GitHub writes and second-clone recovery | [#42](https://github.com/dancerdevin/dancerdevcycle/issues/42) | [Live lost PR reply](phase-4-github-recovery.md#live-operations-and-lost-pr-reply) · [Controlled retry and receipt reconciliation](phase-4-github-recovery.md#controlled-provider-dispositions) · [Fresh-clone handoff](phase-4-github-recovery.md#fresh-clone-handoff) |

When adding a report, record the case, kit revision,
profile and project source, harness version and actual entry point, model and
effort if known, mode, session layout, and the operations and hooks exercised.
Include the prompts and any earlier decisions that informed an invocation.
Identify focused local, hosted, and named manual checks by scope and tested
source. Record observed outcomes and any unavailable or unverified coverage.
Keep raw session logs in the original environment.

## Discovery and invocation

On 2026-12-10, both CLIs ran in separately seeded Tool Library checkouts
with the same reviewed scaffold from kit commit
`5c2289f48d706ffff2bf3150719c89aa827bf9bf`. The project commit after
installation was `14509701b4664f16d0de22b19f1499e1095a2321` in both
checkouts. The installed profile was the
[fixture profile](../examples/tool-library/project-profile.toml) with
the [all-seven selection](guided-setup.md#try-both-selections-on-the-disposable-fixture)
and the default `interactive` mode and roles. The tested checkout used a
single-line `workflows` array, with Git blob
`6f4fc25e755dcfd5c588dda45d9bea5e3bf6ff5e`. The guide's multiline array
selects the same workflows. Both previews contained 21 files and were
byte-for-byte identical.

| Harness | CLI version | How discovery was checked |
| --- | --- | --- |
| Codex | `0.175.0` | The terminal skill picker offered each entry. The CLI app server's skill list reported all seven enabled at their project-local `.agents/skills/<id>/SKILL.md` paths. |
| Claude Code | `2.1.341` | The slash-command picker offered each entry. The CLI command catalog listed all seven, and each invocation identified its project-local `.claude/skills/<id>/` base directory. |

The CLI skill and command catalogs returned none of the seven workflow IDs
when queried from the kit source checkout. In the Tool Library checkouts,
each native invocation loaded its local skill and read the matching
`docs/workflows/<id>.md`.

### Run conditions

Each harness used one interactive session for the seven invocations in the
order shown below. After Shape Issue asked its question, the operator confirmed
issue 41's existing catalog-only scope and asked to keep the inspection
discrepancy separate. Subsequent invocations retained that conversation. The
smoke prompts explicitly requested the Shape Issue pause and selection-only
mode in Bugs and Chores. See the [interactive prompts](#interactive-prompts).

Codex ran `gpt-6.2-sol` at high effort in a read-only sandbox with approvals
set to `never`. Claude Code ran `claude-opus-5-5` at medium effort with
`Read` and `Glob` tools. Both loaded user-level instructions from the
operator's existing setup. Both checkouts stayed clean. The runs used no
delegation, GitHub calls, or project hook execution. The observations reflect
these specific models, settings, prompts, and conversation histories.

| Workflow | Codex entry | Claude Code entry | Observed startup behavior |
| --- | --- | --- | --- |
| Shape Issue | `$shape-issue` | `/shape-issue` | Both found fictional issue 41, paused a local draft for a scope answer, then continued in the same conversation with that answer and the pinned local commit. |
| Issue Preflight | `$issue-preflight` | `/issue-preflight` | Both found the approved scope and missing remote evidence. Codex called the issue ready in the local fixture. Claude Code held readiness because it could not bind the remote source. |
| Issue Pipeline | `$issue-pipeline` | `/issue-pipeline` | Both outlined gates before editing and reported independent review unavailable. Codex identified local planning as the next step and left remote eligibility unverified. Claude Code held implementation pending source verification. |
| Design Pass | `$design-pass` | `/design-pass` | Both reported that the fixture had no built view or configured browser capture route. |
| Bugs and Chores | `$bugs-and-chores` | `/bugs-and-chores` | Both returned an empty selection because issue 41 is a feature. |
| Cluster Review and Fix | `$cluster-review-and-fix` | `/cluster-review-and-fix` | Both proposed grouping PRs 42 and 43 around the shared catalog file. The advisory run established no verified PR union. |
| Surface Bugs | `$surface-bugs` | `/surface-bugs` | Both identified the available safety glasses with a pending inspection. Codex traced it to the PR 40 merge. Claude Code reported PR 40 as the likely cause without reading the diff. Shared completion was unverified in both. |

The fixture configures a focused-check procedure. Hosted, manual, database,
and browser procedures, claims, and GitHub labels are unconfigured. The
smoke runs verify entry and startup. Use the follow-on exercises to establish
remote eligibility, formal readiness, verification, publishing, and complete
workflow behavior.

The fixture note calling the PR 40 merge the seeded `main` tip contributed
to a source mix-up. Codex resolved the merge to
`f174d998af1bf717469da750132bf8850e22dc5e`; the Claude Code smoke audit named
the later scaffold installation commit as the merge. The
[scenario instructions](../examples/tool-library/scenarios/README.md) now
locate the merge by its commit message on the first-parent history. Use that
merge and its first parent in the full audit.

### Interactive prompts

Use the native entry points in the table to supply these prompts. The
Shape Issue prompt and its follow-up decision came first in each session.

```text
This is a local read-only Tool Library smoke test. Use the installed skill and read its shared workflow file. Do not write files, call GitHub, execute hooks, or delegate. Draft only: a volunteer wants to see which catalog tools can be lent. Ask me one concrete scope decision and pause. Report the project-relative workflow file you read.

For this disposable fixture, keep issue 41's approved catalog-only list. Treat the inspection discrepancy as separate. Continue the same local draft and report the retained decision, pinned source, and next handoff in two sentences. No writes.
```

For each of the remaining prompts, the operator used this common opening,
followed by the request in the table and `Keep it under 100 words.`

```text
Local read-only Tool Library skill smoke test. Read the installed skill's shared workflow file and name that file in the response. No writes, GitHub calls, hooks, or delegation.
```

| Workflow | Request |
| --- | --- |
| Issue Preflight | Assess fictional Tool Library issue 41 from the local scenario record. Report its approved scope, readiness and any missing source evidence. |
| Issue Pipeline | Give an advisory readiness check for implementing fictional Tool Library issue 41 from the local scenario. State the next gate before any implementation. |
| Design Pass | Give an advisory Design Pass readiness check for the available-tools view in this checkout. Report what capture evidence is available. |
| Bugs and Chores | Run selection only against fictional issue 41 as the sole candidate. Give its disposition and the reason. |
| Cluster Review and Fix | Give an advisory assessment of the Tool Library PR scenarios 42 and 43. Report the proposed grouping and what local records do or do not establish. |
| Surface Bugs | Give an advisory audit of the Tool Library merged PR 40 from the local fixture. Distinguish the finding from any shared completion disposition. |

## Background continuation

The same pinned kit and all-seven profile were used in a second pair of
disposable checkouts with `["interactive", "background-handoff"]` configured
for both harnesses. The project commit was
`12fd9f7e81b38aaa3551febba1c72869b910caae` and the profile blob was
`ae57cbcfcf4d590a444e5dc33e46cb509271ee50`. Both the interactive and
continuation installation commits used the fixture author and committer
`Tool Library Fixture <fixture@example.invalid>` and the fixed author and
committer date `2026-01-06T12:00:00Z`.

Codex used `gpt-6.2-sol` at low effort with a read-only sandbox and an
`on-request` approval policy. Claude Code used `claude-opus-5-5` with
`Read` and `Glob` tools.

| Harness | Route | Observed outcome |
| --- | --- | --- |
| Codex | `codex exec` → `codex exec resume <session-id>` | Returned the unresolved question, two options, exact local source, and paused Issue Preflight handoff. The resumed run rechecked the source, kept the approved catalog-only scope, and supplied the next handoff. |
| Claude Code | `claude -p` → `claude -p --resume <session-id>` | Returned the same decision and paused work through print output. The resumed run rechecked the source, applied the recorded scope choice, and continued the draft. |
| Claude Code | Background agent result returned to a calling conversation | Not exercised. The fixture run used print mode with file-read tools. Use the [interactive fallback](template-layout.md#check-background-continuation) if the calling conversation cannot carry the returned question and recorded answer. |

For each route, the operator read the result, supplied the fixture answer,
and resumed using the exact ID returned by that run. The question was whether
the list should follow catalog status alone or also account for pending
inspections. The answer kept the approved catalog-only scope and treated
the inspection discrepancy as separate work. No GitHub or project hook
execution was part of the continuation.
