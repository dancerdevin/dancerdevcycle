# Record and upgrade a scaffold

The baseline is the complete preview from an approved kit revision and profile.
Use it to see what the kit changed and what your project changed since that
preview, including edits you made during adoption.

## Record the approved baseline

When accepting the [guided setup preview](guided-setup.md#preview-and-review),
save its provenance in the consuming project at `docs/scaffold-provenance.toml`.
Substitute the actual values in this example.

```toml
kit_repository = "https://github.com/dancerdevin/dancerdevcycle.git"
kit_commit = "<full kit commit ID>"
profile_path = "project-profile.toml"
profile_blob = "<full Git blob ID of rendered profile input>"
```

Use a clone URL other project contributors can access and the full HEAD from the
clean kit checkout used for the preview. Set `profile_path` to the
project-relative path where you will commit the exact TOML used to render it.
Keep the profile and its referenced guidance and hook files in project Git.

```sh
git -C "$kit" rev-parse --verify HEAD
git -C "$project" hash-object --no-filters -- "$profile_path"
git -C "$project" add -- "$profile_path"
git -C "$project" rev-parse --verify ":$profile_path"
```

Here `kit` and `project` are the checkout roots, and `profile_path` is the
path from the record. The last two IDs printed must match. If the preview used
a scratch copy of the profile, hash that copy too and check it against the
staged blob. If Git normalizes the profile on staging, export the staged
version with `git -C "$project" show ":$profile_path"` and preview that version
before recording its ID. Review and commit the record, accepted files, profile,
and any new referenced files together. Git history preserves that snapshot even
if the project changes its profile later. The preview helper writes only the
preview, so creating or updating the record is an explicit step in project review.

## Reproduce the baseline from a fresh clone

Use the project commit that last changed the provenance record on the branch
you're upgrading. Fetch project history if your clone is shallow and the
recording commit is missing.

```sh
scratch=$(mktemp -d)
record=docs/scaffold-provenance.toml
project_commit=$(git -C "$project" log -1 --format=%H HEAD -- "$record")
test -n "$project_commit" && git -C "$project" show "$project_commit:$record"
```

Set `kit_repository`, `kit_commit`, `profile_path`, and `profile_blob` from
the committed record. Verify the historical profile's blob ID before rendering.
Use the historical project snapshot to resolve the recorded profile's guidance
and hook paths, including files that have since moved. If the record or blob ID
cannot be recovered or the IDs differ, use the [two-way review](#review-without-the-original-baseline).

```sh
test "$(git -C "$project" rev-parse --verify "$project_commit:$profile_path")" = "$profile_blob"
```

Once the IDs match, render the baseline in the scratch directory.

```sh
git -C "$project" show "$project_commit:$profile_path" > "$scratch/baseline-profile.toml"
git -C "$project" worktree add --detach "$scratch/project-at-approval" "$project_commit"
git clone -- "$kit_repository" "$scratch/kit-source"
git -C "$scratch/kit-source" worktree add --detach "$scratch/kit-baseline" "$kit_commit"
python3 "$scratch/kit-baseline/tools/preview_scaffold.py" \
  --project "$scratch/project-at-approval" \
  --profile "$scratch/baseline-profile.toml" --output "$scratch/baseline"
```

If the kit revision or historical project files are unavailable, use the
[two-way review](#review-without-the-original-baseline). Preview exit status
`3` means the preview was written and found existing destinations or
obstructions. This is expected when the project has already installed the
scaffold. Stop on other nonzero statuses and address the rendering error before
using the output.

## Preview and review an upgrade

Resolve the candidate kit revision to a full commit ID, then check it out in a
separate, clean kit worktree. For a candidate from the same kit repository,
set `candidate_commit` to that ID and run the following command.

```sh
candidate_kit="$scratch/kit-candidate"
git -C "$scratch/kit-source" worktree add --detach "$candidate_kit" "$candidate_commit"
```

Choose the exact profile for the proposed upgrade and set `candidate_profile`
to its path. Start with the recorded profile to see the kit's changes by
themselves. If the project has moved a referenced file or intentionally changed
its workflow selection or settings, use the intended new profile for the
upgrade. In that case the preview delta includes both kit and profile changes.
To isolate the kit delta when the old references have moved, first preview the
candidate with the recorded profile against `project-at-approval`, then render
again with the new profile against the current project in another directory.

```sh
python3 "$candidate_kit/tools/preview_scaffold.py" \
  --project "$project" --profile "$candidate_profile" --output "$scratch/candidate"
```

Review the complete baseline-to-candidate diff, including added and removed
paths. For each affected path, compare the baseline to the current project to see
local edits. Compare the current file to the candidate to see what copying it
would change. The per-file commands below assume the file exists in all three
places and is a regular file. Use `/dev/null` for a missing side, and inspect
reported symlinks and obstructions before editing or copying. `git diff
--no-index` returns `1` when it finds differences.

```sh
git diff --no-index -- "$scratch/baseline" "$scratch/candidate"
path=docs/workflows/shape-issue.md
git diff --no-index -- "$scratch/baseline/$path" "$project/$path"
git diff --no-index -- "$project/$path" "$scratch/candidate/$path"
```

When both sides edit the same lines, reconcile the intended changes in the
project file by hand. Add or remove files only if that change is approved,
including for workflows omitted by a new profile. Review with `git diff`
before staging and `git diff --cached` after staging. Use the project's
ordinary Git review process to accept the edits.

Keep the previous provenance when accepting selected changes and deferring the
rest. A later review can still see the deferred changes. Advance the record
only when the operator approves the entire candidate preview as the new
comparison baseline. The project can keep deliberate customizations when
advancing. Those differences will appear as project edits against the newly
recorded render. Review the new provenance and its exact profile along with the
upgrade.

Once the review is complete, remove the detached worktrees with
`git worktree remove` from their owning clones before clearing the scratch files.

## Review without the original baseline

If the recorded kit revision, profile, or historical project inputs are
unavailable, render the candidate from an available, pinned kit checkout and
the intended profile. Use the current-to-candidate diff above for each generated
path, and separately inspect installed workflow files with no candidate
counterpart. Review each proposed edit against current project behavior. This
two-way comparison cannot reliably attribute differences to the kit or the
project. Keep the old provenance unless the operator explicitly establishes the
reviewed candidate as a new baseline.

## Try an overlapping edit in Tool Library

Run this from a clean kit checkout. The commands create only disposable local
repositories, including a stand-in for the kit repository that contributors
would clone.

```sh
exercise=$(mktemp -d)
kit_repository="$exercise/Kit source"
kit_commit=$(git rev-parse --verify HEAD)
git clone --no-local -- . "$kit_repository"
project="$exercise/Tool Library"
sh examples/tool-library/create-fixture.sh "$project"
git -C "$project" config user.name "Tool Library Fixture"
git -C "$project" config user.email fixture@example.invalid
profile_path=project-profile.toml
record=docs/scaffold-provenance.toml
path=docs/workflows/shape-issue.md
python3 tools/preview_scaffold.py \
  --project "$project" --profile "$project/$profile_path" --output "$exercise/installed"
cp -R "$exercise/installed/." "$project/"
profile_blob=$(git -C "$project" hash-object --no-filters -- "$profile_path")
cat > "$project/$record" <<EOF
kit_repository = "$kit_repository"
kit_commit = "$kit_commit"
profile_path = "$profile_path"
profile_blob = "$profile_blob"
EOF
git -C "$project" add -- "$record" "$path" .agents/skills .claude/skills
git -C "$project" diff --cached
git -C "$project" commit -m "Adopt the Shape Issue scaffold"

sed 's/^Shape one request/Shape one catalog request/' "$project/$path" > "$exercise/project-edit"
cp "$exercise/project-edit" "$project/$path"
git -C "$project" commit -am "Use Tool Library terminology"

git -C "$kit_repository" switch -c fixture-upgrade "$kit_commit"
template=templates/shape-issue/workflow.md.tmpl
sed -e '/^Shape one request /s/a raw description/a brief description/' \
  -e 's/^Hand off the repository-qualified issue/Hand off the verified repository-qualified issue/' \
  "$kit_repository/$template" > "$exercise/kit-edit"
cp "$exercise/kit-edit" "$kit_repository/$template"
git -C "$kit_repository" -c user.name="Tool Library Fixture" \
  -c user.email=fixture@example.invalid commit -am "Clarify Shape Issue instructions"
candidate_commit=$(git -C "$kit_repository" rev-parse --verify HEAD)

git clone --no-local -- "$project" "$exercise/Fresh project"
project="$exercise/Fresh project"
```

Follow the baseline and upgrade sections from the fresh clone. Use the recorded
profile as `candidate_profile="$scratch/baseline-profile.toml"`. The original
render should match `"$exercise/installed"` exactly. The project edit and the
kit edit overlap on the opening sentence. Keep “catalog request” from the
project and take “brief description” from the kit. Leave the later handoff edit
for another review.

```sh
sed '/^Shape one catalog request /s/a raw description/a brief description/' \
  "$project/$path" > "$exercise/reconciled"
cp "$exercise/reconciled" "$project/$path"
git -C "$project" add -- "$path"
git -C "$project" diff --cached
```

The staged diff should show the reconciled sentence, and the provenance should
still point to the original kit. Rerun the baseline-to-candidate diff to see the
deferred handoff edit.

To exercise the fallback, start with new scratch output and clone only the
candidate tip.

```sh
fallback=$(mktemp -d)
git clone --no-local --depth 1 --branch fixture-upgrade -- "$kit_repository" "$fallback/kit"
git -C "$fallback/kit" cat-file -e "$kit_commit^{commit}"
```

Expect that commit check to fail. Use the available kit in `"$fallback/kit"`,
the fresh project's `project-profile.toml`, and new output in
`"$fallback/candidate"`. A two-way diff of `docs/workflows/shape-issue.md`
shows local wording and the deferred handoff edit together, without the original
render needed to attribute those differences.
