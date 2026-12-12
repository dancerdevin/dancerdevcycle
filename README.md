# dancerdevcycle

dancerdevcycle is a versioned source kit for creating project-owned development workflows for Codex and Claude Code.

Guided setup helps you choose workflows, supply your repository's conventions, and review the resulting files before adding them to your project. Your project owns those files and can adapt them as it changes. The kit's source, docs, and examples should give you everything you need to use and improve it.

The first snapshot is documented in the [v0.1 release notes](docs/releases/v0.1.md). For reproducible setup and upgrades, use a release tag and [record the exact commit it resolves to](docs/v0.1-support.md#pin-and-review-an-upgrade).

## Workflows

See the [v0.1 workflow support guide](docs/v0.1-support.md) for the entry points, prerequisites, and verification evidence for that release. Technical Design was added after v0.1. To install it in a project using v0.1, [review the Technical Design scaffold upgrade](docs/issue-to-design.md#adopt-technical-design-from-v01).

- **Issue to design review** · Shape Issue and Issue Preflight establish the work. Use Technical Design when you want to talk through implementation choices, Issue Pipeline to implement and verify, and UX Design Pass to review the built experience.
- **Maintenance** · Bugs and Chores handles a batch of ready issues. Surface Bugs audits merged changes for regressions. Cluster Review and Fix reviews related open pull requests and applies authorized repairs.

See the [issue-to-design workflow contracts](docs/issue-to-design.md), [maintenance workflow contracts](docs/maintenance-workflows.md), and [shared workflow contracts](docs/shared-workflow-contracts.md).

## Project setup

Follow the [guided setup](docs/guided-setup.md) to choose workflows, prepare a version 1 [project profile](docs/project-profile.md), and preview the files for both harnesses. The guide demonstrates the process on the disposable Tool Library fixture.
Use the [scaffold upgrade guide](docs/scaffold-upgrades.md) to record the baseline and review later kit revisions alongside project customizations.
The [template layout and Shape Issue pilot](docs/template-layout.md) show how to turn kit sources into project-owned files.
The [issue-to-design](docs/issue-to-design-templates.md#review-the-installed-files) and [maintenance](docs/maintenance-template-setup.md#review-the-rendered-files) checklists include example profiles and cases to trace through the previews.
The [Git source contract](docs/git-source.md) covers pinned revisions, owned worktrees, and PR unions.
The [GitHub operations contract](docs/github-operations.md) covers shared handoffs and interrupted writes.
The [UX Design Pass capture contract](docs/design-pass-capture.md) covers optional browser setup and evidence for a design review.

## Verification

Workflows use focused local checks chosen by the project. The project owns broader verification through its CI or named manual checks. For example, a UI fix might run the affected component tests locally while CI checks the rest of the app.

See the [Phase 4 verification index](docs/phase-4-verification.md) for the tested harness versions, observed workflow behavior, and remaining exercises.
The [v0.1 clean-clone verification](docs/phase-5-clean-clone.md) records setup and public replay results for the tested revision.

The [v0.1 tracker](https://github.com/dancerdevin/dancerdevcycle/issues/1) records the milestone and the intended first real port.
