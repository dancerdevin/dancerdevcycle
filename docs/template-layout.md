# Template layout and Shape Issue pilot

The kit holds source files under `templates/<workflow-id>/`. Each workflow has
shared instructions and a source for each harness entry. The `.tmpl` files are
input to guided setup. Both harnesses discover the resulting skills in the
consuming repository.

## Shape Issue paths

| Kit source | Consuming repository path |
| --- | --- |
| [Shared instructions](../templates/shape-issue/workflow.md.tmpl) | `docs/workflows/shape-issue.md` |
| [Codex entry](../templates/shape-issue/codex/SKILL.md.tmpl) | `.agents/skills/shape-issue/SKILL.md` |
| [Claude Code entry](../templates/shape-issue/claude-code/SKILL.md.tmpl) | `.claude/skills/shape-issue/SKILL.md` |

The consuming project edits the shared instructions once for both harnesses.
Each entry supplies its own discovery metadata, coordinator, and supported modes,
and reads the same shared file before acting. The normal entry points are
`$shape-issue` in Codex and `/shape-issue` in Claude Code.

## Apply the profile

Use the [version 1 project profile](project-profile.md). For each selected workflow,
substitute only the tokens present in its three source files. Format literal values as
Markdown inline code and preserve full paths, including spaces. In the harness entries,
render mode values in order, formatting each as inline code and separating them with commas.
Use the harness-specific value from `harnesses.codex` or `harnesses.claude_code`.

Replace `{{OPERATION_RECORD}}` with the complete
[recovery instructions](../templates/operation-record.md.tmpl) in each
shared workflow. This fixed text needs no profile field or additional
installed file. It applies to operations with effects, including an
authorized save or publication after a design discussion.

Replace `{{PR_PUBLICATION}}` with the shared
[publication instructions](../templates/pr-publication.md.tmpl)
in Bugs and Chores and Issue Pipeline. Keep each workflow's own grants.
This text requires no additional profile values or runtime files.

Replace `{{HOSTED_CHECKS}}` with the
[hosted check instructions](../templates/hosted-checks.md.tmpl)
in Issue Pipeline, Bugs and Chores, Cluster Review and Fix and Surface
Bugs. Keep the procedure even without a configured `hooks.hosted`.

Replace `{{FOCUSED_EVIDENCE}}` with the
[focused evidence instructions](../templates/focused-evidence.md.tmpl)
in Issue Pipeline, Design Pass and the three maintenance workflows.
Include them even if the project omits `hooks.focused` so the installed
workflow knows how to report that gap.

For a token on its own optional line, render a bullet with the indicated plain label
and a bold inline-code value. For example, `guidance.project = "AGENTS.md"` renders as
the following bullet. Remove the line when the field is omitted.

```markdown
- Project guidance **`AGENTS.md`**
```

| Shared token | Profile value or rendering |
| --- | --- |
| `{{REPOSITORY_SLUG}}` | `repository.slug` |
| `{{BASE_BRANCH}}` | `repository.base_branch` |
| `{{BRANCH_PREFIX}}` | `repository.branch_prefix`, default `issue-` |
| `{{CLAIMS}}` | `github.claims`, default `none` |
| `{{PROJECT_GUIDANCE_LINE}}` | `guidance.project`, labeled **Project guidance** |
| `{{TESTING_GUIDANCE_LINE}}` | `guidance.testing`, labeled **Testing guidance** |
| `{{FOCUSED_HOOK_LINE}}` | `hooks.focused`, labeled **Focused check procedure** |
| `{{HOSTED_HOOK_LINE}}` | `hooks.hosted`, labeled **Hosted check procedure** |
| `{{MANUAL_HOOK_LINE}}` | `hooks.manual`, labeled **Manual check procedure** |
| `{{DATABASE_HOOK_LINE}}` | `hooks.database`, labeled **Database procedure** |
| `{{CODEX_COORDINATOR}}`, `{{CLAUDE_CODE_COORDINATOR}}` | The respective harness's `roles.coordinator`, default `default` |
| `{{CODEX_IMPLEMENTER}}`, `{{CLAUDE_CODE_IMPLEMENTER}}` | The respective harness's `roles.implementer`, default `default` |
| `{{CODEX_REVIEWER}}`, `{{CLAUDE_CODE_REVIEWER}}` | The respective harness's `roles.reviewer`, default `default` |
| `{{CODEX_MODES}}`, `{{CLAUDE_CODE_MODES}}` | The respective harness's `modes`, default `["interactive"]` |

The [issue-to-design guide](issue-to-design-templates.md#apply-the-profile) and
[maintenance guide](maintenance-template-setup.md#apply-the-profile) list their
additional tokens. Check that rendered guidance and hook paths resolve inside
the consuming checkout and that named agent references resolve in their own harness.
Shape Issue uses a coordinator, an optional project guidance file, and the repository,
base, and mode settings.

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

## Render and review the pilot

1. Create the [disposable tool-library checkout](../examples/tool-library/README.md#create-or-reset-a-checkout)
   and use its version 1 profile. To preview in a different checkout instead,
   prepare a profile that selects `shape-issue` and resolve any declared project
   guidance path in that checkout. A local preview can use a fictional repository.
2. Run the [guided preview command](guided-setup.md#preview-and-review) with that
   checkout and profile. Review the three proposed files in the preview directory.
   Check that both `SKILL.md` files have valid YAML frontmatter with `name: shape-issue`
   and a discovery description, and that their links resolve to the same shared file.
   Check that any named guidance is available in the checkout and that the proposed
   files can work there without the kit.
3. Walk through an existing issue, a raw request, and a pending decision using the
   rendered instructions. Check the draft-first flow, publication preview and
   readback, and the dated `<!-- shape-issue -->` comment that
   [Issue Preflight consumes](issue-to-design.md#issue-preflight). Trace the
   expected actions and evidence locally for each case. See how
   [Codex and Claude Code discovered and ran the skills](phase-4-verification.md#discovery-and-invocation).
