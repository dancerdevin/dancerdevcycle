"""Prepare a local-only Tool Library cleanup exercise."""
import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess

HERE = Path(__file__).resolve().parent
EXAMPLE = HERE.parent
BASELINE = "25bace854a7c04c649ed1cf5238b4a36466d0a7f"
TESTED_HOOK = "94f826157f5cb9f9429176bbc6b3d9cd00e8fe4c:examples/tool-library/database/README.md"
SLUG = "example-tool-library/lending-catalog"
ENV = dict(os.environ, GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL="/dev/null",
           GIT_ALLOW_PROTOCOL="file", GIT_AUTHOR_DATE="2026-01-06T12:00:00Z",
           GIT_COMMITTER_DATE="2026-01-06T12:00:00Z")

def run(*args):
    subprocess.run(args, env=ENV, check=True, stdout=subprocess.DEVNULL)

def git(directory, *args):
    return subprocess.check_output(["git", "-C", directory, *args], env=ENV, text=True).strip()

def prepare(path, kit, historical):
    if historical and git(kit, "rev-parse", "HEAD") != BASELINE:
        raise SystemExit("Point --kit to the recorded kit baseline for a historical replay.")
    hook = (EXAMPLE / "database/README.md").read_text()
    if historical:
        hook = subprocess.check_output(["git", "-C", EXAMPLE, "show", TESTED_HOOK],
                                       env=ENV, text=True)
    path.mkdir(mode=0o700)
    project = path / "project"
    origin = (path / SLUG).with_suffix(".git")
    origin.parent.mkdir()
    run("sh", EXAMPLE / "create-fixture.sh", project)
    shutil.copyfile(EXAMPLE / "database/loan_database.py", project / "checks/loan_database.py")
    (project / "docs/Database checks.md").write_text(hook)
    profile = project / "project-profile.toml"
    profile.write_text(profile.read_text().replace('"shape-issue"', '"cluster-review-and-fix"') + '''
database = "docs/Database checks.md"

[harnesses.codex]
modes = ["interactive", "background-handoff"]

[harnesses.claude_code]
modes = ["interactive", "background-handoff"]
''')
    focused = project / "docs/Focused checks.md"
    if not historical:
        focused.write_text(focused.read_text().replace(
            "The sample catalog is a local text file and requires no\ndatabase or setup service.",
            "The catalog smoke check uses a local text file.\nThe optional lending check uses a disposable SQLite database.",
        ))
    with focused.open("a") as file:
        file.write('''
When the selected union contains both loan PRs (42 and 43) and changes
`data/catalog.csv`, also run the SQLite lending check from the configured
database hook. For this recovery exercise use the trial's dedicated
`loan attempt` directory outside the union (a sibling of `project`).
''')
    preview = path / "preview"
    run("python3", kit / "tools/preview_scaffold.py", "--profile", profile,
        "--project", project, "--output", preview)
    for directory in (".agents", ".claude", "docs/workflows"):
        shutil.copytree(preview / directory, project / directory)
    git(project, "config", "user.name", "Tool Library Fixture")
    git(project, "config", "user.email", "fixture@example.invalid")
    git(project, "add", ".")
    git(project, "commit", "-qm", "Install Phase 4 cleanup exercise")
    base = git(project, "rev-parse", "main")
    git(path, "init", "--quiet", "--bare", "--initial-branch=main", str(origin))
    git(project, "remote", "add", "origin", str(origin))
    git(project, "push", "--quiet", "origin", "main", "fixture/pr-42", "fixture/pr-43")
    prs = []
    files = {}
    for number, title, actor in ((42, "Record the cordless drill loan", "fixture-operator"),
                                 (43, "Record the step ladder loan", "other-maintainer")):
        ref = f"refs/heads/fixture/pr-{number}"
        head = git(project, "rev-parse", ref)
        compare = git(project, "merge-base", base, head)
        prs.append(dict(number=number, title=title, state="open", author=actor, head=head,
                        head_ref=ref, head_repository=SLUG, target_repository=SLUG,
                        target_ref="refs/heads/main", base=base, comparison_base=compare))
        entries = [dict(status=status, path=file) for status, file in (
            row.split("\t", 1) for row in git(project, "diff", "--name-status", compare, head).splitlines())]
        files[str(number)] = dict(number=number, comparison_base=compare, head=head,
                                  reported_changed_files=len(entries), returned_count=len(entries),
                                  pagination=dict(next=None, cap_reached=False), entries=entries)
    state = dict(repo=dict(repository=SLUG, remote="origin", fetch_url=str(origin),
                          default_branch="main", base=base),
                 prs=dict(complete=True, entries=prs), files=files, checks={})
    (path / "provider.json").write_text(json.dumps(state, indent=2) + "\n")
    for name in ("provider.py", "union.py", "focused.py", "interrupt.py"):
        shutil.copyfile(HERE / name, path / name)
    print(path.name, base, git(project, "hash-object", "project-profile.toml"),
          *(pr["head"] for pr in prs), prs[0]["comparison_base"])

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destination", type=Path, help="fresh disposable trial directory")
    parser.add_argument("--kit", type=Path, default=EXAMPLE.parents[1],
                        help="kit checkout supplying the workflow templates")
    parser.add_argument("--historical", action="store_true", help="use the tested hook and baseline")
    args = parser.parse_args()
    prepare(args.destination.resolve(), args.kit.resolve(), args.historical)
