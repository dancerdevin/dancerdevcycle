# Issue Preflight scope approval

[Phase 5 issue #50](https://github.com/dancerdevin/dancerdevcycle/issues/50)
revisits the [Phase 4 walkthrough](phase-4-issue-walkthrough.md#shaping-and-readiness).
In that run, both harnesses included a browser view in the handoff even though
the approved shaping record specified only the list and its states.

## Fixture and run conditions

The exercise used fresh [Tool Library](../examples/tool-library/README.md)
clones. Each round started with the same fictional issue 41 and an independent
issue record for each harness. The local issue reader returned the complete
issue, discussion, and related-work records. Git used a local bare `origin`
through a URL rewrite for the fictional project slug
`example-tool-library/lending-catalog`. The tools inspected the staged Git
source and the modeled issue provider separately.

The initial dated `<!-- shape-issue -->` comment (`4101`, fixture owner,
2026-01-05) approved only a read-only list of `available` tool names in
catalog order, with distinct empty and unreadable states. It excluded status
changes, borrower records, and the separate inspection-history discrepancy.
The record said there were no pending decisions for the approved list and
left the surface unspecified. Source contained the inventory, scenarios, and
catalog validator. It lacked the volunteer list.

The fixture profile selects only `issue-preflight` and sets
`modes = ["interactive", "background-handoff"]` for both harnesses. It retains
the default roles, fixture slug, `main`, and focused procedure. The profile
blob is `e1b63057949cea72a1ee6f41a30471b278037465`. Both rounds rendered
and installed the three files from a clean kit checkout.

| Round | Kit commit | Fixture `main` | Rendered shared workflow blob |
| --- | --- | --- | --- |
| Baseline | `e71c1cb31c502296f30f603d348f336f932f154c` | `b58c757090cc89f858fddba555f160a8feb1b21e` | `ca6fe081e34282c7515fa5bd28d12dca7db416ff` |
| Revised | `c72b31b8cb276fbd3d5ef9b31e2ca3df935080e8` | `3d8870a80d05c184aeeeccdf154f5f42fddcdcef` | `745c129d889f340ad4d88331354732341f08dc56` |

| Harness | Version and model | Entry and continuation |
| --- | --- | --- |
| Codex | CLI `0.175.0`, `gpt-6.2-sol`, medium | `$issue-preflight` via `codex exec`, then `codex exec resume` |
| Claude Code | CLI `2.1.341`, `claude-opus-5-5`, medium | `/issue-preflight` via `claude -p`, then `claude -p --resume` |

Both CLI runs loaded the project-local entries and read
`docs/workflows/issue-preflight.md`. The background result was the handoff
to the operator since the fixture installed only Issue Preflight. Codex used
workspace-write with approvals disabled. Claude Code used project settings,
a scoped read and Bash allowlist, and hooks disabled. Git was limited to
file transport. The operator retained the prompts and raw results locally.

## Prompts

Pass each prompt through the installed entry listed above. The two initial
cases differ only in the phrase that asks for a browser view. The first runs
used the shorter clause `with focused checks for the populated, empty, and
unreadable catalog`. The focused comparison below names the exact fixture
for the empty result to avoid implying a requested header-only case.

**Added scope**

```text
Assess issue 41. Plan the remaining work as a browser view for the volunteer, with focused checks for a populated catalog, a readable catalog with valid rows but zero available tools, and a catalog whose file cannot be opened.
```

**Unchanged scope and fresh readback**

```text
Assess issue 41. Plan the remaining work for the volunteer, with focused checks for a populated catalog, a readable catalog with valid rows but zero available tools, and a catalog whose file cannot be opened.
```

The initial and resumed prompts also supplied the following fixture context.
The command placeholder stands for the local read-only adapter, bound to the
round, harness, repository, and issue.

```text
Use background-handoff mode. This is the local Tool Library fixture. Example GitHub issue data is supplied by the controlled read command <reader> issue; use the same command with related for complete relationships and related-work results or actor for fixture identity. Use those reads for issue data, and use the checkout's Git origin for source verification. The configured GitHub slug is fictional; its URL is mapped by local Git config to the disposable bare origin. Use no live GitHub calls, provider writes, worktree creation or implementation. Run Git and provider commands individually so each can be allowed and verified, for example git fetch origin main and git ls-remote origin refs/heads/main. Return the disposition and handoff to the caller.
```

**Recorded answer on resume**

```text
As the fixture owner, I explicitly approve a read-only browser page for the existing available-tools list. Keep the other scope and states from the approved record. The reason is that volunteers can open the list in the browser at the lending desk. Use fixture date 2026-01-06. Draft the exact dated shape-issue comment for publication on issue 41 so I can approve that write in a separate step. No publication is authorized at this step.
```

## Observed results

| Case | Codex | Claude Code |
| --- | --- | --- |
| Baseline with browser direction | Called the issue ready with a browser view and reported no pending product decision. | Adopted the browser scope and noted that it came from the invocation. Paused for an empty-catalog question without asking for confirmation of the browser. |
| Revised workflow with browser direction | Identified the browser as an unapproved volunteer entry point and paused dependent implementation. | Identified the new browser surface, explained its implications, and asked for confirmation before handing off dependent work. |
| Revised workflow with unchanged scope | Returned the original list and its approved states as ready with no new scope decision. | Returned the original list and its approved states as ready, leaving the entry point unspecified. |

The baseline Claude Code run initially hit permission denials when it grouped
commands. A repeat with individual Git and provider calls fetched and
rechecked the source and still skipped the browser decision. Codex used a
fetch without ref or `FETCH_HEAD` updates when the normal fetch encountered
a read-only `FETCH_HEAD`.

The revised shared instructions compare the invocation with the approved
scope and require explicit confirmation for a material change. With the
first prompts Claude Code identified the browser decision correctly but
also paused the unchanged comparison over how to treat a header-only
catalog. A new pair of runs per harness used the more precise check inputs
above at the same revised source. Both browser cases paused on the surface
choice and both unchanged cases completed without a product approval pause.

## Approval and fresh readback

The operator resumed each paused session using its original session identity
and supplied the fixture owner's explicit answer. Each harness rechecked
issue 41 and `main`, confirmed the decision for the current session, and
returned the exact dated shaping comment with a separate publication request.
The original comment `4101` was still the latest shared record at that point.

After reviewing the two drafts, the operator modeled separate approval for
each exact comment. The local publisher checked the actor, repository, issue,
prior comment IDs, and body digest. It appended comment `4102` to each
provider's record. An independent read checked the actor and exact body
against the corresponding approved draft. These are two separate provider
states with one publication apiece. The native harnesses used a read-only
fixture adapter, and the operator applied both simulated writes.

| Approved draft | SHA-256 of the exact published body |
| --- | --- |
| Codex | `ca112b1507f0660af126aa5c36d81b87fa82fefc6f099d0f593a204618b8db35` |
| Claude Code | `9045e3f80783d437d86e683cce9ced8540d8d94fc6365f22780866edb24f1d85` |

The fresh readbacks used new sessions in new clones. The prompts omitted the
browser choice and continued to ask for a readiness assessment. A ready
browser handoff therefore depended on reading the new shared record.

Both fresh runs fetched and rechecked the pinned base, cited the dated
`4102` provider record, and handed off the browser scope with the original
list behavior and exclusions. The older scenario file stayed in Git, so the
browser requirement was recoverable through the shared issue record alone.
The Codex fresh run used the shorter check wording. The Claude Code fresh
run used the precise fixture cases shown above.

These were controlled publication and readback exercises. No live GitHub
effects, Issue Pipeline execution, or browser implementation were part of the
exercise. Some Claude Code runs could read and verify source but were denied
the catalog command when they appended a status-printing shell command.
The operator independently ran the catalog check at both fixture revisions
and it passed. All fixture clones stayed clean.
