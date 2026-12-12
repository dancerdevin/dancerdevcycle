# Project profile

The project profile is a versioned TOML file owned by the project. Use it during guided
setup to select workflows and apply the same repository conventions to Codex and Claude
Code. Keep it in Git so another clone can reproduce those choices. Review generated files
before adding them to the project and use ordinary Git review for later changes. Installed
workflows use their project guidance and adapters without loading the profile at runtime.

See the [fictional tool-library profile](../examples/tool-library/project-profile.toml)
and the [shared workflow contracts](shared-workflow-contracts.md).

## Project and workflow selection

| Field | Values and defaults |
| --- | --- |
| `version` | Required integer. Use `1` for the format defined here. The format version is separate from the kit release. |
| `repository.slug` | Required GitHub `owner/repo` on `github.com`. Use two nonempty name segments with no URL, whitespace, or surrounding slashes. Verify the identity against GitHub and the checkout before using it. |
| `repository.base_branch` | Required literal Git branch name, such as `main` or `release/current`. Use a bare branch name that is valid under `refs/heads/`. Verify it exists in the configured repository before use. |
| `repository.branch_prefix` | Optional string, default `issue-`. Name issue branches `<prefix><issue-number>-<slug>`, with a positive issue number and a nonempty lowercase slug using letters, digits, and hyphens. Validate the resulting Git branch name and check for an existing branch before use. A project can use `work/issue-` for names such as `work/issue-42-catalog-filter`. The [Git source contract](git-source.md) covers operational refs and worktree ownership. |
| `workflows` | Required nonempty list of distinct workflow IDs from the list below. Guided setup installs the selected workflows for both harnesses. Workflows can hand off to the next stage when it is installed. Otherwise, retain the same handoff evidence for the user. |

Supported workflow IDs are `shape-issue`, `issue-preflight`, `technical-design`,
`issue-pipeline`, `design-pass` (UX Design Pass), `bugs-and-chores`, `surface-bugs`,
and `cluster-review-and-fix`.

## Labels, claims, and guidance

Omit `github.claims` or set it to `"none"` to skip creating new claims. Set it to
`"assignment"` to use GitHub issue assignments for claims where the workflow and the run
both permit them. Existing assignees and linked work still matter when checking eligibility.

The optional `[github.labels]` table maps the following roles to exact existing label
names. Verify configured labels before the operation that depends on them.

| Key | Purpose |
| --- | --- |
| `bug` | Identify bug issues for maintenance selection or filing. |
| `chore` | Identify chore issues for maintenance selection or filing. |
| `deferred` | Identify issues to exclude from maintenance selection because they are deferred. |
| `sweep_complete` | Mark a completed Surface Bugs audit after confirming its receipt. Shared completion requires this mapping and a confirmed receipt. |

Omitted mappings leave those label operations unconfigured. Use other verified evidence
for eligibility where the workflow allows it. Report a missing mapping when a requested
operation depends on it. Profile settings describe the project's conventions. Each
invocation and target still determines write authority, including for claims, issue
filings, and shared receipts.

The optional `[guidance]` table takes repository-relative file paths in `project`,
`testing`, and `design` for contributor rules, verification policy, and design standards.
An omitted key adds no profile-directed guidance for that area. Continue to follow the
project instructions the harness loads through its normal mechanisms.

## Harness roles and continuation

Configure Codex under `[harnesses.codex]` and Claude Code under `[harnesses.claude_code]`.
The optional `modes` list accepts one or more distinct values. It defaults to `["interactive"]`.
Include `"interactive"` for a foreground workflow that can ask the user and record an
answer. Include `"background-handoff"` when the project's harness setup can return a
resumable handoff for a foreground decision. That handoff carries the outstanding question,
choices, and verified source or worktree identity. Resume from the recorded answer after
rechecking source and ownership. Unavailable continuation keeps the affected work paused.

Use the optional `roles` table within each harness to map these shared roles.

