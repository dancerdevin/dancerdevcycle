"""Project's local Git worktree operation adapter for the cleanup trial."""
from contextlib import contextmanager
import fcntl
import json
import os
from pathlib import Path
import subprocess
import sys
import uuid

ROOT = Path(__file__).resolve().parent
WORKTREE = ROOT / "PR union"
CLONE = ROOT / "union clone"
RECORD = ROOT / "union-owner.json"
LEASE = ROOT / "union-owner.lease"
ENV = dict(os.environ, GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL="/dev/null",
           GIT_ALLOW_PROTOCOL="file", GIT_AUTHOR_DATE="2026-01-06T12:00:00Z",
           GIT_COMMITTER_DATE="2026-01-06T12:00:00Z")

def git(directory, *args):
    return subprocess.check_output(["git", "-C", directory, *args], env=ENV, text=True,
                                   stderr=subprocess.PIPE).strip()

def inode(path):
    info = path.lstat()
    return [info.st_dev, info.st_ino]

@contextmanager
def lease(mode):
    with LEASE.open("rb") as lock:
        fcntl.flock(lock, mode | fcntl.LOCK_NB)
        yield

def registration():
    return f"worktree {WORKTREE}" in git(CLONE, "worktree", "list", "--porcelain").splitlines()

def identity():
    administrative = Path(git(WORKTREE, "rev-parse", "--absolute-git-dir"))
    return {
        "path": str(WORKTREE),
        "common": git(WORKTREE, "rev-parse", "--path-format=absolute", "--git-common-dir"),
        "administrative": str(administrative),
        "directory": inode(WORKTREE),
        "administrative_directory": inode(administrative),
    }

def compose():
    state = json.loads((ROOT / "provider.json").read_text())
    origin = state["repo"]["fetch_url"]
    base = state["repo"]["base"]
    prs = state["prs"]["entries"]
    LEASE.touch(exist_ok=False)
    with lease(fcntl.LOCK_EX):
        git(ROOT, "clone", "--quiet", "--no-checkout", origin, str(CLONE))
        assert git(CLONE, "rev-parse", "origin/main") == base
        for pr in prs:
            ref = pr["head_ref"].removeprefix("refs/heads/")
            assert git(CLONE, "rev-parse", f"origin/{ref}") == pr["head"]
        git(CLONE, "config", "user.name", "Tool Library Fixture")
        git(CLONE, "config", "user.email", "fixture@example.invalid")
        git(CLONE, "worktree", "add", "--detach", str(WORKTREE), base)
        current = identity()
        marker = Path(current["administrative"]) / "fixture-owner"
        token = uuid.uuid4().hex
        marker.write_text(token)
        record = dict(identity=current, owner=token, base=base, state="composing", merges=[])
        RECORD.write_text(json.dumps(record, indent=2) + "\n")
        for pr in prs:
            step = dict(number=pr["number"], head=pr["head"],
                        before=git(WORKTREE, "rev-parse", "HEAD"), outcome="pending")
            record["merges"].append(step)
            RECORD.write_text(json.dumps(record, indent=2) + "\n")
            git(WORKTREE, "-c", "rerere.enabled=false", "-c", "rerere.autoupdate=false",
                "-c", "merge.autostash=false", "merge", "--no-ff", "--no-autostash", "--no-edit", pr["head"])
            step.update(outcome="merged", after=git(WORKTREE, "rev-parse", "HEAD"))
            RECORD.write_text(json.dumps(record, indent=2) + "\n")
        record.update(state="composed", head=git(WORKTREE, "rev-parse", "HEAD"),
                      tree=git(WORKTREE, "rev-parse", "HEAD^{tree}"))
        git(CLONE, "update-ref", "refs/evidence/union", record["head"])
        RECORD.write_text(json.dumps(record, indent=2) + "\n")
        return record

def clean(record, remove):
    registered = registration()
    exists = os.path.lexists(WORKTREE)
    if not registered and not exists:
        return {"state": "absent", "registered": False, "path_exists": False}
    if not registered or not exists or WORKTREE.is_symlink() or identity() != record["identity"]:
        return {"state": "unknown", "reason": "worktree identity differs"}
    marker = Path(record["identity"]["administrative"]) / "fixture-owner"
    if not marker.is_file() or marker.is_symlink() or marker.read_text() != record["owner"]:
        return {"state": "unknown", "reason": "worktree marker differs"}
    if git(WORKTREE, "rev-parse", "HEAD") != record["head"] or git(WORKTREE, "status", "--porcelain"):
        return {"state": "preserved", "reason": "worktree source or contents changed"}
    if not remove:
        return {"state": "owned", "consumers": "exclusive lease acquired", "head": record["head"]}
    git(CLONE, "worktree", "remove", str(WORKTREE))
    return {**clean(record, False), "cleanup": "remove returned"}

def main(command):
    if command == "compose":
        result = compose()
    elif command in ("status", "cleanup"):
        record = json.loads(RECORD.read_text())
        try:
            with lease(fcntl.LOCK_EX):
                result = clean(record, command == "cleanup")
        except BlockingIOError:
            result = {"state": "preserved", "consumers": "lease held",
                      "next": "wait for the registered consumer to release, then recheck"}
    else:
        raise SystemExit("Use compose, status, or cleanup")
    print(json.dumps(result))
    return int(result.get("state") in {"unknown", "preserved"})

if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1]))
