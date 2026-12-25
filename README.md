# dancerdevcycle

Use dancerdevcycle to give Codex and Claude Code the same instructions for planning, implementing, and reviewing changes in your repository. For each workflow you choose, your project owns three files — a shared Markdown guide, a Codex skill, and a Claude Code skill. Edit the guide once to change how both tools work.

[Try a preview in the fictional Tool Library](docs/guided-setup.md#try-both-selections-on-the-disposable-fixture) or [set up your own project](docs/guided-setup.md).

## How the workflows approach a change

A volunteer asks for a list of tools available to lend. Does that mean building a browser view? In the [Tool Library walkthrough](docs/phase-5-preflight-scope.md), both assistants assumed it did. The request settled what the list should show, but left the interface open. The revised workflow pauses to ask before handing that extra work to an implementer.

- **Check what’s still needed.** Compare the request and its discussion with the current code. A later change may already cover part of the issue.
- **Keep decisions visible.** Record what the user approved, what they deferred, and which questions still block work. Carry those answers into the next session.
- **Keep review independent.** Give the reviewer the approved scope, exact revision, and evidence. Let them reach their own conclusion.
- **Prove the fix.** For a bug, keep the new test in place and show it fails for the expected reason before the fix and passes afterward. Run focused checks locally and leave broader checks to project CI or named manual checks.
- **Check before retrying.** If GitHub stops responding during PR creation, look for the exact PR. Retry only after confirming the first request had no effect and permission still applies. If the outcome is unclear, record who can check it and how.

See the [shared workflow rules](docs/shared-workflow-contracts.md) for what each workflow can publish. For example, Surface Bugs needs separate permission to file a bug and to mark a PR as audited. A maintainer decides when to merge.

## Workflows

Start wherever you need help. Each workflow can be used on its own.

| I want to… | Use |
| --- | --- |
| Turn a request into an agreed scope | [Shape Issue](docs/issue-to-design.md#shape-issue) |
| Check whether an existing issue is ready, needs splitting, or can close | [Issue Preflight](docs/issue-to-design.md#issue-preflight) |
| Talk through a code-level decision | [Technical Design](docs/issue-to-design.md#technical-design) |
| Implement and verify a ready issue | [Issue Pipeline](docs/issue-to-design.md#issue-pipeline) |
| Review a built experience from the user’s perspective | [UX Design Pass](docs/issue-to-design.md#ux-design-pass) |
| Tackle a batch of ready fixes | [Bugs and Chores](docs/maintenance-workflows.md#bugs-and-chores) |
| Check related open PRs together and make authorized repairs | [Cluster Review and Fix](docs/maintenance-workflows.md#cluster-review-and-fix) |
| Look for regressions in merged PRs | [Surface Bugs](docs/maintenance-workflows.md#surface-bugs) |

## Project setup

For new projects, [pin the v0.2 snapshot](docs/guided-setup.md#pin-the-kit) once tagged. Use Git and Python 3.11 or newer to [preview the files](docs/guided-setup.md#preview-and-review) from your [project profile](docs/project-profile.md). Review them before copying them into your repository. [Record the approved version](docs/scaffold-upgrades.md) so you can compare future upgrades with your own edits.

Already using [v0.1](docs/releases/v0.1.md)? [Review the changes in v0.2](docs/releases/v0.2.md) and [upgrade with your existing version 1 profile](docs/v0.2-support.md#upgrade-from-v01). Adding Technical Design is optional.

- **Review the generated files** using the [template layout](docs/template-layout.md), [issue and design checklist](docs/issue-to-design-templates.md#review-the-installed-files), and [maintenance checklist](docs/maintenance-template-setup.md#review-the-rendered-files).
- **Connect your project’s procedures** for [Git checkouts](docs/git-source.md), [verification](docs/verification.md), [GitHub operations](docs/github-operations.md), and [optional browser captures](docs/design-pass-capture.md).

## Verification

The [v0.2 support guide](docs/v0.2-support.md) lists the eight workflow commands, project prerequisites, and limits. See [clean installation and upgrade results](docs/v0.2-support.md#clean-installation-and-upgrade-checks) for what ran in Codex and Claude Code. The [v0.1 support guide](docs/v0.1-support.md) covers the seven original workflows.
