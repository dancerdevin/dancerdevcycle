# Maintenance template setup

Use the [Shape Issue pilot layout](template-layout.md) for these three workflows.

| Workflow ID | Kit source directory |
| --- | --- |
| `bugs-and-chores` | [Bugs and Chores](../templates/bugs-and-chores/) |
| `cluster-review-and-fix` | [Cluster Review and Fix](../templates/cluster-review-and-fix/) |
| `surface-bugs` | [Surface Bugs](../templates/surface-bugs/) |

For each ID selected in the [version 1 project profile](project-profile.md), render
`workflow.md.tmpl` to `docs/workflows/<workflow-id>.md`,
`codex/SKILL.md.tmpl` to `.agents/skills/<workflow-id>/SKILL.md`, and
`claude-code/SKILL.md.tmpl` to `.claude/skills/<workflow-id>/SKILL.md`.
Both skills read the same instructions in the consuming project. Those instructions
carry the required workflow and operation rules with them. Installed files rely on
the project's own guidance, configured roles, and hooks without requiring the kit
or the profile during a run.

Invoke the installed skill by ID, for example `$surface-bugs` in Codex and
`/surface-bugs` in Claude Code.

## Apply the profile

Render scalar values and paths as Markdown inline code. Preserve full paths,
including spaces. For each optional token on its own line, use the indicated
bullet when configured and omit the line otherwise. Resolve guidance and hooks
from the consuming repository root.

| Shared workflow token | Profile value or rendering |
| --- | --- |
| `{{REPOSITORY_SLUG}}`, `{{BASE_BRANCH}}` | `repository.slug` and `repository.base_branch`, respectively. |
| `{{BRANCH_PREFIX}}` | `repository.branch_prefix`, default `issue-`. |
| `{{CLAIMS}}` | `github.claims`, default `none`. |
| `{{PROJECT_GUIDANCE_LINE}}` | `guidance.project`, as a bullet labeled **Project guidance**. |
| `{{TESTING_GUIDANCE_LINE}}` | `guidance.testing`, as a bullet labeled **Testing guidance**. |
| `{{BUG_LABEL_LINE}}` | `github.labels.bug`, as a bullet labeled **Bug label**. |
| `{{CHORE_LABEL_LINE}}` | `github.labels.chore`, as a bullet labeled **Chore label**. |
| `{{DEFERRED_LABEL_LINE}}` | `github.labels.deferred`, as a bullet labeled **Deferred issue label**. |
| `{{SWEEP_COMPLETE_LABEL_LINE}}` | `github.labels.sweep_complete`, as a bullet labeled **Sweep completion label**. |
| `{{FOCUSED_HOOK_LINE}}` | `hooks.focused`, as a bullet labeled **Focused check procedure**. |
| `{{HOSTED_HOOK_LINE}}` | `hooks.hosted`, as a bullet labeled **Hosted check procedure**. |
| `{{MANUAL_HOOK_LINE}}` | `hooks.manual`, as a bullet labeled **Manual check procedure**. |
| `{{DATABASE_HOOK_LINE}}` | `hooks.database`, as a bullet labeled **Database procedure**. |

For example, `hooks.focused = "docs/Focused checks.md"` produces
`- Focused check procedure` followed by the path in inline code.

For each entry, take the roles and modes from its own harness table,
`harnesses.codex` or `harnesses.claude_code`. Map tokens ending in
`_COORDINATOR`, `_REVIEWER`, and `_IMPLEMENTER` to the corresponding
`roles` values. Surface Bugs uses coordinator and reviewer. The other two
workflows use all three. Use `default` for each omitted role. For `_MODES`,
render each mode as inline code in list order, separated by commas. Use
`interactive` when omitted. Both harnesses must support the configured role and
continuation mechanisms for the steps that depend on them.

Project guidance can describe evidence for author repair opt-in and identify
accepted publishers of Surface Bugs receipts. Without verifiable opt-in or another
documented repair authorization, the branch stays review-only. Without a verified
publisher and matching receipt and label, shared completion stays pending.

## Review the rendered files

Render a minimal profile and one with custom roles, modes, labels, claims,
guidance, and hooks into disposable checkouts. In each checkout, verify both
harness entries have valid frontmatter, refer to the same installed workflow
document, and resolve every declared path. Check the files from the consuming
checkout alone and verify every token is substituted or its optional line omitted.

Walk through these decisions with the installed instructions.

| Case | Expected outcome |
| --- | --- |
| Bugs and Chores selection-only, followed by local-only and write-enabled implementation requests. | Selection returns a proposed batch. Local-only implementation checks eligibility and can prepare local changes. The authorized implementation can claim eligible issues and publish after the exact verified union and confirmed cleanup. A changed roster needs a fresh union. Pending CI remains tied to its PR head. |
| Cluster Review and Fix encounters a rename, a review-only head, and a repair whose push result is uncertain. | Group by both rename paths. Retain the review-only head in the union if its source is verified. Reconcile the uncertain push against its exact target before retrying or pursuing an authorized rollback. Keep incomplete inventories and rejected repairs visible. |
| Surface Bugs finds a covering issue and the next audit requests finding writes or separately authorizes receipts. | Verify coverage even on a read-only run. Finding-write authority alone leaves shared completion pending. With separate receipt authority and complete evidence, confirm the receipt before applying the label and read back the label independently. |

Use the [maintenance workflows](maintenance-workflows.md), [shared workflow contracts](shared-workflow-contracts.md), [Git source contract](git-source.md), [verification contract](verification.md), and [GitHub operations contract](github-operations.md) as the review references. Run the live discovery and controlled PR history exercises in both harnesses during [Phase 4](https://github.com/dancerdevin/dancerdevcycle/issues/5).
