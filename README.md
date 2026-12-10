# dancerdevcycle

dancerdevcycle is a versioned source kit for creating project-owned development workflows for Codex and Claude Code. The kit is in development.

The guided setup will help you choose workflows, supply your repository's conventions, and review the resulting files before adding them to your project. Your project owns those files and can adapt them as it changes. The kit's source, docs, and examples should give you everything you need to use and improve it.

## Workflows

- **Issue to design review** · Shape Issue, Issue Preflight, Issue Pipeline, and Design Pass take a request through decisions, readiness, implementation, and a review of the built experience.
- **Maintenance** · Bugs and Chores handles a batch of ready issues. Surface Bugs audits merged changes for regressions. Cluster Review and Fix reviews related open pull requests and applies authorized repairs.

See the [issue-to-design workflow contracts](docs/issue-to-design.md), [maintenance workflow contracts](docs/maintenance-workflows.md), and [shared workflow contracts](docs/shared-workflow-contracts.md).

## Project setup

The [project profile](docs/project-profile.md) records the choices for guided setup in both harnesses. Try the [disposable tool-library fixture](examples/tool-library/README.md) with its version 1 profile.
The [template layout and Shape Issue pilot](docs/template-layout.md) show how to turn kit sources into project-owned files.
The [issue-to-design render guide](docs/issue-to-design-templates.md) includes two reproducible profile previews for all four workflows.
The [Git source contract](docs/git-source.md) covers pinned revisions, owned worktrees, and PR unions.
The [GitHub operations contract](docs/github-operations.md) covers shared handoffs and interrupted writes.
The [Design Pass capture contract](docs/design-pass-capture.md) covers optional browser setup and evidence for a design review.

## Verification

Workflows use focused local checks chosen by the project. The project owns broader verification through its CI or named manual checks. For example, a UI fix might run the affected component tests locally while CI checks the rest of the app.

Track the work toward the first version in the [v0.1 tracker](https://github.com/dancerdevin/dancerdevcycle/issues/1).
