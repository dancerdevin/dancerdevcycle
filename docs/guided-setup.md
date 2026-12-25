# Guided project setup

## Pin the kit

For new projects, use [v0.2](releases/v0.2.md) once the tag is available.
From a fresh clone of the kit, resolve the tag to the exact commit you
will preview and record in the project.

```sh
git switch --detach refs/tags/v0.2 &&
  git rev-parse --verify HEAD &&
  git status --porcelain
```

Expect the commit ID and no status entries. If the tag is unavailable,
you can preview the [tested revision](v0.2-support.md#clean-installation-and-upgrade-checks)
by its full commit ID. Keep the actual ID you used. An existing project
should [reproduce its approved baseline](scaffold-upgrades.md#reproduce-the-baseline-from-a-fresh-clone)
before reviewing an upgrade. The preview helper warns when its source or
the templates differ from the checked-out revision.

## Choose workflows and prepare the profile

1. Start with the [Tool Library profile](../examples/tool-library/project-profile.toml)
   and edit it for your project. Use the [version 1 profile reference](project-profile.md)
   to choose the workflows and provide the repository slug and base branch. Any
   nonempty selection of the eight workflows is supported. Each gets a Codex entry,
   a Claude Code entry, and one shared instruction file. If a later workflow is absent,
   the selected workflow hands its evidence back to the user.
2. Point `guidance` and `hooks` at files owned by the project. Keep the chosen
   profile and the referenced instructions in project Git. Resolve named roles in
   each harness and use `background-handoff` only after checking the configured
   [continuation route](template-layout.md#check-background-continuation).
3. Choose whether the project uses GitHub assignments for claims and which
   existing labels the selected workflows can use. Check the profile's repository
   slug and base against the project checkout and GitHub before using the workflows.
   Verify configured labels before relying on them. The disposable fixture uses
   a fictional slug and has no remote.

Omit capabilities the project does not supply. The preview lists unconfigured hooks
and GitHub label mappings used by selected workflows. It validates declared guidance
and hook paths, including paths with spaces, and warns when a reference is untracked.
References to `.git` metadata are invalid. The helper performs no GitHub calls,
harness invocations, or hook execution. For example, UX Design Pass can be selected without a
browser procedure, and will report unavailable capture when run. Missing required
verification stays unverified. A missing database hook is normal for a project
without a test database. See the [optional capability rules](project-profile.md#project-owned-hooks-and-optional-capabilities).

## Preview and review

Run from the root of the pinned kit checkout with Git and Python 3.11 or newer.
Set `project` to the root of the consuming Git checkout and `profile` to the TOML
file you prepared. The output path must be a new directory whose parent already
exists, outside the project checkout.

```sh
scratch=$(mktemp -d)
preview="$scratch/preview"
python3 tools/preview_scaffold.py --project "$project" --profile "$profile" --output "$preview"
```

Invalid profile values, unknown keys, and unresolved references stop rendering.
Existing destinations and obstructing parent paths are reported as conflicts while
the preview is written separately. Exit status `3` means the preview is available
and has conflicts to reconcile. If an I/O error interrupts creation, use a fresh
output directory for the next attempt.

The preview mirrors the consuming checkout's paths.

| File | Path |
| --- | --- |
| Shared instructions | `docs/workflows/<id>.md` |
| Codex skill | `.agents/skills/<id>/SKILL.md` |
| Claude Code skill | `.claude/skills/<id>/SKILL.md` |

Compare each proposed file with the corresponding project file using ordinary Git.
For example, compare a new shared file with `/dev/null`, or use the existing file's
path as the first argument when reviewing a project edit. `git diff --no-index`
returns status 1 when it finds differences.

```sh
path=docs/workflows/shape-issue.md
git diff --no-index -- /dev/null "$preview/$path"        # new file
git diff --no-index -- "$project/$path" "$preview/$path"  # existing regular file
```

Check that each skill's `name:` matches its workflow ID and that both relative links
reach the shared file. Review the repository, roles, modes, project guidance, and
configured hooks in the rendered instructions. Use the applicable [template mappings](template-layout.md#apply-the-profile)
when reviewing substitutions. Use the relevant checklists to trace the expected
behavior through those instructions.

- [Shape Issue pilot](template-layout.md#render-and-review-the-pilot)
- [Issue-to-design workflows](issue-to-design-templates.md#review-the-installed-files)
- [Maintenance workflows](maintenance-template-setup.md#review-the-rendered-files)

After review, copy the approved files into the consuming project and reconcile any
existing files by hand. Resolve reported symlinks and parent-path obstructions before
copying. Leave project-owned customizations in place unless the review approves a
change. Stage the accepted files and profile in the consuming repository and review
`git diff --cached` before committing. Include the [scaffold provenance record](scaffold-upgrades.md#record-the-approved-baseline)
in the same reviewed change so a fresh clone can reproduce the rendered baseline.

## Try both selections on the disposable fixture

From the pinned kit, create the local Tool Library checkout. Its profile selects
only Shape Issue and references `AGENTS.md` and `docs/Focused checks.md`.

```sh
scratch=$(mktemp -d)
project="$scratch/Tool Library"
sh examples/tool-library/create-fixture.sh "$project"
profile="$project/project-profile.toml"
python3 tools/preview_scaffold.py --project "$project" --profile "$profile" --output "$scratch/minimal"
git diff --no-index -- /dev/null "$scratch/minimal/docs/workflows/shape-issue.md"
```

Expect three files. Review both skills' links and the shared project guidance.
Make a scratch copy of the profile and replace its `workflows` line with the
selection below. Keep its other fields, including the focused procedure path.

```toml
workflows = [
    "shape-issue", "issue-preflight", "technical-design", "issue-pipeline", "design-pass",
    "bugs-and-chores", "cluster-review-and-fix", "surface-bugs",
]
```

Save that copy as `$scratch/all-workflows.toml`. Render it twice from the same kit
checkout and compare the complete previews.

```sh
profile="$scratch/all-workflows.toml"
preview="$scratch/all"
python3 tools/preview_scaffold.py --project "$project" --profile "$profile" --output "$preview"
python3 tools/preview_scaffold.py --project "$project" --profile "$profile" --output "$scratch/repeat"
git diff --no-index -- "$preview" "$scratch/repeat"
git -C "$project" status --short
```

Expect 24 files per preview, no differences between previews, and a clean fixture
status. Each full preview reports eight `Unconfigured` notices. The fixture omits
the hosted, manual, database, and browser hooks and the four GitHub label mappings
(`bug`, `chore`, `deferred`, and `sweep_complete`). Its focused-check hook is configured.
With this fresh fixture and a conflict-free preview, you can also review the entire
scaffold as one Git diff in the disposable checkout.

```sh
cp -R "$preview/." "$project/"
git -C "$project" add -N -- docs/workflows .agents/skills .claude/skills
git -C "$project" diff
```

See the [v0.2 installation and upgrade checks](v0.2-support.md#clean-installation-and-upgrade-checks)
for the observed results and the [earlier workflow tests](phase-4-verification.md)
for the original seven workflows.
