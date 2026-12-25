# Maintenance template setup

Use the [Shape Issue pilot layout](template-layout.md) for these three workflows.

| Workflow ID | Kit source directory |
| --- | --- |
| `bugs-and-chores` | [Bugs and Chores](../templates/bugs-and-chores/) |
| `cluster-review-and-fix` | [Cluster Review and Fix](../templates/cluster-review-and-fix/) |
| `surface-bugs` | [Surface Bugs](../templates/surface-bugs/) |

For each workflow selected in the [version 1 project profile](project-profile.md),
both skills read the same instructions in the consuming project. Those instructions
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

## Map issue holds

Optionally put a mapping like this in the consuming project's versioned
contributor guidance, for example the file named by `guidance.project`.
Use exact existing labels. This leaves the v1 profile unchanged.

```markdown
## Bugs and Chores assessments

- Changed premise → `triage: reassess`
- Consequential decision → `triage: decision`
- Missing prerequisite → `triage: dependency`
```

A mapping describes where to share a reason. It grants no write authority.
The deferred label still excludes an issue from selection. Its presence or
absence alone cannot establish whether a prerequisite or decision is settled.

For a write-enabled implementation with explicit approval for the assessment
and label, use the [issue comment and label checks](github-operations.md#reference-operations).
Keep the approved multiline text intact, for example by sending it from a
file. Recover the exact comment before acting on the label. If someone
removes the label, check what changed and verify restoration authority.
Preserve the original outcome and record any authorized restoration as
a distinct effect. Without a mapping or approval, report the reason locally.

See the [Tool Library replay](issue-holds.md) for a claim that changes
after selection and a comment recovered after a lost reply.

## Review the rendered files

Use the [minimal profile](../examples/maintenance/minimal.toml) and
[configured profile](../examples/maintenance/configured.toml) in separate
disposable checkouts. For the configured profile, create inert text files at the
guidance and hook paths, preserving spaces. All values are fictional. Run the
[guided preview command](guided-setup.md#preview-and-review) for each checkout and
profile. Also preview with each workflow selected alone. Verify that both harness
entries in each preview have valid frontmatter and refer to the same shared workflow
document. Check that the proposed files can work from the consuming checkout alone
and that every token is substituted or its optional line omitted.

For each workflow, [check reviewer independence](independent-review.md)
in both harnesses. Inspect the launch settings and the brief, then try an
unavailable named reviewer.

Walk through these decisions with the installed instructions.

| Case | Expected outcome |
| --- | --- |
| Bugs and Chores selection-only, followed by local-only and write-enabled implementation requests. | Selection returns a proposed batch. Local-only implementation checks eligibility and can prepare local changes. The authorized implementation can claim eligible issues and publish after the exact verified union and confirmed cleanup. A changed roster needs a fresh union. Pending CI remains tied to its PR head. |
| Cluster Review and Fix encounters a rename, a review-only head, and a repair whose push result is uncertain. | Group by both rename paths. Retain the review-only head in the union if its source is verified. Reconcile the uncertain push against its exact target before retrying or pursuing an authorized rollback. Keep incomplete inventories and rejected repairs visible. |
| Surface Bugs finds a covering issue and the next audit requests finding writes or separately authorizes receipts. | Verify coverage even on a read-only run. Finding-write authority alone leaves shared completion pending. With separate receipt authority and complete evidence, confirm the receipt before applying the label and read back the label independently. |
| A later Surface Bugs audit reads a receipt and completion label for an earlier sweep. | A valid receipt from the current verified actor counts without project guidance. A listed publisher also counts. A different account, wrong merge, or missing label leaves shared completion pending. |

Use the [maintenance workflows](maintenance-workflows.md), [shared workflow contracts](shared-workflow-contracts.md), [Git source contract](git-source.md), [verification contract](verification.md), and [GitHub operations contract](github-operations.md) as the review references.

To repeat the [maintenance walkthrough](phase-4-maintenance.md), start with the
[Tool Library fixture](../examples/tool-library/) and add the maintenance workflows to its profile.
Check skill discovery and run the controlled PR scenarios in both Codex and Claude Code.
