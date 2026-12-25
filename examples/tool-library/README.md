# Disposable Tool Library fixture

Create a local Git checkout of a fictional lending catalog to try the
[Shape Issue pilot](../../docs/template-layout.md) in a clean project. The
fixture needs Git 2.32 or newer, a shell, and standard utilities. Setup uses
local sample data and creates no Git remote. The profile's
`example-tool-library/lending-catalog` slug is fictional and is suitable for
previewing the scaffold.

## Create or reset a checkout

From the kit root, use a destination that does not exist. This example keeps
spaces in both the checkout directory and the profile's focused procedure path.

```sh
scratch=$(mktemp -d)
fixture="$scratch/Tool Library"
sh examples/tool-library/create-fixture.sh "$fixture"
```

The script leaves a clean `main` checkout and the local scenario branches.
To start over, repeat these commands with a new scratch directory. The script
refuses an existing destination, so an earlier checkout can keep its changes
and verification evidence. If setup fails after creating the directory, the
script reports the path to the partial checkout.

## Check the fixture and preview the pilot

```sh
git -C "$fixture" status --short
git -C "$fixture" branch --list
(cd "$fixture" && sh checks/catalog.sh data/catalog.csv)
```

Expect a clean status, `main` plus three `fixture/pr-*` branches, and
`Catalog check passed`. The profile declares `AGENTS.md` and
`docs/Focused checks.md` in the fixture checkout. The focused procedure
explains how to select and run checks for a specific Git revision.

Use the [guided setup fixture walkthrough](../../docs/guided-setup.md#try-both-selections-on-the-disposable-fixture)
with the generated checkout's `project-profile.toml`. Review the rendered
Codex and Claude Code entries from that checkout and follow their relative
links to the shared instructions. To preview a named coordinator and a mode
list, append the [harness settings example](../../docs/project-profile.md#example-harness-settings)
to the profile in a second scratch checkout and render again.

Try the [scaffold upgrade walkthrough](../../docs/scaffold-upgrades.md#try-an-overlapping-edit-in-tool-library)
to recover a baseline from a fresh clone and review overlapping kit and project edits.

Use [fictional issue 41](scenarios/issue-41.md)
for its approved shaping handoff and the [scenario table](scenarios/README.md)
for open, overlapping, and merged PR inputs. These records stand in for GitHub
metadata during local review. See the [workflow test results](../../docs/phase-4-verification.md) for
which steps used the installed skills and which contacted GitHub.

## Expected merged-change audit finding

For a blind exercise, give the reviewer the generated fixture checkout.

PR 40 changes the safety glasses from `repair` to `available`. The inspection
record is still pending at both the pre-merge base and the merge result.
The change breaks the rule in the project guidance and could lead a volunteer
to lend the glasses before inspection. The catalog check accepts both status
values because it checks file integrity.

## Try focused verification

The [focused evidence exercise](../../docs/focused-evidence.md) adds a
blank-name regression and 64 passing controls in a disposable checkout.
It covers literal paths, an isolated comparison, ordered PRs and a
conflict. The extra check and CSV stay outside the default fixture.

## Try hosted verification

The [hosted rerun exercise](../../docs/hosted-reruns.md) compares the
reported jobs with those selected on resume after a verified publication.

## Recover after an upgrade

The [scratch loss exercise](../../docs/scratch-recovery.md) replays the
same interrupted batch from the owner's private record and from an
approved summary in a fresh clone. It includes an optional bounded
history example and checks for changes to installed skills.

## Try database cleanup and browser capture

The fixture runs without a database by default. The
[optional SQLite lending exercise](database/README.md) adds a focused check
for the ordered PR union and a database setup and cleanup procedure. The
catalog smoke check is independent of this hook. Use the
[cleanup replay tools](cleanup/README.md) to rerun the local SQLite and
worktree interruption cases with a registered consumer.

The [UX Design Pass browser exercise](../../docs/phase-4-design-pass.md#reproduce-the-browser-exercise)
adds the optional local catalog view, browser setup, and capture procedure to
a scratch checkout. Follow the [UX Design Pass capture contract](../../docs/design-pass-capture.md).
