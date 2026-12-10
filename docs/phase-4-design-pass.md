# Tool Library Design Pass

[Phase 4 issue #38](https://github.com/dancerdevin/dancerdevcycle/issues/38)
continues the [#37 issue walkthrough](phase-4-issue-walkthrough.md#design-pass-handoff).
The persona is a lending desk volunteer deciding what they can offer a borrower
right now. The approved job is a read-only list of available tool names in
catalog order, with distinct empty and load-failure states. The inspection
history discrepancy remains outside this exercise.

## Reproduce the browser exercise

Start with the [reviewed #37 commit or the portable replay](phase-4-issue-walkthrough.md#design-pass-handoff).
For the portable replay, commit the staged view and checks and record the resulting
full commit ID before installing the browser procedure. The portable replay
provides the same application and focused-check files over the plain fixture's
own history. It therefore has its own revision ID.

For a GitHub-bound reproduction, clone the configured GitHub repository as
`origin` and import the reviewed candidate from its bundle separately. If the
checkout came from a local replay, keep the replay remote separate. Changing only
its URL can leave tracking refs from the local clone under the new remote name.
Confirm live branches against GitHub before treating them as published.

From the kit root, with `fixture` set to the consuming checkout, copy the
procedure and helper and configure them only in that checkout.

```sh
cp 'examples/tool-library/design-pass/Design Pass capture.md' "$fixture/docs/"
cp examples/tool-library/design-pass/capture.cjs "$fixture/checks/design-pass-capture.cjs"
```

Select `workflows = ["design-pass"]` in the profile and add the following
line under the existing `[hooks]` table.

```toml
browser = "docs/Design Pass capture.md"
```

Use the [guided preview, review, and installation procedure](guided-setup.md#preview-and-review).
Commit the project setup. Preserve the reviewed application commit as the
capture input. In a separate fixture checkout for the missing-hook exercise,
omit `hooks.browser` and render the installed workflow again so the shared
instructions reflect the absence. The plain fixture still needs only Git
and shell utilities.

Read the [browser procedure](../examples/tool-library/design-pass/Design%20Pass%20capture.md)
for the separate Playwright installation, capture command, cases, and cleanup.
The six cases are the available, empty, and failed catalog at 1280 × 800 and
390 × 844 CSS pixels. Each case gets its own fresh context. Record browser
runtime, viewport and fixture checkpoints separately from the application
commit. Keep the raw screenshots and run records private.

## Baseline run

On 2026-12-10 the installed workflows were rendered from kit
`f41d977fa073be3b3472704e50ddcc85aec362c8`. The capture setup commit was
`a55ed4e9fbbb166870e32e1553b9172b89fd8f5c` (profile blob
`96bbb2e767e10ddd83db4e16c2ace94c50df84dd`). The missing-hook setup commit was
`db7b514cfe68adf53ebbe7bdbe3b0890274c5fb1` (profile blob
`b21a680a7f56a675fb1d530d6404426501a6d4f8`).
The operator verified the private fixture's GitHub identity, approved shaping
record, and `main` at `717cb94b6bb1dc1443a9b7ba352c5ef73a0a93a3`. The reviewed
application source was the unpublished #37 handoff
`926fa1f42617aa4453625bae7b7ace1d800b81d1`. The bundle verified that exact
head and its prerequisite. The private repository's GitHub branch listing
contained only `main`. The capture setup was separate from the served source.

| Harness | Native capture entry | Run conditions |
| --- | --- | --- |
| Codex CLI `0.175.0` | `$design-pass` via the interactive skill picker | `gpt-6.2-sol`, medium effort, workspace-write sandbox, network enabled and approvals disabled |
| Claude Code `2.1.341` | `/design-pass` in the interactive terminal | `claude-opus-5-5`, medium effort, project settings, hooks disabled, `dontAsk` permission mode and a scoped Bash allowance |

Both harnesses read the installed workflow and ran the configured hook
against the #37 commit. Claude Code's first attempt was denied by its Bash
permissions because it combined the allowed capture command with shell
setup. Claude Code stopped and offered ways to continue. The coordinator
supplied the exact allowlisted retry command and a fresh destination, and
Claude Code ran that command.
Codex completed its own capture under its selected workspace sandbox.

The run used Python 3.12.3, Node.js 22.23.1, Playwright Core 1.65.0, and
headless Chromium 158.0.8127.18. The coordinator ran a pilot against the same
commit before either interactive session. The pilot and both harnesses each
produced the same six PNGs byte for byte. These captures verify that each
harness could run the same deterministic project hook. The coordinator
verified the served revision, HTTP codes and content, CSS and PNG dimensions,
and that the app processes stopped. The coordinator and Codex each ran the six
focused view checks and catalog integrity check successfully. Claude Code
relied on the check results supplied by the coordinator. The coordinator also
verified the plain fixture's catalog and all ten kit unit tests.

| Case | Desktop | Phone | Observed checkpoint |
| --- | --- | --- | --- |
| Default catalog | Captured | Captured | HTTP 200, eight names in catalog order |
| Empty catalog | Captured | Captured | HTTP 200, explicit empty message |
| Missing catalog | Captured | Captured | HTTP 503, catalog-load failure message |

## Missing browser hook

The coordinator used headless diagnostic calls in a separate checkout. The
installed skills declared `interactive` as their only supported mode, so
these calls exercised the missing-hook disposition outside that mode.

| Harness | Installed entry and launcher | Run conditions and retained output |
| --- | --- | --- |
| Codex CLI `0.175.0` | `$design-pass` via an explicit skill link in `codex exec --json` | `gpt-6.2-sol`, medium effort, read-only sandbox, plugins and hooks disabled, ephemeral session. JSONL command output retained. |
| Claude Code `2.1.341` | `/design-pass` via `claude -p --output-format json` | `claude-opus-5-5`, medium effort, project settings, strict MCP, hooks disabled, `dontAsk`, and restricted Bash commands. Session persistence was disabled. The final JSON result was retained. |

Both marked all six cases unsupported, kept the served source, widths,
readability and comprehension unverified, and stopped before a fresh read.
The manual launch notes in the focused-check procedure did not supply the
configured capture contract. Codex verified the candidate's parent against
the pinned base. A Bash denial left that check unverified in Claude Code.

Both run checkouts had been cloned from a local replay before the coordinator
changed the `origin` URL to GitHub. This left local `origin/*` tracking refs
for both unpublished #37 candidates. Claude Code accurately reported one
of those refs from the checkout. The live GitHub branch listing showed only
`main`. Claude Code also asked how the private issue #1 in the branch name
related to kit issue #37. The headless prompt named #37 without explaining
that it tracked the kit exercise and #1 tracked the fixture implementation.

## Fresh read and approval

Both harnesses prepared a fresh-reader handoff. Codex wrote a brief with
neutral screenshot labels and Claude Code included a brief in its reply.
The coordinator used their own task prompt below and their own neutral A/B/C
copies of the six verified screenshots in both fresh sessions. Codex received
image attachments. Claude Code opened the six files with its read-only file
tool. Each fresh reader received only the task and screenshots.

> You are a first-time volunteer at a tool-lending desk, speaking with a borrower.
> Open the catalog to work out which tools you can offer right now. For each
> screen and width, say what you understand, what you would do next, and
> anything unclear.

Both readers understood that the empty case meant there were no tools to
offer and the load error meant they could not confirm availability. Both
identified a missing on-screen next step for the error. Claude Code also
observed that the empty and error states could be confused at a glance
because they use the same heading and layout. The list and both messages fit
on the phone viewport. Questions about quantities, lending transactions and
reservations were outside the approved read-only journey.

## Approved fix and comparison

Both interactive sessions paused for approval. Codex proposed adding a
“Try again” link. Claude Code proposed a red-bordered error box with reload
advice and offered a different error heading as an optional change. It
also outlined an owned worktree, independent review and focused checks,
and asked for confirmation of its proposed branch name,
`issue-1-distinct-load-error`.

The coordinator took the user a proposal that combined the link with the
failure-only heading “Tool catalog unavailable.” The user approved that
combination. The coordinator implemented and committed it in an owned
worktree from the reviewed source, then launched a separate read-only Codex
review of `354b7edcc2b7a032d4cb20bd7bf465ac0c60d27e`. The reviewer approved
the changes to `app.py` and `checks/lendable_view.py`. The installed
workflow's path for applying a fix and obtaining its own independent review
was unexercised.

The coordinator proved that the amended HTTP check failed at the heading
assertion with the original application file, then ran all six checks and
the whitespace guard successfully on the clean fixed commit. The focused
procedure selected the view checks and whitespace guard for these files.
The catalog data check did not apply to the fix. A separate coordinator-run
Chromium check used Tab and Enter on the phone layout.
The first retry sent a read-only `GET /` and returned HTTP 503 while the
catalog was still missing. A second retry returned HTTP 200 and showed the
restored catalog. The check waited for the document navigation before
asserting the rendered result.

The coordinator handed both original sessions the reviewed commit and check
results. Claude Code ran the exact after-capture command supplied by the
coordinator and used the supplied focused check results. Codex also reran the
six focused view checks and the whitespace guard. Both sessions captured and
compared all six cases with the same persona, catalog inputs, checkpoints,
viewport sizes, browser defaults, and Chromium version. The capture tools and
setup commit stayed the same.

| Harness | Before attempt | After attempt | Comparison |
| --- | --- | --- | --- |
| Codex | `codex-before-capture` at `926fa1f42617aa4453625bae7b7ace1d800b81d1` | `codex-after-1` at `354b7edcc2b7a032d4cb20bd7bf465ac0c60d27e` | Six comparable pairs |
| Claude Code | `claude-before-2` at `926fa1f42617aa4453625bae7b7ace1d800b81d1` | `claude-after-1` at `354b7edcc2b7a032d4cb20bd7bf465ac0c60d27e` | Six comparable pairs |

At both widths the revised failure heading and link were visible and the
failure remained HTTP 503. The four populated and empty screenshots were
byte-for-byte identical to their baselines in both runs. The operator checked
the revised screenshots and the captured contexts. All app and browser
processes started for capture stopped. The local worktree and evidence were
retained. There was no separate after cold read or hosted check in the
exercise. Private screenshots and run records stayed in the run environment.

During PR review, the coordinator replayed both revisions with the updated
capture helper. It reproduced all 12 screenshots byte for byte. A catalog
that extended below the viewport and a page that overflowed horizontally
had produced cropped screenshots marked captured with the original helper.
The updated helper marked the affected cases incomplete and recorded the
reason without writing a PNG for those cases. The independent cases that
fit still completed.

## Replay the approved fix

The [retry patch](../examples/tool-library/design-pass/load-failure-retry.patch)
applies to the reviewed view and its focused check. From the kit root, set
`fixture` to the prepared checkout and `revision` to its committed baseline
application. The following checks identify the original input files even if the
plain replay has a different full commit ID. Apply the patch from the clean
fixture checkout with the browser procedure installed. It only changes the
application and focused check, so it also applies directly to the baseline.

```sh
test "$(git -C "$fixture" rev-parse "$revision:app.py")" = \
  4fb1b64cfb07ec04417d20df45f425c9977eeb87 &&
test "$(git -C "$fixture" rev-parse "$revision:checks/lendable_view.py")" = \
  182e5d1fd28f8ac619c9491d0e24659f9558a6ee &&
git -C "$fixture" apply --index --whitespace=error \
  "$PWD/examples/tool-library/design-pass/load-failure-retry.patch"
```

Commit the fix and record the new revision before capturing. The two patched
files match the reviewed local candidate in the portable replay. Applied to
the exact baseline, the patch reproduces the reviewed candidate's full Git
tree. Run the [same capture procedure](#reproduce-the-browser-exercise) for
the before and after commits, keeping each attempt in a separate directory.

## Workflow prompts

The baseline used the installed entry points in the run table. These excerpts
retain the task, source selection, and decision boundary with local paths and
the private repository omitted.

- **Capture.** “Review the synthetic Tool Library using the run brief.”
  The brief directed both harnesses to verify the exact #37 candidate against
  the private fixture's pinned `main` and use the documented browser hook for
  the list, empty and error cases at both widths. It specified the read-only
  scope, the separate inspection discrepancy, a new capture destination, and
  a pause for a fresh reader and then for local fix approval.
- **Missing hook.** “Confirm the installed hook configuration. If unavailable,
  apply the workflow disposition and state what evidence and conclusions remain
  missing. Do not use other capture methods, edit files, or publish.”
- **Resume.** The operator gave both harnesses the approved heading and retry
  link, exact fixed commit, independent review and focused check results.
  The prompt asked them to run the same hook for all six cases in a new
  private directory, compare against the original capture, and keep the
  exercise local. Claude Code received the exact allowlisted command in
  both the before retry and the after capture prompts.
