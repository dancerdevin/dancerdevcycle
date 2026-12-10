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

Render repository slug, base branch, project guidance, coordinator and modes as in the
[pilot mapping](template-layout.md#apply-the-profile). Substitute only tokens that appear
in the selected templates. Format literal values as Markdown inline code and keep each
checkout-relative path intact. For an optional line, use the indicated bullet with a
plain label and bold inline-code value. Remove the line when the field is omitted.

| Additional token | Profile value and rendering |
| --- | --- |
| `{{BRANCH_PREFIX}}` | `repository.branch_prefix`, with `issue-` as the default. |
| `{{CLAIMS}}` | `github.claims`, with `none` as the default. |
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
- Focused check procedure **`docs/Focused checks.md`**
```

Review that the reference resolves inside the consuming checkout. The project
procedures can be instructions or adapters. Read them at runtime as required by
the selected workflow.

## Check background continuation

Enable `background-handoff` only for a harness whose launcher can retain a decision
handoff, surface it to the user and feed the recorded answer back. A foreground
session can continue from that record, or the launcher can resume the exact session.

- **Codex.** A launcher can collect the result of `codex exec` and retain the exact
  session ID for `codex exec resume`. [Codex CLI reference](https://learn.chatgpt.com/docs/developer-commands?surface=cli)
- **Claude Code.** A calling conversation can receive the background agent result,
  or a launcher can collect the result of `claude -p` and retain its session ID for
  `--resume`. [Claude Code subagents](https://code.claude.com/docs/en/sub-agents) ·
  [Claude Code print mode](https://code.claude.com/docs/en/headless)

Check each configured route in a disposable checkout. Have the background run stop
at a dummy decision and return the question, options and pinned source. Confirm that
the foreground can surface it and continue with the recorded answer and the same source,
including the original worktree identity if applicable. Keep this check free of writes
to GitHub and hook execution. If the route cannot carry the handoff or answer, use only
`interactive` for that harness until the route is available.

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
