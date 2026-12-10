# Disposable Tool Library fixture

Create a local Git checkout of a fictional lending catalog to try the
[Shape Issue pilot](../../docs/template-layout.md) in a clean project. The
fixture needs Git 2.29 or newer, a shell, and standard utilities. Setup uses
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
and verification evidence.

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

Use the [pilot rendering steps](../../docs/template-layout.md#render-and-review-the-pilot)
with the generated checkout's `project-profile.toml`. Review the rendered
Codex and Claude Code entries from that checkout and follow their relative
links to the shared instructions. Use [fictional issue 41](scenarios/issue-41.md)
for its approved shaping handoff and the [scenario table](scenarios/README.md)
for open, overlapping, and merged PR inputs. These records stand in for GitHub
metadata during local review. Live harness and GitHub exercises are covered by
[Phase 4](https://github.com/dancerdevin/dancerdevcycle/issues/5).

## Extend the fixture for Phase 4

The fixture runs without a database. A database exercise can add a versioned
setup and cleanup procedure under the fixture's `docs/`, declare it as
`hooks.database`, and name the checks that use its synthetic data in
`docs/Focused checks.md`. Keep the catalog smoke check independent of that
procedure. Follow the [database isolation contract](../../docs/verification.md#isolate-optional-database-resources).

A browser exercise can add a small, local catalog view using `data/catalog.csv`.
Add a setup and capture procedure under `docs/`, point `hooks.browser` to it,
and enable `design-pass` in the profile used for that exercise. Follow the
[Design Pass capture contract](../../docs/design-pass-capture.md).
