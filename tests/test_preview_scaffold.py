import subprocess
import sys
import tempfile
import tomllib
import unittest
from pathlib import Path


KIT = Path(__file__).resolve().parents[1]
ALL_WORKFLOWS = (
    "shape-issue", "issue-preflight", "issue-pipeline", "design-pass",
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

    def preview(self, output, profile=None):
        return subprocess.run(
            [sys.executable, KIT / "tools/preview_scaffold.py", "--project", self.project,
             "--profile", profile or self.profile, "--output", output],
            text=True, capture_output=True, cwd=self.scratch,
        )

    def test_minimal_and_all_workflows_are_repeatable(self):
        minimal = self.scratch / "Minimal preview"
        result = self.preview(minimal)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stderr, "")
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
            self.assertIn("Unconfigured: hooks.browser (design-pass)", result.stderr)
            self.assertNotIn("Unconfigured: hooks.focused", result.stderr)

        self.assertEqual(len(list(full.rglob("*.md"))), 21)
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
            ("focused =", "focus =", "hooks.focus: unknown profile field"),
            ('"docs/Focused checks.md"', '"absent.md"', "hooks.focused: cannot resolve"),
            ('"docs/Focused checks.md"', '"../outside.md"', "hooks.focused: expected a relative"),
            ('"docs/Focused checks.md"', '"escaped.md"', "hooks.focused: 'escaped.md' must resolve"),
        )
        for old, new, diagnostic in cases:
            with self.subTest(new=new):
                output = self.scratch / "invalid"
                profile.write_text(original.replace(old, new))
                result = self.preview(output, profile)
                self.assertNotEqual(result.returncode, 0)
                self.assertIn(diagnostic, result.stderr)
                self.assertFalse(output.exists())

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

        self.assertEqual(result.returncode, 0, result.stderr)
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


if __name__ == "__main__":
    unittest.main()
