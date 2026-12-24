# Render the issue-to-design templates

[Shape Issue](template-layout.md) establishes the three-file layout. Apply the same
layout to each additional workflow selected in the [version 1 project profile](project-profile.md).
The shared instructions carry the applicable source, GitHub, verification, and capture
rules into the consuming repository. Each entry reads the same shared file. The
consuming repository supplies any guidance and procedures referenced by the profile.

| Workflow | Kit directory | Codex entry | Claude Code entry |
| --- | --- | --- | --- |
| Issue Preflight | [`issue-preflight`](../templates/issue-preflight/) | `$issue-preflight` | `/issue-preflight` |
| Technical Design | [`technical-design`](../templates/technical-design/) | `$technical-design` | `/technical-design` |
| Issue Pipeline | [`issue-pipeline`](../templates/issue-pipeline/) | `$issue-pipeline` | `/issue-pipeline` |
| UX Design Pass | [`design-pass`](../templates/design-pass/) | `$design-pass` | `/design-pass` |

## Apply the profile

Use the [shared profile mapping](template-layout.md#apply-the-profile) and
[background continuation check](template-layout.md#check-background-continuation)
for the common values. The issue-to-design templates add these tokens.

| Additional token | Profile value or rendering |
| --- | --- |
| `{{DESIGN_GUIDANCE_LINE}}` | `guidance.design`, labeled **Design guidance** |
| `{{BROWSER_HOOK_LINE}}` | `hooks.browser`, labeled **Browser capture procedure** |
| `{{CODEX_FRESH_READER}}`, `{{CLAUDE_CODE_FRESH_READER}}` | The respective harness's `roles.fresh_reader`, default `default` |

## Review the installed files

Use the [minimal preview](../examples/issue-to-design/minimal.toml) and
[configured preview](../examples/issue-to-design/configured.toml) in separate
disposable checkouts. Both select all five workflows. For the configured preview,
create an inert text file at each listed guidance and hook path inside the checkout.
The names, labels and procedures are fictional substitution inputs. Run the
[guided preview command](guided-setup.md#preview-and-review) for each checkout and
profile. Read the proposed files in the preview directory. For absent-workflow cases,
also preview with one of `issue-preflight`, `technical-design`, `issue-pipeline`, or `design-pass` selected
alone in the minimal profile.

Check that each entry's discovery name matches its directory and its link reaches the
shared workflow in the preview. Check substitutions, removed optional lines, paths
with spaces, and mode order for both harnesses. Compare the proposed instructions to
the [lifecycle](issue-to-design.md),
[Git source](git-source.md), [GitHub operations](github-operations.md),
[verification](verification.md), and [capture](design-pass-capture.md) contracts.

For Issue Pipeline, [check reviewer independence](independent-review.md)
in both harnesses. Inspect the launch settings and the brief, then try an
unavailable named reviewer.

Trace at least these cases in the rendered instructions:

- Preflight reads the approved shaping record and hands off a ready issue at the verified
  base. If Pipeline is absent, the user receives the same handoff. An approved split
  keeps each created issue and native relationship independently verifiable.
- Technical Design can start from code alone. With a ready issue, pass a user-confirmed
  code decision through its Markdown record into Pipeline. Leave dependent work paused
  when the record carries an unanswered interface choice.
- Pipeline stops for a missing product decision or independent review. A reviewed local
  implementation can hand off without publishing. PR publication and deferred issue
  filing have separate authority. Check that the issue branch uses the configured prefix
  and issue number, and that a maintenance deferred label does not change Pipeline's
  defaults. Verify that missing focused or hosted evidence remains visible without
  expanding the local test run.
- UX Design Pass reports unsupported capture when the browser procedure is omitted.
  With a supported procedure, a fresh reader receives verified captures and a task.
  Approved fixes trigger review and focused checks. An unresolved review blocker leaves
  the fix unverified. An accepted fix gets a revision-bound recapture. A retrospective
  fix can use the project's non-issue branch convention when it has no issue.

To repeat the [v0.1 issue walkthrough](phase-4-issue-walkthrough.md), start with the
[disposable Tool Library fixture](../examples/tool-library/) and its project profile.
Use the recorded v0.1-era revisions, expand the workflow selection, and add the project-owned capabilities required for
each live case. The preview profiles above exercise substitution independently of
the fixture's minimal defaults.
