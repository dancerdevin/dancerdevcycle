# UX Design Pass capture

UX Design Pass uses project-owned setup to observe a built user journey. The capture
contract applies in both Codex and Claude Code. Use the [project profile](project-profile.md)
for setup and the [UX Design Pass workflow](issue-to-design.md#ux-design-pass) for review and
approval. The project supplies its app and browser tools. A versioned instruction file
can satisfy the same contract as an executable adapter.

## What the project supplies

The optional `hooks.browser` entry points to the project's adapter or instructions.
Follow the installed project guidance at runtime. Use the project's design standards and
terminology guidance, including `guidance.design` when configured. Record which guidance
applies to the run, including when the project supplies none.

| Area | Project instructions |
| --- | --- |
| App and health | Say how to start or select the build, check readiness, and verify which revision is actually serving the browser. Describe how to release project resources the attempt starts. |
| Fixtures and personas | Describe how to select or reset suitable data and establish the persona's access and starting state. Identify any interactions the capture environment cannot safely exercise. |
| Browser | Describe how to open the target, establish the session, set or measure supported viewport and browser-zoom conditions, and produce the requested evidence. Record other browser or environment settings when they matter to the scenario. |
| Scenarios | Give each scenario a stable ID. Specify the persona, starting state, task or actions, and the checkpoints and artifacts that establish it ran as intended. Select the viewport and zoom cases that apply to the journey. |

Resolve the selected source using the [Git source contract](git-source.md#resolve-the-source).
Confirm readiness and the revision of the build actually reached by the browser. A healthy
URL or a clean checkout alone supplies only part of that evidence. Use the project's
supported verification procedure for each service that supplies the reviewed experience.
When using an owned worktree, register the browser or service processes that consume it and
follow its [ownership and cleanup rules](git-source.md#reconcile-and-clean-up).

## Evidence for a capture attempt

Before capturing, record the repository, full revision ID, attempt ID, and selected cases.
A case is a scenario under one configured browser condition. Identify which cases and
checkpoints are required for the planned review. Record whether the attempt is the before
or after round when comparing an approved fix. Keep the record and raw files in private,
attempt-specific storage. Use a fresh destination for each retry and retain the original
attempt's record.

For each case, record the scenario ID, persona and fixture reference, intended browser
condition, observed browser condition, and outcome. Record the artifacts and checkpoint
observations that support a completed case. Check that the files are readable and show the
intended state under the recorded conditions. Use the project's build evidence to verify
that the pinned revision served the case throughout capture before marking it captured.
Use the project's equivalent checks for evidence other than screenshots.

Record viewport dimensions in CSS pixels and actual browser zoom as separate values. If
the project approximates zoom by reducing the viewport, identify the case as viewport
reflow evidence and report any required browser-zoom case separately. Record which settings
were observed and which the setup could not establish.

| Outcome | What to report |
| --- | --- |
| Captured | The evidence and observations verified for the recorded case and attempt. |
| Unsupported | The absent browser hook or the case the project explicitly cannot exercise. Leave any required evidence unverified. |
| Unavailable | The configured setup could not be used, such as an unreachable build, a missing fixture, or an unavailable browser. Record the specific blocker. |
| Incomplete | An attempted case lacks a confirmed revision, condition, checkpoint, or artifact. Record the missing confirmation and whether the attempt was interrupted. |

For each reviewed case, select a verified, completed record from the review's pinned
source and identify the attempt that produced it. A completed case may be reviewed when
an independent case is incomplete. Pause any finding that depends on the missing case and
report the gap in review coverage. When source moves, retain evidence with its original
revision and capture again for the new source if the review must follow it.

After interruption, use the [shared recovery rules](shared-workflow-contracts.md#recovery-and-readback)
to reconcile the original attempt and any owned resources. Use a completed case from that
attempt only if its completion and evidence can be verified. Unconfirmed artifacts stay
with the interrupted attempt. Rerun a case that needs recapture in a fresh attempt and
record its own source and evidence. If a case is selected for recapture, use the new
attempt's result to report whether that recapture completed. Report cleanup separately
from the capture outcome.

## Give the fresh reader verified evidence

Use a fresh agent or session and a private handoff. Send the persona and task brief with
the verified captures and the labels needed to read them. Keep expected behavior, the
issue and diff, intended fixes, prior findings, and internal run records with the
coordinator. Report a missing cold read if a fresh context or private delivery is
unavailable. Share an audience-appropriate summary through the project's authorized route.
Raw captures and local records stay private under the [shared handoff rules](shared-workflow-contracts.md#what-follows-you-to-another-clone).

## Compare approved fixes

Keep the before record and verified artifacts tied to the original revision. After an
approved fix, verify the build from the new revision and capture the affected cases in a
new after attempt. Repeat the same persona, fixture setup, scenario actions and checkpoints,
and browser conditions for the comparison. Record relevant environment differences and
whether they leave the comparison unverified. Tie each pair to the finding or approved
fix, both revision and attempt IDs, and the matching case. Report a missing side or a
noncomparable case as a verification gap. Review a new case on its own if it has no
comparable baseline.

## Example · A fictional lending catalog

Extend the [fictional tool-library profile](../examples/tool-library/project-profile.toml)
by adding `design-pass` to `workflows` and setting `hooks.browser` to the consuming
project's `docs/Design Pass capture.md`. The fictional project's instructions describe how
to start the catalog from a pinned commit, wait for its health response, and check the
serving build's revision. They reset synthetic tool records, sign in as a lending
volunteer, and direct the review to the catalog's own label and empty-state guidance.

In `available-tools`, the volunteer opens the unfiltered list and selects the availability
filter. Capture the list before and after that action with the same synthetic inventory.
The project selects a 1280 × 800 viewport and a 640 × 800 reflow viewport, both at 100%
browser zoom. It also selects a 200% case in a browser that can apply and report actual
zoom. Record that case's observed CSS viewport and 200% zoom separately.

At revision `B`, attempt `before-1` verifies both viewport cases but the 200% case is
interrupted. Send both viewport cases to the fresh reader and leave the zoom case
incomplete. The reader finds the filter label unclear. After approval to change it to
“Show available tools only,” attempt `after-1` verifies revision `C` and recaptures the
two matching viewport cases. It also completes the 200% case. The report pairs the
viewport results and reports the after zoom result with the missing baseline. `B` and `C`
stand for full commit IDs in the run record.

If the project enables `design-pass` and omits `hooks.browser`, report capture as
unsupported and the capture-based review as unverified. That disposition requires no
browser invocation. This example describes the expected records for a future harness
exercise.
