# Render the issue-to-design templates

[Shape Issue](template-layout.md) establishes the three-file layout. Apply the same
layout to each additional workflow selected in the [version 1 project profile](project-profile.md).
The shared instructions carry the applicable source, GitHub, verification, and capture
rules into the consuming repository. Each entry reads the same shared file. The
consuming repository supplies any guidance and procedures referenced by the profile.

| Workflow | Kit directory | Codex entry | Claude Code entry |
| --- | --- | --- | --- |
| Issue Preflight | [`issue-preflight`](../templates/issue-preflight/) | `$issue-preflight` | `/issue-preflight` |
| Issue Pipeline | [`issue-pipeline`](../templates/issue-pipeline/) | `$issue-pipeline` | `/issue-pipeline` |
| Design Pass | [`design-pass`](../templates/design-pass/) | `$design-pass` | `/design-pass` |

Copy `templates/<id>/workflow.md.tmpl` to `docs/workflows/<id>.md`.
Copy `templates/<id>/codex/SKILL.md.tmpl` to `.agents/skills/<id>/SKILL.md`
and `templates/<id>/claude-code/SKILL.md.tmpl` to `.claude/skills/<id>/SKILL.md`.
Preserve each entry's relative link to the shared file.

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
disposable checkouts. Both select all four workflows. For the configured preview,
create an inert text file at each listed guidance and hook path inside the checkout.
The names, labels and procedures are fictional substitution inputs. Render and
inspect the files locally. For absent-workflow cases, also render with one of
`issue-preflight`, `issue-pipeline` or `design-pass` selected alone in the minimal
preview.

Check that each entry's discovery name matches its directory and its link resolves
to the shared workflow from a standalone consuming checkout. Check substitutions,
removed optional lines, paths with spaces, and mode order for both harnesses. Compare
the installed instructions to the [lifecycle](issue-to-design.md),
[Git source](git-source.md), [GitHub operations](github-operations.md),
[verification](verification.md), and [capture](design-pass-capture.md) contracts.

Trace at least these cases in the rendered instructions:

- Preflight reads the approved shaping record and hands off a ready issue at the verified
  base. If Pipeline is absent, the user receives the same handoff. An approved split
  keeps each created issue and native relationship independently verifiable.
- Pipeline stops for a missing product decision or independent review. A reviewed local
  implementation can hand off without publishing. PR publication and deferred issue
  filing have separate authority. Check that the issue branch uses the configured prefix
  and issue number, and that a maintenance deferred label does not change Pipeline's
  defaults. Verify that missing focused or hosted evidence remains visible without
  expanding the local test run.
- Design Pass reports unsupported capture when the browser procedure is omitted.
  With a supported procedure, a fresh reader receives verified captures and a task.
  Approved fixes trigger review and focused checks. An unresolved review blocker leaves
  the fix unverified. An accepted fix gets a revision-bound recapture. A retrospective
  fix can use the project's non-issue branch convention when it has no issue.

For [Phase 4](https://github.com/dancerdevin/dancerdevcycle/issues/5), start with the
[disposable Tool Library fixture](../examples/tool-library/) and its project profile.
Expand the workflow selection and add the project-owned capabilities required for
each live case. The preview profiles above exercise substitution independently of
the fixture's minimal defaults.
