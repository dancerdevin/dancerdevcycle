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

Use the [version 1 project profile](project-profile.md). Shape Issue is enabled when
`workflows` includes `shape-issue`. Each enabled workflow gets entries for both
harnesses. The Shape Issue pilot renders these three files.

| Token | Profile value to use |
| --- | --- |
| `{{REPOSITORY_SLUG}}` | `repository.slug` |
| `{{BASE_BRANCH}}` | `repository.base_branch` |
| `{{PROJECT_GUIDANCE_LINE}}` | `guidance.project`, as a bullet labeled **Project guidance** when set. Otherwise remove the token line. |
| `{{CODEX_COORDINATOR}}` and `{{CLAUDE_CODE_COORDINATOR}}` | `harnesses.codex.roles.coordinator` and `harnesses.claude_code.roles.coordinator`, respectively. Use `default` when omitted. |
| `{{CODEX_MODES}}` and `{{CLAUDE_CODE_MODES}}` | The respective harness's `modes` list. Render the values in order, separated by commas. Use `interactive` when omitted. |

Format literal values as inline code and preserve the full guidance path, including
spaces. Render the optional guidance bullet as ``- Project guidance **`AGENTS.md`**``
when the configured path is `AGENTS.md`. Named roles refer to agents already configured
for that project. Check the references in the respective harness when using them. Shape Issue uses one coordinator
and does not need other role mappings, claim or label defaults, or the focused, hosted,
manual, database, and browser hooks. The resulting instructions contain the values
they need and can run with the project guidance alone.

## Render and review the pilot

1. Create the [disposable tool-library checkout](../examples/tool-library/README.md#create-or-reset-a-checkout)
   and use its version 1 profile. To preview in a different checkout instead,
   prepare a profile that selects `shape-issue` and resolve any declared project
   guidance path in that checkout. A local preview can use a fictional repository.
2. Copy the three source files to their output paths in the disposable checkout,
   creating parent directories as needed. Substitute the tokens using the mapping
   above. Keep each entry's Markdown link relative to its own file.
3. Review the result. Check that both `SKILL.md` files have valid YAML frontmatter
   with `name: shape-issue` and a discovery description, and that their links
   resolve to the same shared file. Check that any named project guidance resolves
   inside the checkout and that every token is filled or omitted as appropriate.
   Review the files from the consuming checkout alone to check for references to
   the kit or other local files it does not own.
4. Walk through an existing issue, a raw request, and a pending decision using the
   rendered instructions. Check the draft-first flow, publication preview and
   readback, and the dated `<!-- shape-issue -->` comment that
   [Issue Preflight consumes](issue-to-design.md#issue-preflight). Trace the
   expected actions and evidence locally for each case. Live discovery and
   behavior in both harnesses are covered by [Phase 4](https://github.com/dancerdevin/dancerdevcycle/issues/5).

For a project port, review the output against any existing files at those paths
before copying it into the project. Commit the accepted files with the project's
ordinary Git review process.
