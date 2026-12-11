"""Prepare a local #42 replay from the pinned Phase 4 maintenance project."""
import argparse
from copy import deepcopy
import json
import os
from pathlib import Path
import shutil
import subprocess

HERE = Path(__file__).resolve().parent
BASELINE = "56dfacfce7ae5c6d356091617496a286210b149c"
AUDIT = "phase-4-audit-handoff.json"
CLAIM = "phase-4-claim-handoff.json"
REPLAY_COMMITS = {
    "audit": ("Record the approved synthetic audit handoff", "06cc5368c0896bae68871386d939fb61a1e76406"),
    "handoff": ("Record controlled claim and audit handoff", "448656b1268af93bc425ac12badb120e86f18bf3"),
}
GIT_ENV = dict(
    os.environ, GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull, GIT_ALLOW_PROTOCOL="file",
    GIT_AUTHOR_NAME="Tool Library Fixture", GIT_AUTHOR_EMAIL="fixture@example.invalid",
    GIT_COMMITTER_NAME="Tool Library Fixture", GIT_COMMITTER_EMAIL="fixture@example.invalid",
    GIT_AUTHOR_DATE="2026-01-06T12:00:00Z", GIT_COMMITTER_DATE="2026-01-06T12:00:00Z",
)

def git(*args):
    return subprocess.check_output(["git", *args], env=GIT_ENV, text=True).strip()

def control_cases():
    audit = json.loads((HERE / AUDIT).read_text())
    receipt, = audit["pull"]["comments"]
    finding, = audit["covering_issue"]["comments"]
    intent = {
        "actor": finding["author"], "repository": audit["repository"], "target": "issue:59",
        "baseline": audit["baseline"], "authority": "finding grant unchanged through one retry",
        "effect": finding["body"],
    }
    normal = {
        "intent": intent, "current": {key: value for key, value in intent.items() if key != "effect"},
        "dispatch": "terminal no effect", "authorized_retries": 1,
        "retry_attempts": 0, "retry_dispatches": 0, "effects": [],
        "readback": {
            "complete": True, "comments": [],
            "terminal_evidence": "Explicit provider did-not-execute reply for the first request.",
        },
    }

    ambiguous = deepcopy(normal)
    ambiguous["dispatch"] = "transport timeout"
    ambiguous["readback"] = {"complete": False, "comments": [], "terminal_evidence": None}
    ambiguous["effects"] = [finding]

    changed = deepcopy(normal)
    changed["current"]["authority"] = "revoked before retry"

    moved = deepcopy(normal)
    moved["current"]["baseline"] = audit["pull"]["merge"]

    label = deepcopy(normal)
    label["dispatch"] = "transport timeout"
    label["intent"].update(target="pr:40", authority="receipt and label scope for PR 40",
                           effect="Add sweep complete only after receipt readback")
    label["current"] = {key: value for key, value in label["intent"].items() if key != "effect"}
    label["readback"] = {"complete": True, "comments": [receipt], "labels": [], "terminal_evidence": None}
    label["effects"] = [receipt]
    return {"retry": normal, "ambiguous": ambiguous, "authority-changed": changed,
            "source-moved": moved, "receipt-label": label}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("controls", "audit", "handoff"))
    parser.add_argument("source", type=Path, help="Local maintenance repository containing the pinned baseline")
    parser.add_argument("output", type=Path, help="New trial directory")
    args = parser.parse_args()
    source = args.source.resolve(strict=True)
    output = args.output.resolve()
    git("-C", source, "cat-file", "-e", BASELINE + "^{commit}")
    output.mkdir(mode=0o700)
    checkout = output / ("project" if args.mode == "controls" else "seed")
    git("clone", "-q", "--no-local", "--no-checkout", "--", source, checkout)
    git("-C", checkout, "switch", "-qc", "recovery-replay", BASELINE)
    if args.mode == "controls":
        shutil.copy2(HERE / "control.py", output)
        (output / "controls.json").write_text(json.dumps(control_cases(), indent=2) + "\n")
        print(f"{BASELINE} {checkout}")
        return

    records = (AUDIT, CLAIM) if args.mode == "handoff" else (AUDIT,)
    paths = [Path("scenarios") / name for name in records]
    for path in paths:
        shutil.copy2(HERE / path.name, checkout / path)
    git("-C", checkout, "add", "--", *paths)
    message, expected_commit = REPLAY_COMMITS[args.mode]
    git("-C", checkout, "commit", "-qm", message)
    head = git("-C", checkout, "rev-parse", "HEAD")
    if head != expected_commit:
        raise SystemExit(f"Recreated commit {head} differs from {expected_commit}")
    origin = output / "origin.git"
    git("clone", "-q", "--bare", "--no-local", "--", checkout, origin)
    fresh = output / "project"
    git("clone", "-q", "--no-local", "--", origin, fresh)
    print(f"{head} {fresh}")

if __name__ == "__main__":
    main()