| Role | Responsibility |
| --- | --- |
| `coordinator` | Own the workflow, its decisions, the accepted plan, and the handoff. |
| `implementer` | Carry out the approved change within its scope. |
| `reviewer` | Independently assess the plan, code, or repair as required. |
| `fresh_reader` | Read UX Design Pass evidence with only the persona, task, and captures. |

Each role value is a nonempty harness-specific agent reference or `"default"`. An omitted
role also uses the harness's default agent and model selection for that role. Use a named
reference when the project supplies a particular harness configuration. Resolve configured
references in the chosen harness. An unresolved reference leaves the affected role
unavailable. A default still has to satisfy independent review or fresh-context
requirements where the workflow calls for them. For example, a project can set
`harnesses.codex.roles.reviewer` to `"default"` and `harnesses.claude_code.roles.reviewer`
to a project-defined `"catalog-reviewer"`.

### Example harness settings

For a configured preview, add these tables to a profile that leaves the
Claude Code settings at their defaults. The pilot renders the coordinator
reference and both modes in order. Before a live run, use a coordinator
configured in Claude Code and confirm that the harness supports the
background handoff mode.

```toml
[harnesses.claude_code]
modes = ["interactive", "background-handoff"]

[harnesses.claude_code.roles]
coordinator = "catalog-coordinator"
```

## Project-owned hooks and optional capabilities

Use the optional `[hooks]` table to point to project-owned entry files. Each value is a
repository-relative path to a versioned adapter or instructions, as specified by the
corresponding operation contract. Keep runner commands, environment setup, CI provider
details, and database lifecycle in those hooks and the project's guidance.

| Key | What it supplies |
| --- | --- |
| `focused` | Select and run scoped local checks, including project-required guards. |
| `hosted` | Observe the project's required hosted checks for the exact PR revision. |
| `manual` | Name operator-run checks and describe how to record their evidence. |
| `database` | Provide optional isolated database setup and cleanup for applicable checks. |
| `browser` | Provide the project setup and capture procedure under the [UX Design Pass capture contract](design-pass-capture.md). |

Omit an unused optional hook. For example, a project without a test database omits
`database`. An enabled workflow can still encounter unavailable capabilities.
UX Design Pass reports missing capture support if `browser` is omitted. Missing required
evidence stays unverified. A missing or broken `focused` hook never means that zero checks apply.
That outcome requires an explicit determination from the project's verification policy.
A failed selector or unavailable hosted check never starts a full local run. Broader
verification stays with hosted CI or an explicit operator action.

## Review the profile during setup

Check the TOML and supported format version, then report invalid or unknown keys by dotted
field name. Verify declared guidance and hook references from the consuming Git worktree root.
Paths are nonempty relative file paths inside that checkout. Reject absolute paths, parent
traversal, references to `.git` metadata, and paths that resolve outside the checkout. Warn
when a referenced file is untracked. Treat spaces as part of a path. For example,
resolve `docs/Focused checks.md` under a clone at `/tmp/Tool Library/lending-catalog` and
pass the resolved path as one argument when a tool needs it. Validate references without
running hooks. Verify project binding, relevant remote labels, and applicable capabilities
before the workflow operation that uses them.

| Input | Setup or run disposition |
| --- | --- |
| `repository.base_branch` absent | Required field missing. Supply the project's intended base branch before installing. |
| `workflows = ["issue-pipline"]` | Unknown workflow ID. Report the field and value before installing. |
| `hooks.focused = "../checks.sh"` | Invalid path. Report that the hook must resolve inside the consuming checkout. |
| A declared hook file is missing | Report the bad reference during setup. If it disappears later, report that the configured hook is unavailable and keep required evidence unverified. |
| `hooks.database` absent in a project with no test database | Optional capability omitted. Skip database setup. |
| `hooks.hosted` absent when a PR requires a hosted result | Hosted hook unconfigured and required evidence unverified. Retain the gap in the handoff. |
