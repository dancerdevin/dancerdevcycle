import re
import runpy
import shutil
import subprocess
import sys
import tempfile
import tomllib
import unittest
from pathlib import Path


KIT = Path(__file__).resolve().parents[1]
ALL_WORKFLOWS = (
    "shape-issue", "issue-preflight", "technical-design", "issue-pipeline", "design-pass",
    "bugs-and-chores", "cluster-review-and-fix", "surface-bugs",
)


class PreviewScaffoldTest(unittest.TestCase):
    def setUp(self):
        scratch = tempfile.TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        self.scratch = Path(scratch.name)
        self.project = self.scratch / "Tool Library"
        subprocess.run(
            ["sh", KIT / "examples/tool-library/create-fixture.sh", self.project],
            check=True, capture_output=True,
        )
        self.profile = self.project / "project-profile.toml"

    def preview(self, output, profile=None, project=None, kit=KIT):
        return subprocess.run(
            [sys.executable, kit / "tools/preview_scaffold.py", "--project", project or self.project,
             "--profile", profile or self.profile, "--output", output],
            text=True, capture_output=True, cwd=self.scratch,
        )

    def test_minimal_and_all_workflows_are_repeatable(self):
        minimal = self.scratch / "Minimal preview"
        result = self.preview(minimal)
        self.assertEqual(result.returncode, 0, result.stderr)
        for prefix in ("Unconfigured:", "Untracked:", "Conflict:"):
            self.assertNotIn(prefix, result.stderr)
        workflow = Path("docs/workflows/shape-issue.md")
        self.assertIn("- Project guidance **`AGENTS.md`**", (minimal / workflow).read_text())
        self.assertEqual(len(list(minimal.rglob("*.md"))), 3)

        all_profile = self.scratch / "All workflows.toml"
        selection = ", ".join(f'"{workflow}"' for workflow in ALL_WORKFLOWS)
        all_profile.write_text(self.profile.read_text().replace('"shape-issue"', selection))
        full = self.scratch / "full"
        repeat = self.scratch / "repeat"
        for output in (full, repeat):
            result = self.preview(output, all_profile)
            self.assertEqual(result.returncode, 0, result.stderr)
            notices = [line.split()[1] for line in result.stderr.splitlines()
                       if line.startswith("Unconfigured: ")]
            self.assertCountEqual(notices, (
                "github.labels.bug", "github.labels.chore", "github.labels.deferred",
                "github.labels.sweep_complete", "hooks.browser", "hooks.database",
                "hooks.hosted", "hooks.manual",
            ))

        self.assertEqual(len(list(full.rglob("*.md"))), 24)
        subprocess.run(["git", "diff", "--no-index", "--", full, repeat], check=True)
        for workflow_id in ALL_WORKFLOWS:
            shared = full / f"docs/workflows/{workflow_id}.md"
            for harness in (".agents", ".claude"):
                entry = full / harness / "skills" / workflow_id / "SKILL.md"
                text = entry.read_text()
                self.assertTrue(text.startswith(f"---\nname: {workflow_id}\ndescription: "))
                self.assertIn(f"](../../../docs/workflows/{workflow_id}.md)", text)
                linked_workflow = entry.parent / f"../../../docs/workflows/{workflow_id}.md"
                self.assertEqual(linked_workflow.resolve(), shared)
                self.assertIn("Supported modes **`interactive`**", text)
                self.assertNotIn("{{", text)
            self.assertNotIn("{{", shared.read_text())
        pipeline = full / "docs/workflows/issue-pipeline.md"
        self.assertIn("- Focused check procedure **`docs/Focused checks.md`**", pipeline.read_text())
        status = subprocess.check_output(["git", "-C", self.project, "status", "--short"], text=True)
        self.assertEqual(status, "")

    def test_standalone_workflows_include_operation_recovery(self):
        for workflow in ALL_WORKFLOWS:
            with self.subTest(workflow=workflow):
                profile = self.scratch / f"{workflow}.toml"
                profile.write_text(self.profile.read_text().replace("shape-issue", workflow))
                output = self.scratch / workflow
                result = self.preview(output, profile)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(len(list(output.rglob("*.md"))), 3)
                guide = (output / f"docs/workflows/{workflow}.md").read_text()
                text = " ".join(guide.split())
                self.assertIn("Before reserving work", text)
                self.assertIn("before dispatch", text)
                self.assertIn("stopped with unknown effect", text)
                self.assertIn("retry count across restarts", text)
                self.assertIn("partial report", text)
                self.assertIn("original owner", text)
                self.assertIn("stopped owner", text)
                self.assertIn("regression source", text)
                self.assertIn("result and closeout", text)
                self.assertIn("parent and child", text)
                self.assertIn("earlier evidence gaps", text)
                if workflow in ("bugs-and-chores", "issue-pipeline"):
                    self.assertLess(text.index("exact branch"), text.index("## Claim"))

    def test_focused_evidence_survives_standalone_install_without_a_hook(self):
        # Missing configuration is itself a case the installed guide must handle.
        profile = self.profile.read_text().split("[hooks]")[0]
        for workflow in ("issue-pipeline", "design-pass", "bugs-and-chores",
                         "cluster-review-and-fix", "surface-bugs"):
            with self.subTest(workflow=workflow):
                self.profile.write_text(profile.replace("shape-issue", workflow))
                output = self.scratch / workflow
                result = self.preview(output)
                self.assertEqual(result.returncode, 0, result.stderr)
                guide = (output / f"docs/workflows/{workflow}.md").read_text()
                self.assertNotIn("Focused check procedure **", guide)
                text = " ".join(guide.split())
                for rule in ("capture result", "explicitly selects none",
                             "producer exit", "--literal-pathspecs", "final source confirmation",
                             "before truncation", "omitted", "repair-entry revision"):
                    self.assertTrue(rule in text, f"{workflow} missing {rule!r}")

    def test_standalone_batch_keeps_hold_rules_with_or_without_guidance(self):
        base = self.profile.read_text().replace("shape-issue", "bugs-and-chores")
        for configured in (False, True):
            with self.subTest(configured=configured):
                profile = base if configured else base.split("[guidance]")[0]
                self.profile.write_text(profile)
                output = self.scratch / str(configured)
                result = self.preview(output)
                self.assertEqual(result.returncode, 0, result.stderr)
                guide = (output / "docs/workflows/bugs-and-chores.md").read_text()
                self.assertEqual("Project guidance **" in guide, configured)
                self.assertIn("Claim convention **`none`**", guide)
                self.assertNotIn("Deferred issue label **", guide)
                text = " ".join(guide.split())
                for rule in ("explicit restrictions", "every bundled member",
                             "before each claim", "next independent unit",
                             "Changed premise", "Consequential decision",
                             "Missing prerequisite", "Another claim", "Insufficient time",
                             "keep the reason local", "multiline body", "label separately"):
                    self.assertTrue(rule in text, f"Missing batch rule {rule!r}")

    def test_standalone_hosted_follow_up_with_and_without_a_hook(self):
        section = None
        for workflow in ("bugs-and-chores", "issue-pipeline", "cluster-review-and-fix",
                         "surface-bugs", "design-pass"):
            for configured in (False, True):
                with self.subTest(workflow=workflow, configured=configured):
                    profile = self.scratch / "hosted.toml"
                    hook = 'hosted = "docs/Hosted checks.md"\n' if configured else ""
                    (self.project / "docs/Hosted checks.md").write_text("Check both jobs.")
                    profile.write_text(self.profile.read_text().replace("shape-issue", workflow)
                                       + "\n" + hook)
                    output = self.scratch / f"{workflow}-{configured}"
                    result = self.preview(output, profile)
                    self.assertEqual(result.returncode, 0, result.stderr)
                    guide = (output / f"docs/workflows/{workflow}.md").read_text()
                    title = "## Identify the current hosted checks"
                    if workflow == "design-pass":
                        self.assertNotIn(title, guide)
                        continue
                    self.assertEqual("Hosted check procedure **" in guide, configured)
                    self.assertEqual(guide.count(title), 1, "missing or repeated CI procedure")
                    current = " ".join(guide.split(title)[1].split("\n## ")[0].split())
                    if section is None:
                        section = current
                    self.assertEqual(current, section)
                    for rule in ("all pages", "partial rerun", "provider confirms",
                                 "remaining time", "next observation", "acknowledgement"):
                        self.assertIn(rule, current)
                    self.assertEqual("original verified publication" in " ".join(guide.split()),
                                     workflow in ("bugs-and-chores", "issue-pipeline"))

    def test_standalone_publication_recovery_and_scope(self):
        recovery = {}
        for workflow in ("bugs-and-chores", "issue-pipeline", "surface-bugs"):
            with self.subTest(workflow=workflow):
                profile = self.scratch / f"{workflow}.toml"
                profile.write_text(self.profile.read_text().replace("shape-issue", workflow))
                output = self.scratch / workflow
                result = self.preview(output, profile)
                self.assertEqual(result.returncode, 0, result.stderr)
                guide = (output / f"docs/workflows/{workflow}.md").read_text()
                title = "## Reconcile branch and PR publication"
                if workflow == "surface-bugs":
                    self.assertNotIn(title, guide)
                    continue
                self.assertEqual(guide.count(title), 1, "missing or repeated publication rules")
                section = guide.split(title)[1].split("\n## ")[0]
                recovery[workflow] = " ".join(section.split())
                for rule in ("open, closed and merged", "conflicting ID",
                             "complete empty listing", "branch deletion",
                             "retired unverified", "suppress replay"):
                    self.assertIn(rule, recovery[workflow])
                text = " ".join(guide.split())
                if workflow == "issue-pipeline":
                    self.assertIn("PR publication requires explicit authority", text)
                else:
                    for rule in ("exclusive paths", "shared dependencies",
                                 "full claim", "one-head union"):
                        self.assertTrue(rule in text, f"Missing batch rule {rule!r}")
        if len(recovery) == 2:
            self.assertEqual(recovery["bugs-and-chores"], recovery["issue-pipeline"])

    def test_standalone_cluster_recovers_push_group_and_comments_separately(self):
        workflow = "cluster-review-and-fix"
        self.profile.write_text(self.profile.read_text().replace("shape-issue", workflow))
        output = self.scratch / "repair"
        result = self.preview(output)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(len(list(output.rglob("*.md"))), 3)
        guide = (output / f"docs/workflows/{workflow}.md").read_text()
        text = " ".join(guide.split())
        for rule in ("short page", "transitive", "singleton", "exact prescription",
                     "original attempt", "expected replacement", "sibling moves",
                     "recompose", "even if integration passes", "defer the final verdict",
                     "last verified revision", "own claim", "confirmed comments"):
            self.assertTrue(rule in text, f"Missing cluster recovery rule {rule!r}")
        for folder in (".agents", ".claude"):
            entry = output / folder / "skills" / workflow / "SKILL.md"
            self.assertIn(f"../../../docs/workflows/{workflow}.md", entry.read_text())

    def test_standalone_sweep_retains_partial_publication_rules(self):
        base = self.profile.read_text().replace("shape-issue", "surface-bugs")
        for label in ("", "sweep complete"):
            with self.subTest(label=label):
                mapping = f'\n[github.labels]\nsweep_complete = "{label}"\n' if label else ""
                self.profile.write_text(base + mapping)
                output = self.scratch / (label or "no-label")
                result = self.preview(output)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(len(list(output.rglob("*.md"))), 3)
                guide = (output / "docs/workflows/surface-bugs.md").read_text()
                self.assertEqual("Sweep completion label **" in guide, bool(label))
                text = " ".join(guide.split())
                for rule in ("oldest pending and oldest eligible", "no batch or completion credit",
                             "ordered cohort", "zero findings", "invalidate publication readiness",
                             "unstarted", "stale read", "Never repeat a confirmed comment",
                             "operator", "unswept", "original partial result"):
                    self.assertTrue(rule in text, f"Missing sweep rule {rule!r}")

    def test_standalone_reviews_require_a_fresh_context(self):
        for workflow in ("issue-pipeline", "bugs-and-chores", "cluster-review-and-fix", "surface-bugs"):
            profile = self.scratch / f"{workflow}.toml"
            profile.write_text(self.profile.read_text().replace("shape-issue", workflow))
            output = self.scratch / workflow
            result = self.preview(output, profile)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(len(list(output.rglob("*.md"))), 3)
            for harness, launch in ((".agents", 'fork_turns="none"'), (".claude", "fresh Claude Code subagent")):
                with self.subTest(workflow=workflow, harness=harness):
                    entry = output / harness / "skills" / workflow / "SKILL.md"
                    text = " ".join(entry.read_text().split())
                    self.assertIn("reviewer **`default`**", text)
                    self.assertIn(launch, text)
                    self.assertIn("without inherited conversation history", text)
                    self.assertIn("launcher verify the actual reviewer and history settings", text)
                    self.assertIn("leave the review pending", text)

    def test_technical_design_is_opt_in(self):
        for selection in (("technical-design",), ("issue-preflight", "issue-pipeline", "design-pass")):
            with self.subTest(workflows=selection):
                profile = self.scratch / "selected.toml"
                workflows = ", ".join(f'"{workflow}"' for workflow in selection)
                profile.write_text(self.profile.read_text().replace('"shape-issue"', workflows))
                output = self.scratch / selection[0]
                result = self.preview(output, profile)
                self.assertEqual(result.returncode, 0, result.stderr)
                paths = {path.relative_to(output).as_posix() for path in output.rglob("*.md")}
                expected = {f"docs/workflows/{workflow}.md" for workflow in selection}
                expected.update(
                    f"{harness}/skills/{workflow}/SKILL.md"
                    for harness in (".agents", ".claude")
                    for workflow in selection
                )
                self.assertEqual(paths, expected)

    def test_configured_profiles_preserve_harness_values_and_project_references(self):
        for name in ("issue-to-design", "maintenance"):
            profile = KIT / f"examples/{name}/configured.toml"
            settings = tomllib.loads(profile.read_text())
            for reference in (*settings["hooks"].values(), *settings["guidance"].values()):
                file = self.project / reference
                file.parent.mkdir(parents=True, exist_ok=True)
                file.touch()
            result = self.preview(self.scratch / name, profile)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertNotIn("Unconfigured: hooks.", result.stderr)

        lifecycle = self.scratch / "issue-to-design"
        for harness, reader, modes in (
            (".agents", "catalog-fresh-reader", "`interactive`, `background-handoff`"),
            (".claude", "claude-catalog-fresh-reader", "`background-handoff`, `interactive`"),
        ):
            entry = (lifecycle / harness / "skills/design-pass/SKILL.md").read_text()
            self.assertIn(f"**`{reader}`**", entry)
            self.assertIn(f"Supported modes **{modes}**", entry)
        design = (lifecycle / "docs/workflows/design-pass.md").read_text()
        self.assertIn("- Browser capture procedure **`docs/Build and browser.md`**", design)
        audit = (self.scratch / "maintenance/docs/workflows/surface-bugs.md").read_text()
        self.assertIn("- Sweep completion label **`audit: complete`**", audit)

    def test_invalid_profile_never_creates_preview(self):
        profile = self.scratch / "bad.toml"
        escaped = self.scratch / "outside.md"
        escaped.touch()
        (self.project / "escaped.md").symlink_to(escaped)
        original = self.profile.read_text()
        cases = (
            ("version = 1", "version = true", "version: expected int"),
            ('"shape-issue"', '"shape-issue", "shape-issue"', "workflows: duplicate value"),
            ('"shape-issue"', '"shape-issues"', "workflows: unsupported value"),
            ('base_branch = "main"', 'base_branch = "bad branch"', "repository.base_branch:"),
            ('base_branch = "main"', 'base_branch = "HEAD"', "repository.base_branch:"),
            ('base_branch = "main"', 'base_branch = "@{-1}"', "repository.base_branch:"),
            ("focused =", "focus =", "hooks.focus: unknown profile field"),
            ('"docs/Focused checks.md"', '"absent.md"', "hooks.focused: cannot resolve"),
            ('"docs/Focused checks.md"', '"../outside.md"', "hooks.focused: expected a relative"),
            ('"docs/Focused checks.md"', '"escaped.md"', "hooks.focused: 'escaped.md' must resolve"),
        )
        for index, (old, new, diagnostic) in enumerate(cases):
            with self.subTest(new=new):
                output = self.scratch / f"invalid-{index}"
                profile.write_text(original.replace(old, new))
                result = self.preview(output, profile)
                self.assertNotEqual(result.returncode, 0)
                self.assertIn(diagnostic, result.stderr)
                self.assertFalse(output.exists())

    def test_project_must_be_the_root_of_a_git_worktree(self):
        profile = self.scratch / "no-references.toml"
        profile.write_text(self.profile.read_text().split("[guidance]")[0])
        plain = self.scratch / "not a checkout"
        plain.mkdir()
        for project in (plain, self.project / "docs"):
            with self.subTest(project=project):
                output = self.scratch / f"invalid-{project.name}"
                result = self.preview(output, profile, project)
                self.assertNotEqual(result.returncode, 0)
                self.assertIn("--project must point to the root of a Git worktree", result.stderr)
                self.assertFalse(output.exists())

    def test_git_metadata_is_rejected_as_a_reference(self):
        profile = self.scratch / "metadata.toml"
        (self.project / "config-link").symlink_to(".git/config")
        for path in (".git/config", "config-link"):
            with self.subTest(path=path):
                output = self.scratch / f"metadata-{path.replace('/', '-')}"
                profile.write_text(self.profile.read_text().replace('"AGENTS.md"', f'"{path}"'))
                result = self.preview(output, profile)
                self.assertNotEqual(result.returncode, 0)
                self.assertIn("guidance.project: Git metadata", result.stderr)
                self.assertFalse(output.exists())

    def test_untracked_reference_is_reported_without_blocking_preview(self):
        profile = self.scratch / "new-guidance.toml"
        draft = self.project / "New [project] guidance.md"
        draft.touch()
        profile.write_text(self.profile.read_text().replace("AGENTS.md", draft.name))

        result = self.preview(self.scratch / "untracked", profile)

        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn(f"Untracked: guidance.project: {draft.name!r}", result.stderr)
        subprocess.run(["git", "-C", self.project, "add", "--", draft.name], check=True)
        result = self.preview(self.scratch / "tracked", profile)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertNotIn("Untracked: guidance.project:", result.stderr)

    def test_modified_kit_source_warns_about_revision(self):
        kit = self.scratch / "kit"
        shutil.copytree(KIT / "templates", kit / "templates")
        (kit / "tools").mkdir()
        shutil.copyfile(KIT / "tools/preview_scaffold.py", kit / "tools/preview_scaffold.py")
        subprocess.run(["git", "init", "--quiet", "--template=", kit], check=True)
        subprocess.run(["git", "-C", kit, "add", "--", "templates", "tools"], check=True)
        subprocess.run(
            ["git", "-C", kit, "-c", "user.name=Scaffold Test", "-c", "user.email=test@example.invalid",
             "commit", "--quiet", "--no-gpg-sign", "-m", "Pin scaffold sources"], check=True,
        )
        warning = "kit templates or helper may differ from the checked-out revision"
        result = self.preview(self.scratch / "clean kit", kit=kit)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertNotIn(warning, result.stderr)

        source = kit / "templates/shape-issue/workflow.md.tmpl"
        with source.open("a") as template:
            template.write("\nLocal draft.\n")
        result = self.preview(self.scratch / "dirty kit", kit=kit)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn(warning, result.stderr)

    def test_conflicts_are_reported_and_project_files_are_preserved(self):
        existing = self.project / "docs/workflows/shape-issue.md"
        existing.parent.mkdir()
        existing.write_text("My shared instructions\n")
        blocker = self.project / ".agents"
        blocker.write_text("My project file\n")
        dangling = self.project / ".claude"
        dangling.symlink_to(self.scratch / "elsewhere")
        output = self.scratch / "conflicts"

        result = self.preview(output)

        self.assertEqual(result.returncode, 3, result.stderr)
        for path in ("docs/workflows/shape-issue.md", ".agents/skills/shape-issue/SKILL.md",
                     ".claude/skills/shape-issue/SKILL.md"):
            self.assertIn(f"Conflict: {path}:", result.stderr)
            self.assertTrue((output / path).is_file())
        self.assertEqual(existing.read_text(), "My shared instructions\n")
        self.assertEqual(blocker.read_text(), "My project file\n")
        self.assertEqual(dangling.readlink(), self.scratch / "elsewhere")

    def test_output_must_be_new_and_outside_project(self):
        existing = self.scratch / "existing"
        existing.mkdir()
        for output, diagnostic in (
            (self.project / "preview", "--output must be outside"),
            (existing, "--output already exists"),
        ):
            with self.subTest(output=output):
                result = self.preview(output)
                self.assertNotEqual(result.returncode, 0)
                self.assertIn(diagnostic, result.stderr)
        self.assertFalse((self.project / "preview").exists())
        self.assertEqual(list(existing.iterdir()), [])


class TemplateMappingTest(unittest.TestCase):
    def test_documented_optional_lines_match_the_helper(self):
        documented = {}
        for name in ("template-layout", "issue-to-design-templates", "maintenance-template-setup"):
            doc = (KIT / f"docs/{name}.md").read_text()
            rows = re.findall(
                r"^\| `\{\{([A-Z_]+_LINE)\}\}` \| `([^`]+)`, labeled \*\*(.+)\*\* \|$", doc, re.M
            )
            for token, field, label in rows:
                self.assertNotIn(token, documented)
                documented[token] = field, label
        helper = runpy.run_path(str(KIT / "tools/preview_scaffold.py"))
        self.assertEqual(documented, helper["OPTIONAL_LINES"])


if __name__ == "__main__":
    unittest.main()
