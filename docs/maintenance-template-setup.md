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

Use the [shared profile mapping](template-layout.md#apply-the-profile) and
[background continuation check](template-layout.md#check-background-continuation).
These templates add the following label tokens.

| Additional token | Profile value or rendering |
| --- | --- |
| `{{BUG_LABEL_LINE}}` | `github.labels.bug`, labeled **Bug label** |
| `{{CHORE_LABEL_LINE}}` | `github.labels.chore`, labeled **Chore label** |
| `{{DEFERRED_LABEL_LINE}}` | `github.labels.deferred`, labeled **Deferred issue label** |
| `{{SWEEP_COMPLETE_LABEL_LINE}}` | `github.labels.sweep_complete`, labeled **Sweep completion label** |

Bugs and Chores and Cluster Review and Fix use coordinator, implementer, and
reviewer roles. Surface Bugs uses coordinator and reviewer.

Project guidance can specify where to find PR-author repair opt-in, for example a
PR comment from the author explicitly approving repairs to that branch. Verify
the actor, target and current scope before using the approval. Without verified
opt-in or another eligible repair authorization, keep the branch review-only.

Surface Bugs accepts prior receipts from the current verified GitHub actor.
To recognize other publishers, list their exact GitHub logins as bullets under a
`Surface Bugs receipt publishers` heading in versioned project guidance. Check
that the guidance resolves at the audited baseline and that a sample comment's
author metadata matches the expected account. Shared completion also needs the
matching receipt evidence and configured label. Continue to require separate
authority for publishing.

## Review the rendered files

Render the [minimal preview](../examples/maintenance/minimal.toml) and
[configured preview](../examples/maintenance/configured.toml) in separate
disposable checkouts. For the configured preview, create inert text files at the
guidance and hook paths, preserving spaces. All values are fictional. Also render
with each workflow selected alone. In each checkout, verify both
harness entries have valid frontmatter, refer to the same installed workflow
document, and resolve every declared path. Check the files from the consuming
checkout alone and verify every token is substituted or its optional line omitted.

Walk through these decisions with the installed instructions.

| Case | Expected outcome |
| --- | --- |
| Bugs and Chores selection-only, followed by local-only and write-enabled implementation requests. | Selection returns a proposed batch. Local-only implementation checks eligibility and can prepare local changes. The authorized implementation can claim eligible issues and publish after the exact verified union and confirmed cleanup. A changed roster needs a fresh union. Pending CI remains tied to its PR head. |
| Cluster Review and Fix encounters a rename, a review-only head, and a repair whose push result is uncertain. | Group by both rename paths. Retain the review-only head in the union if its source is verified. Reconcile the uncertain push against its exact target before retrying or pursuing an authorized rollback. Keep incomplete inventories and rejected repairs visible. |
| Surface Bugs finds a covering issue and the next audit requests finding writes or separately authorizes receipts. | Verify coverage even on a read-only run. Finding-write authority alone leaves shared completion pending. With separate receipt authority and complete evidence, confirm the receipt before applying the label and read back the label independently. |
| A later Surface Bugs audit reads a receipt and completion label for an earlier sweep. | A valid receipt from the current verified actor counts without project guidance. A listed publisher also counts. A different account, wrong merge, or missing label leaves shared completion pending. |

Use the [maintenance workflows](maintenance-workflows.md), [shared workflow contracts](shared-workflow-contracts.md), [Git source contract](git-source.md), [verification contract](verification.md), and [GitHub operations contract](github-operations.md) as the review references. Run the live discovery and controlled PR history exercises in both harnesses during [Phase 4](https://github.com/dancerdevin/dancerdevcycle/issues/5).

Start the Phase 4 walkthrough from the [Tool Library fixture](../examples/tool-library/)
and expand its profile for the maintenance workflows being exercised.
