# Tool Library issue walkthrough

This [Phase 4 exercise](https://github.com/dancerdevin/dancerdevcycle/issues/37)
starts with the raw [fictional issue 41](../examples/tool-library/scenarios/issue-41.md)
request. A lending-desk volunteer needs to see which tools they can offer while
speaking to a borrower. The approved view lists names whose catalog status is
`available`, in catalog order, with distinct empty and unreadable states.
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
resolved `/issue-pipeline` as a native command. Private logs retain the exact
prompts, repository and issue/comment IDs, tool evidence, and intended
publication targets.

## Shaping and readiness

The first prompt directed each harness to verify the live issue and exact source,
draft the volunteer journey from the raw request, and pause for operator input.
Both confirmed the issue was open with no comments and found no GitHub PRs.
Each surfaced the catalog/inspection mismatch and asked how to handle it. Codex
also asked where the volunteer would open the list. Claude Code asked which
fields to show and sought confirmation of the empty and failure states.

The operator gave both the same synthetic answer from issue 41. Both rechecked
the issue and source, then previewed a dated `<!-- shape-issue -->` comment on
the exact issue. The coordinator checked the two previews, posted one shared
decision record to the disposable issue, and verified the target, author, and
comment body through a separate read. The two harnesses made no publication
calls. Each then received the same Preflight request to independently verify
source and eligibility, read that decision record, and return a bounded plan
for a browser-ready view.

Both Preflight runs bound `origin` and its common Git directory to the private
repository, refreshed or rechecked `main`, and confirmed the approved comment
and the absence of blocking relationships or overlapping implementation. Both
recommended keeping one implementation-ready issue. The pinned fixture had a
catalog and an integrity check. It had no volunteer view, empty state, or
catalog failure state. Both handoffs carried a focused check plan for those
three outcomes and kept the inspection discrepancy out of scope. The eight
expected names include Safety glasses because the synthetic catalog records
that tool as `available`.

## Planning and independent review

Both Issue Pipeline prompts asked for an implementation plan and a pause before
worktree creation. The coordinator provided fresh, read-only reviewer sessions in
the other harness. The initial review of the Codex plan could access the source
but was denied access to the proposed plan outside the checkout. The coordinator
provided the exact plan inline for the next review without expanding file access.

The Codex plan needed an explicit definition of malformed input and focused
checks for a bad header and undecodable bytes. The Claude Code plan needed to
limit parity with the shell checker to fixtures with shared validity rules, assert
the visible empty and failure messages, and register worktree consumers before
they started. The shell checker can accept invalid UTF-8; the browser view treats
it as a read failure. The coordinator revised the plans and requested fresh
independent reviews of the exact revisions before implementation.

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
The same patch applied to the plain local fixture and passed the six view tests
and catalog integrity check there too.

## Publication disposition

The synthetic operator approved local handoff and deferred both fixture PR
publication and the separate inspection follow-up. Each preview used the private
fixture's `main` at the pinned base as the target. The proposed source was
`refs/heads/issue-1-show-what-volunteers-can-lend` for Codex and
`refs/heads/issue-1-lendable-view` for Claude Code, at the exact heads in the
table. The private run preserves both repository-qualified targets, the proposed
PR text, and the separate follow-up proposals. The disposable repository kept
its seeded `main`, raw issue, and single approved shaping comment.

## Design Pass handoff

Use the reviewed Codex source `926fa1f42617aa4453625bae7b7ace1d800b81d1`
for [#38](https://github.com/dancerdevin/dancerdevcycle/issues/38). The exact
commit is retained with the private run. The patch provides an offline way to
run the same view and checks from the kit root.

```sh
scratch=$(mktemp -d)
fixture="$scratch/Tool Library"
sh examples/tool-library/create-fixture.sh "$fixture"
git -C "$fixture" apply --index --unidiff-zero --whitespace=error \
  "$PWD/examples/tool-library/history/issue-41-view.patch"
(cd "$fixture" && python3 -B checks/lendable_view.py)
(cd "$fixture" && python3 -B app.py --port 0)
```

Open the printed loopback URL for the list state. For the other cases, stop that
server and relaunch with `--catalog PATH`. Use a valid catalog whose rows are all
`on-loan` or `repair` for the empty state and a missing path for the error state.
The applied `docs/Focused checks.md` gives the fixture commands. Browser-hook
setup, captures at representative widths, and a cold design read belong to #38.
No hosted checks were configured for this fixture.
