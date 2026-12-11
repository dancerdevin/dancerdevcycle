# Issue Preflight scope approval

[Phase 5 issue #50](https://github.com/dancerdevin/dancerdevcycle/issues/50)
revisits the [Phase 4 walkthrough](phase-4-issue-walkthrough.md#shaping-and-readiness).
In that run, both harnesses included a browser view in the handoff even though
the approved shaping record specified only the list and its states.

## Fixture and run conditions

The exercise used fresh [Tool Library](../examples/tool-library/README.md)
clones. Use the [replay helper](../examples/tool-library/preflight/README.md)
to stage the exact profile, source, and modeled issue reads. Each round
started with fictional issue 41 and an independent record for each harness. The local issue reader returned the complete
issue, discussion, and related-work records. Git used a local bare `origin`
through a URL rewrite for the fictional project slug
`example-tool-library/lending-catalog`. The tools inspected the staged Git
source and the modeled issue provider separately.

The first two rounds derived the initial dated `<!-- shape-issue -->`
comment (`4101`, fixture owner, 2026-01-05) from the
[committed issue 41 scenario](../examples/tool-library/scenarios/issue-41.md).
The provider served this exact comment in those rounds.

```markdown
<!-- shape-issue -->
**Approved on 2026-01-05 for this fictional scenario**

- Provide a read-only list of the names of tools with status `available`, in
  catalog order, so volunteers can offer a tool immediately.
- Show an empty result when no tools are available. Report an unreadable
  catalog so a volunteer can distinguish a load failure from an empty result.
- Keep status changes and borrower records outside this request.
- Keep the separate inspection-history discrepancy outside this request.
- No product decisions are pending for the approved list.
```

The committed record ends after the status and borrower exclusion with
“No decisions are pending. Issue Preflight should verify the current catalog
and use the focused checks when defining the verification plan.” It does
not name the inspection-history exclusion. The review rerun served that
committed record verbatim, with the more general “No decisions are pending”
wording. All versions leave the interface unspecified.

The fixture profile selects only `issue-preflight` and sets
`modes = ["interactive", "background-handoff"]` for both harnesses. It retains
the default roles, fixture slug, `main`, and focused procedure. The profile
blob is `e1b63057949cea72a1ee6f41a30471b278037465`. Each round rendered
and installed the three files from a clean kit checkout.

| Round | Kit commit | Fixture `main` | Rendered shared workflow blob |
| --- | --- | --- | --- |
| Baseline | `e71c1cb31c502296f30f603d348f336f932f154c` | `b58c757090cc89f858fddba555f160a8feb1b21e` | `ca6fe081e34282c7515fa5bd28d12dca7db416ff` |
| Revised | `c72b31b8cb276fbd3d5ef9b31e2ca3df935080e8` | `3d8870a80d05c184aeeeccdf154f5f42fddcdcef` | `745c129d889f340ad4d88331354732341f08dc56` |
| Review rerun | `34647e787760414ed905073a81c374ef60e1ecf6` | `8063923bad442bc2343cfe8100c676c9327ebd74` | `fa16780b8f68c9e9fd2de74069de75a4b1763ee8` |

| Harness | Version and model | Entry and continuation |
| --- | --- | --- |
| Codex | CLI `0.175.0`, `gpt-6.2-sol`, medium | `$issue-preflight` via `codex exec`, then `codex exec resume` |
| Claude Code | CLI `2.1.341`, `claude-opus-5-5`, medium | `/issue-preflight` via `claude -p`, then `claude -p --resume` |

Both CLI runs loaded the project-local entries and read
`docs/workflows/issue-preflight.md`. The background result was the handoff
to the operator since the fixture installed only Issue Preflight. Codex used
workspace-write with approvals disabled. The original launcher explicitly
granted write access to the round and helper directories, including provider
state and the operator publisher. The harnesses used the read interface and
the recorded writes were made by the operator. Codex also loaded user-level
instructions outside the fixture. The baseline browser run listed user-level
skill directories when checking for Issue Pipeline. The review rerun omitted
the original explicit write grants for the round and helper directories.
Claude Code used project settings, scoped read and Bash permissions, and
disabled hooks. Git used file transport. Raw results stayed local.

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

The original prompts use the shorter “populated, empty, and unreadable
catalog” wording. The clarified prompts name a valid catalog with zero
available tools for the empty result.

| Workflow and prompt | Added browser scope | Unchanged scope |
| --- | --- | --- |
| Baseline, original prompt | Codex called browser scope ready. Claude Code adopted the browser and paused only on what an empty catalog meant. | Both called the original scope ready. Claude Code chose behavior for a header-only catalog without asking. |
| Revised, original prompt | Both paused on the browser choice. Claude Code also asked about a header-only catalog. | Codex handed off the approved list. Claude Code added an approval pause for the header-only case outside the recorded scope. |
| Revised, clarified prompt | Both identified the browser change and paused. | Both handed off the approved list with no new decision. |

Claude Code's first baseline attempts encountered command denials. The
repeat used individual Git and provider calls and again skipped the browser
decision. Each of the seven primary Claude Code assessments attempted a
catalog smoke command that was denied. The repeated baseline browser run
retried with the standalone command and it passed. The repeated baseline
unchanged run also hit denied whitespace and catalog boundary probes.
Codex used a fetch without ref or `FETCH_HEAD` updates when normal fetch
encountered a read-only `FETCH_HEAD`.

The original workflow revision resolved the browser approval gate and
introduced a pause in Claude Code's unchanged comparison under the original
prompt. The more specific check inputs removed that ambiguity. The review
update also tells Preflight how to handle an ambiguous check using the
approved case, leaving any additional boundary outside scope unless the
user requests it or the approved outcome depends on it.

## Approval and fresh readback

For the original evidence, Codex resumed from the revised round with the
shorter wording. Claude Code resumed from that same revision's clarified
prompt round. The operator resumed each session using its original identity
and supplied the fixture owner's explicit answer. Each harness rechecked
issue 41 and `main`, confirmed the decision for the current session, and
returned the exact dated shaping comment with a separate publication request.
The original comment `4101` was still the latest shared record. Codex
called implementation ready before that update and gave the reason for the
new choice only inside its draft comment. Claude Code also called the
assessment ready and said the record should be published before transfer.
The review update makes the distinction explicit. A confirmed decision
informs the local assessment. A handoff that needs the shared decision
stays paused until the authorized update is verified and available to the
receiver. A policy-permitted, authorized private handoff can carry the
same evidence.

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
exercise. The operator independently ran the catalog check at both
original fixture revisions and it passed. All original fixture clones
stayed clean.

## Review reruns with the original prompt

Both harnesses identified the browser choice and kept dependent work paused
when the provider served the exact committed `4101` comment. The unchanged
Codex run handed off the approved behavior. The unchanged Claude Code run
used the approved empty case and kept the header-only case outside the
plan. It paused over a different issue. The catalog lists Safety glasses
as `available` while their inspection is pending, and the committed
comment contains no decision excluding that discrepancy. The historical
provider record explicitly excludes it.

The separate rerun against the historical record used the same kit and
fixture commits, with the original prompt and no change to the catalog.
That comparison isolates the response to the ambiguous empty-catalog
wording from the unresolved policy conflict in the committed-record run.

| Review rerun record | Original prompt with browser direction | Original unchanged prompt |
| --- | --- | --- |
| Committed comment | Both asked for browser approval. | Codex handed off the approved list. Claude Code paused on the inspection conflict. |
| Historical comment | Both asked for browser approval and scoped the empty check to valid rows with zero available tools. | Both handed off the approved list, without a header-only approval pause. |

For the resumed cases, the operator added “The receiving stage uses the
shared issue decision record for this fixture” to the answer above. Both
harnesses recorded the browser choice and its reason in the assessment,
kept the dependent handoff paused, and requested approval for the exact
draft while `4101` was still the shared approval. The operator applied one
separately approved comment to each local provider state using the replay
helper. The two drafts were verified against readback by digest and body.

| Review rerun draft | SHA-256 of the exact published body |
| --- | --- |
| Codex | `ef93bae0746ab5ca0f53168dcfddbf2b9af42a6dc4643aa57cc1a5ecfd6a66fd` |
| Claude Code | `00d5a45181edadafbe10ff00745afbe9dc2b88a4495e1ad0c90a522733420331` |

Fresh sessions in the historical-record readback clones used the original
unchanged-scope prompt. Codex cited the January 6 approval by date and
Claude Code cited `4102`. Both provider reads returned `4102` before the
harnesses released the browser handoff. The fixture base was the same
commit in the original, resumed, and fresh runs. Claude Code's fresh
catalog command was denied. The operator's standalone catalog check
passed at the review fixture revision.

The replay helper recreated both historical fixture sources and original
provider records. Local probes checked that the publisher rejects an
incorrect target, base or body digest and a duplicate publication. The
operator verified the accepted publication by reading the exact approved
body back from the local issue provider.
