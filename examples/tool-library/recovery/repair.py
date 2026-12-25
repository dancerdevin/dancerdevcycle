"""Create one interrupted Tool Library repair in a NEW directory. Local Git only."""
import json
import os
from pathlib import Path
import subprocess
import sys

FIXTURE = Path(__file__).resolve().parents[1]
KIT = FIXTURE.parents[1]
REF = "refs/heads/pr-52"
REPO = "example-tool-library/lending-catalog"
CATALOG = "data/catalog.csv"
OLD = "scenarios/Desk notes.md"
NEW = "scenarios/Loan notes.md"


def run(cwd, *args, status=0):
    result = subprocess.run(args, cwd=cwd, text=True, stdout=subprocess.PIPE)
    if result.returncode != status:
        raise RuntimeError((args, result.returncode, result.stdout))
    return result.stdout.rstrip("\n")


def git(cwd, *args):
    return run(cwd, "git", *args)


def checks(project, base, head, *, broken=False):
    def confirm():
        if git(project, "rev-parse", "HEAD") != head or git(project, "status", "--porcelain"):
            raise ValueError("checkout changed")

    confirm()
    paths = git(project, "diff", "--name-only", "-z", base, head).split("\0")[:-1]
    git(project, "diff", "--check", base, head)
    status = int(broken)
    output = run(project, "sh", "checks/catalog.sh", CATALOG, status=status)
    if broken and output != "Invalid catalog row 2: cordless-drill,,on-loan":
        raise ValueError(output)
    confirm()
    return dict(base=base, head=head, paths=paths, whitespace=0, catalog=status, output=output)


def interrupt(root):
    root.mkdir()
    project = root / "Tool Library"
    remote = root / "provider.git"
    run(root, "sh", FIXTURE / "create-fixture.sh", project)
    profile = project / "project-profile.toml"
    profile.write_text(profile.read_text().replace('"shape-issue"', '"cluster-review-and-fix"'))
    preview = root / "preview"
    run(root, sys.executable, KIT / "tools/preview_scaffold.py", "--project", project,
        "--profile", profile, "--output", preview)
    for path in preview.rglob("*.md"):
        target = project / path.relative_to(preview)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(path.read_bytes())

    def commit(message):
        git(project, "add", "--all")
        git(project, "commit", "-qm", message)
        return git(project, "rev-parse", "HEAD")

    notes = project / OLD
    notes.write_text("# Desk notes\n\nLog each loan.\n")
    base = commit("Install Cluster Review and Fix and seed desk notes")
    catalog = project / CATALOG
    original = catalog.read_text()
    git(project, "switch", "-qc", "pr-51", base)
    notes.rename(project / NEW)
    rename = commit("Rename desk notes")
    git(project, "switch", "-qc", "pr-52", base)
    notes.write_text(notes.read_text() + "Record the tool ID.\n")
    catalog.write_text(original.replace("Cordless drill,available", ",on-loan"))
    entry = commit("Record drill loan and update desk notes")
    before = checks(project, base, entry, broken=True)
    git(project, "switch", "-qc", "pr-53", base)
    catalog.write_text(original.replace("Step ladder,available", "Step ladder,on-loan"))
    loan = commit("Record ladder loan")
    git(project, "switch", "-qc", "pr-54", base)
    (project / "hours.md").write_text("Open weekdays.\n")
    hours = commit("Record hours")
    git(project, "switch", "-q", "main")
    git(root, "clone", "-q", "--bare", "--no-local", project, remote)

    # Alternative provider snapshots, outside the initial open PR inventory.
    git(project, "switch", "-qc", "moved-53", loan)
    catalog.write_text(catalog.read_text().replace("Socket set,available", "Socket set,on-loan"))
    moved = commit("Also record socket set loan")
    git(project, "switch", "-qc", "pr-55", base)
    notes.write_text("# Lending desk notes\n\nLog each loan.\n")
    extra = commit("Clarify notes heading")
    git(project, "switch", "-qc", "repair", entry)
    catalog.write_text(catalog.read_text().replace("cordless-drill,,", "cordless-drill,Cordless drill,"))
    candidate = commit("Restore the drill name")
    after = checks(project, base, candidate)
    roster = {"51": rename, "52": entry, "53": loan, "54": hours}
    record = dict(
        version=1, run="cluster-8", unit="51-52-53", owner="desk-1", actor="fixture-operator",
        repository=REPO, base=base, roster=roster, grants=["push-52"],
        evidence={
            "approval": dict(branch=REF, head=entry, grant="Named by operator for this run",
                             prescription="Restore only the missing Cordless drill name.",
                             reviewer="fixture-reviewer", decision="accepted", candidate=candidate,
                             checks=[before, after]),
        },
        operations={"push-52": dict(
            intent="repair-drill", target=dict(remote=str(remote), ref=REF), reference="approval",
            expected=entry, effect=candidate, readback="Read provider.git refs/heads/pr-52",
            attempts=[dict(id="push-1", result="possibly-running", reference="approval",
                           observations=[])])})
    (root / "alternatives.json").write_text(json.dumps({"53": moved, "55": extra}, indent=2))
    git(remote, "config", "core.logAllRefUpdates", "true")
    git(project, "merge-base", "--is-ancestor", entry, candidate)
    if git(project, "ls-remote", "--refs", remote, REF) != f"{entry}\t{REF}":
        raise ValueError("unexpected remote tip")
    with (root / "attempt.json").open("x") as file:
        json.dump(record, file, indent=2)
    # The ancestry check plus exact lease permits only this fast-forward.
    # Deliberately discard the reply. Inspect the bare ref in a separate step.
    subprocess.run(["git", "push", f"--force-with-lease={REF}:{entry}", remote, f"{candidate}:{REF}"],
                   cwd=project, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("usage: repair.py NEW_DIRECTORY")
    for key in subprocess.check_output(["git", "rev-parse", "--local-env-vars"], text=True).split():
        os.environ.pop(key, None)
    os.environ.update(GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull, GIT_ALLOW_PROTOCOL="file")
    for role in ("AUTHOR", "COMMITTER"):
        os.environ[f"GIT_{role}_NAME"] = "Tool Library Fixture"
        os.environ[f"GIT_{role}_EMAIL"] = "fixture@example.invalid"
        os.environ[f"GIT_{role}_DATE"] = "2026-01-06T12:00:00Z"
    interrupt(Path(sys.argv[1]).resolve())
