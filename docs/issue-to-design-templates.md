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

Render repository slug, base branch, coordinator and modes as in the
[pilot mapping](template-layout.md#apply-the-profile). Render `{{PROJECT_GUIDANCE_LINE}}`
as a bullet labeled **Project guidance** when `guidance.project` is set. Substitute only tokens
that appear in the selected templates. Format literal values as Markdown inline code
and keep each checkout-relative path intact. Where a token occupies an entire optional
line, replace it with the indicated bullet or remove the line when the field is omitted.

| Additional token | Profile value and rendering |
| --- | --- |
| `{{BRANCH_PREFIX}}` | `repository.branch_prefix`, with `issue-` as the default. |
| `{{CLAIMS}}` | `github.claims`, with `none` as the default. |
| `{{DEFERRED_LABEL_LINE}}` | `github.labels.deferred`, as a bullet labeled **Deferred issue label**. |
| `{{TESTING_GUIDANCE_LINE}}` | `guidance.testing`, as a bullet labeled **Testing guidance**. |
| `{{DESIGN_GUIDANCE_LINE}}` | `guidance.design`, as a bullet labeled **Design guidance**. |
| `{{FOCUSED_HOOK_LINE}}` | `hooks.focused`, as a bullet labeled **Focused check procedure**. |
| `{{HOSTED_HOOK_LINE}}` | `hooks.hosted`, as a bullet labeled **Hosted check procedure**. |
| `{{MANUAL_HOOK_LINE}}` | `hooks.manual`, as a bullet labeled **Manual check procedure**. |
| `{{DATABASE_HOOK_LINE}}` | `hooks.database`, as a bullet labeled **Database procedure**. |
| `{{BROWSER_HOOK_LINE}}` | `hooks.browser`, as a bullet labeled **Browser capture procedure**. |
| `{{CODEX_IMPLEMENTER}}`, `{{CLAUDE_CODE_IMPLEMENTER}}` | The corresponding harness's `roles.implementer`, defaulting to `default`. |
| `{{CODEX_REVIEWER}}`, `{{CLAUDE_CODE_REVIEWER}}` | The corresponding harness's `roles.reviewer`, defaulting to `default`. |
| `{{CODEX_FRESH_READER}}`, `{{CLAUDE_CODE_FRESH_READER}}` | The corresponding harness's `roles.fresh_reader`, defaulting to `default`. |

For example, `hooks.focused = "docs/Focused checks.md"` produces this bullet.

```markdown
- Focused check procedure `docs/Focused checks.md`
```

Review that the reference resolves inside the consuming checkout. The project
procedures can be instructions or adapters. Read them at runtime as required by
the selected workflow.

Enable `background-handoff` for a harness where the project can return a question
to a foreground session and resume from the recorded answer. The kit entries can
use a project's existing Claude Code background caller or a supported Codex
continuation. A foreground session can ask directly. Both paths retain the decision,
exact source, and owned work needed to resume.

## Review the installed files

Check that each entry's discovery name matches its directory and its link resolves
to the shared workflow from a standalone consuming checkout. Check that rendered
values and optional paths match the profile, including paths with spaces. Review
both harnesses with a minimal profile and with the project roles and hooks configured.
Compare the installed instructions to the [lifecycle](issue-to-design.md),
[Git source](git-source.md), [GitHub operations](github-operations.md),
[verification](verification.md), and [capture](design-pass-capture.md) contracts.

Trace at least these cases in the rendered instructions:

- Preflight reads the approved shaping record and hands off a ready issue at the verified
  base. If Pipeline is absent, the user receives the same handoff. An approved split
  keeps each created issue and native relationship independently verifiable.
- Pipeline stops for a missing product decision or independent review. A reviewed local
  implementation can hand off without publishing. PR publication and deferred issue
  filing have separate authority. Verify that missing focused or hosted evidence
  remains visible without expanding the local test run.
- Design Pass reports unsupported capture when the browser procedure is omitted.
  With a supported procedure, a fresh reader receives verified captures and a task.
  Approved fixes trigger review, focused checks, and a revision-bound recapture.

Live discovery, background continuation, and end-to-end behavior in both harnesses
are covered in [Phase 4](https://github.com/dancerdevin/dancerdevcycle/issues/5).
