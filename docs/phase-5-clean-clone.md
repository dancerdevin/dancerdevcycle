# v0.1 clean-clone verification

[Issue #51](https://github.com/dancerdevin/dancerdevcycle/issues/51) was exercised
on 2026-12-10 from a fresh clone of the public kit at
`e71c1cb31c502296f30f603d348f336f932f154c`. The Tool Library project and the replay
inputs came from that clone and its public history. GitHub reported a public
repository with an MIT license. The tracked kit, README, guided setup, and
examples were reviewed for missing inputs, broken local links, and references
that would require the source project or earlier private run artifacts.

## Setup from a clean clone

Use Git 2.32 or newer and standard shell utilities for the fixture and Python
3.11 or newer for the scaffold preview. This run used Linux under WSL, Git
2.43.0, and Python 3.12.3. Start with the [Tool Library setup](../examples/tool-library/README.md)
and follow the [guided setup](guided-setup.md#try-both-selections-on-the-disposable-fixture).

| Check | Observed result |
| --- | --- |
| `sh examples/tool-library/create-fixture.sh "$project"` | Created a clean `main` and the three `fixture/pr-*` branches. The project path contained a space. |
| `python3 tools/preview_scaffold.py --project "$project" --profile "$profile" --output "$preview"` | Rendered three files for Shape Issue and 21 for all seven workflows. The two all-seven previews matched under `git diff --no-index`. The eight optional settings reported as unconfigured matched the guide. |
| Review and adopt the all-seven scaffold | The two native entries for each workflow link to the shared instructions. This run used a single-line `workflows` array (profile blob `6f4fc25e755dcfd5c588dda45d9bea5e3bf6ff5e`). The guide’s multiline array produced blob `dae162afaeda1e9e49959279c13280170e219dab` and identical generated files. This run’s adoption commit, including its own commit metadata, was `2517652cffc5abe5617963c680f60ae5a1b129fc`. |
| Codex CLI `0.175.0`, `codex app-server` → `skills/list` | The saved kit catalog had zero matches for the seven workflow names. The installed checkout had seven enabled `repo`-scoped matches at `.agents/skills/<id>/SKILL.md`. The probe used the existing user configuration without overrides. Both catalogs also included user and system skills with other names. |
| Claude Code `2.1.341`, native startup command catalog | The saved `skills` and `slash_commands` fields from `claude --print --output-format stream-json --verbose` had seven matches each in the installed checkout and zero matches each in the kit checkout. The probe used project settings, an empty tool list, and no session persistence. |
| `sh checks/catalog.sh data/catalog.csv` from the fixture | Passed before and after adoption. |
| `python3 -B -m unittest discover -s tests -v` from the kit | All 10 scaffold tests passed. |

The review follow-up reran both catalog probes and saved the readbacks for both
checkouts. The [workflow test index](phase-4-verification.md) records workflow
invocations and their results.

## Public replay results

| Exercise | Commands or named steps | Observed result |
| --- | --- | --- |
| [Issue walkthrough handoff](phase-4-issue-walkthrough.md#design-pass-handoff) and [browser replay](phase-4-design-pass.md#reproduce-the-browser-exercise) | Apply `issue-41-view.patch` to the plain fixture and run `python3 -B checks/lendable_view.py`. Install the browser hook and apply the [retry patch](phase-4-design-pass.md#replay-the-approved-fix). Run the same checks and `node checks/design-pass-capture.cjs` at both recorded revisions. | All six focused checks passed at each revision. All 12 captures completed for the available, empty, and load-error states at 1280 × 800 and 390 × 844. This run’s portable app baseline was `38fd1a21442db0bfcd0330b26a3e5a5b10347f7d` and its retry revision was `ebfafda123a2fe7d4e2c9f82f267d738c74cce00`. These IDs incorporate this run’s local commit metadata. |
| [Maintenance Git inputs](phase-4-maintenance.md#recreate-the-git-inputs) | Render the maintenance profile with the historical kit revision, create the active PR 46 and injected PR 42 commits, and compose the original and repaired ordered unions. Run the whitespace, catalog, and loan status checks. | Reproduced the pinned maintenance base `56dfacfce7ae5c6d356091617496a286210b149c`, PR 46, and the injected PR 42 head. The loan check caught the bad `repair` status. Both the original and restored unions matched tree `a4fb2afbfea4cb7dace0036ec92db25aed4c9d6b` and passed the focused checks. The PR 40 history still showed available safety glasses with a pending inspection. |
| [Moved source and hosted-check inputs](phase-4-moving-source.md#recreate-the-inputs) | Rebuild the pinned profile, PR 42's two heads, and both ordered integration trees. Use `git merge-tree --write-tree` and `git commit-tree` for the two modeled check runs, then read them back from a disposable bare origin. | Matched the documented pins, both union trees, and check commits `815424dd6c949ab204f6877015e69a883b1fd4d5` and `08836a8ed40545f545861837f7096530dfcb19cd` with their ordered parents. Both unions passed the whitespace and catalog checks. The clarified follow-up also reproduced base `bcf1dfe555fcc122ce9449f2bccac96d3b5c0c58` and its union tree. |
| [SQLite and interrupted cleanup](../examples/tool-library/cleanup/README.md) | Run `prepare.py`, `union.py compose`, and the guard, catalog, setup, and check actions in `focused.py`. Use `interrupt.py interrupt`, status and cleanup reads, then `interrupt.py release`. Also run [historical preparation](phase-4-cleanup.md#recreate-the-inputs) and compose and check that union. | The SQLite loan check passed. Cleanup removed the original database and preserved the worktree while a reader held its lease. After release, both worktree registration and path read back absent. Historical mode reproduced base `b5a96dbac2c44ec5ebf743d8baec5941b719a9d8` and union `cc642af79f4779dafd9cada03b3793a4b5a6e207`. |
| [Controlled GitHub recovery](../examples/tool-library/recovery/README.md#recreate-the-controlled-inputs) | Run `prepare.py` in `controls`, `audit`, and `handoff` modes from the rebuilt maintenance base. Use `control.py` to observe and retry the modeled cases, then run `read-audit.py` from both fresh-clone cases. | Recreated commits `06cc5368c0896bae68871386d939fb61a1e76406` and `448656b1268af93bc425ac12badb120e86f18bf3`. The authorized retry produced one finding. A repeat and the authority, source, ambiguous, and pending-label cases refused dispatch. Both audit records were readable and the audit remained pending at the label. |
| [Scaffold provenance and overlap](scaffold-upgrades.md#try-an-overlapping-edit-in-tool-library) | Recover the recorded baseline in a fresh clone, reconcile the opening sentence, defer the handoff edit, and preview from a shallow candidate clone that lacks the baseline. | The recovered baseline matched the original preview. The partial upgrade kept the local terminology and original provenance. The shallow clone exercised the documented two-way comparison. |

The browser replay used Node.js `22.23.1`, npm `10.9.8`, and Playwright Core
`1.65.0` in a loopback-capable runtime. The initial run used an existing browser
cache. The review follow-up pointed `PLAYWRIGHT_BROWSERS_PATH` at an empty
scratch directory, ran `playwright install chromium --only-shell` via the
installed Playwright CLI, and downloaded Chromium Headless Shell
`158.0.8127.18` and FFmpeg. All 12 captures passed again using that cache. The
SQLite and controlled recovery examples used Python’s standard library and
POSIX file locks. The SQLite version was `3.45.1`. The hosted-check Git
reconstruction additionally requires Git 2.38 or newer.

The optional [live GitHub recovery reader](../examples/tool-library/recovery/README.md#read-the-live-fixture)
was deferred because it needs an authorized disposable private GitHub repository
and recorded operation inputs. The private walkthrough commits and original
harness transcripts were outside this replay. Hosted-provider operations and
model-driven workflow behavior are covered only to the extent recorded in the
[workflow test results](phase-4-verification.md#evidence-index).
