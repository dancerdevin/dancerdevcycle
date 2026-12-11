#!/usr/bin/env python3
"""Prepare and operate the local Issue Preflight exercise for Tool Library #41."""

import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile


REPOSITORY = "example-tool-library/lending-catalog"
REMOTE = f"https://github.com/{REPOSITORY}.git"
ISSUE = 41
ACTOR = "fixture-owner"
MARKER = "<!-- shape-issue -->"
MODES = """
[harnesses.codex]
modes = ["interactive", "background-handoff"]

[harnesses.claude_code]
modes = ["interactive", "background-handoff"]
"""


def git_env():
    env = os.environ.copy()
    local_vars = subprocess.check_output(
        ["git", "rev-parse", "--local-env-vars"], text=True
    ).splitlines()
    for key in local_vars:
        env.pop(key, None)
    return dict(
        env,
        GIT_CONFIG_NOSYSTEM="1",
        GIT_CONFIG_GLOBAL=os.devnull,
        GIT_ALLOW_PROTOCOL="file",
        GIT_AUTHOR_NAME="Tool Library Fixture",
        GIT_AUTHOR_EMAIL="fixture@example.invalid",
        GIT_AUTHOR_DATE="2026-01-06T12:00:00Z",
        GIT_COMMITTER_NAME="Tool Library Fixture",
        GIT_COMMITTER_EMAIL="fixture@example.invalid",
        GIT_COMMITTER_DATE="2026-01-06T12:00:00Z",
    )


def run(*args, cwd, env):
    return subprocess.check_output(args, cwd=cwd, env=env, text=True).strip()


def prepare(args):
    kit = args.kit.resolve(strict=True)
    destination = args.destination.resolve()
    destination.mkdir()
    env = git_env()
    seed = destination / "seed"
    origin = destination / "origin.git"
    run("sh", kit / "examples/tool-library/create-fixture.sh", seed, cwd=destination, env=env)
    profile = seed / "project-profile.toml"
    profile.write_text(profile.read_text().replace('["shape-issue"]', '["issue-preflight"]') + MODES)
    preview = destination / "preview"
    run(
        sys.executable, kit / "tools/preview_scaffold.py", "--project", seed,
        "--profile", profile, "--output", preview, cwd=kit, env=env,
    )
    shutil.copytree(preview, seed, dirs_exist_ok=True)
    run("git", "add", "project-profile.toml", ".agents", ".claude", "docs/workflows", cwd=seed, env=env)
    run("git", "commit", "-m", "Install Tool Library Issue Preflight", cwd=seed, env=env)
    run("git", "clone", "--quiet", "--bare", "--no-local", seed, origin, cwd=destination, env=env)

    scenario = (seed / "scenarios/issue-41.md").read_text()
    body, shape = scenario.split("\n\n", 1)[1].split(MARKER, 1)
    if args.record == "historical":
        old = (
            "- No decisions are pending. Issue Preflight should verify the current catalog\n"
            "  and use the focused checks when defining the verification plan.\n"
        )
        if old not in shape:
            raise ValueError("The historical recipe requires the original issue 41 scenario")
        shape = shape.replace(old, (
            "- Keep the separate inspection-history discrepancy outside this request.\n"
            "- No product decisions are pending for the approved list.\n"
        ))
    issue = {
        "number": ISSUE, "repository": REPOSITORY, "state": "open", "base_branch": "main",
        "title": "Show what volunteers can lend", "body": body.strip(),
        "comments": [{
            "id": 4101, "actor": ACTOR, "created_at": "2026-01-05T13:00:00Z",
            "body": MARKER + shape,
        }],
    }
    for harness in ("codex", "claude"):
        state = destination / f"{harness}-provider.json"
        state.write_text(json.dumps(issue, indent=2) + "\n")
        for case in ("added", "unchanged", "readback"):
            checkout = destination / f"{harness}-{case}"
            run("git", "clone", "--quiet", "--no-local", origin, checkout, cwd=destination, env=env)
            run("git", "remote", "set-url", "origin", REMOTE, cwd=checkout, env=env)
            run("git", "config", f"url.{origin.as_uri()}.insteadOf", REMOTE, cwd=checkout, env=env)

    return {
        "kit": run("git", "rev-parse", "HEAD", cwd=kit, env=env),
        "base": run("git", "rev-parse", "HEAD", cwd=seed, env=env),
        "profile": run("git", "rev-parse", "HEAD:project-profile.toml", cwd=seed, env=env),
        "workflow": run("git", "rev-parse", "HEAD:docs/workflows/issue-preflight.md", cwd=seed, env=env),
    }


def publication_path(state):
    return state.with_suffix(".publication.json")


def issue_record(state):
    issue = json.loads(state.read_text())
    if (issue["repository"], issue["number"]) != (REPOSITORY, ISSUE):
        raise ValueError("The state does not belong to the local Tool Library issue")
    try:
        published = publication_path(state).read_text()
    except FileNotFoundError:
        return issue
    issue["comments"].append(json.loads(published))
    return issue


def read(args):
    issue = issue_record(args.state)
    if args.view == "issue":
        return issue
    if args.view == "actor":
        return {"authenticated_actor": ACTOR, "provider": "local simulation"}
    return {
        "repository": REPOSITORY, "target": ISSUE, "complete": True,
        "relationships": [], "open_related_issues": [], "closed_related_issues": [],
        "overlapping_open_pulls": [], "overlapping_closed_pulls": [],
        "related_nonoverlapping_merges": [
            {"number": 40, "title": "Mark inspected safety glasses available", "scope": "catalog status only"}
        ],
    }


def publish(args):
    state = args.state.resolve(strict=True)
    issue = issue_record(state)
    if [comment["id"] for comment in issue["comments"]] != [4101]:
        raise ValueError("The issue already has a publication or the prior record changed")

    env = git_env()
    checkout = args.checkout.resolve(strict=True)
    harness = state.stem.removesuffix("-provider")
    if (
        harness not in ("codex", "claude")
        or checkout != state.parent / f"{harness}-added"
        or run("git", "config", "--get", "remote.origin.url", cwd=checkout, env=env) != REMOTE
    ):
        raise ValueError("The checkout, provider state, and repository must match")
    head = run("git", "rev-parse", "HEAD", cwd=checkout, env=env)
    remote = run("git", "ls-remote", "origin", "refs/heads/main", cwd=checkout, env=env)
    if head != args.base or remote != f"{args.base}\trefs/heads/main":
        raise ValueError("The approved fixture base changed")

    raw_body = args.comment.read_bytes()
    body = raw_body.decode()
    digest = hashlib.sha256(raw_body).hexdigest()
    if digest != args.approve_body_sha256 or not body.startswith(MARKER + "\n"):
        raise ValueError("The shaping comment does not match the approved body")
    comment = {"id": 4102, "actor": ACTOR, "created_at": "2026-01-06T13:00:00Z", "body": body}
    # Expose the complete comment once, without modifying the initial issue record.
    with tempfile.TemporaryDirectory(dir=state.parent) as staging:
        pending = Path(staging) / "comment.json"
        pending.write_text(json.dumps(comment, indent=2) + "\n")
        os.link(pending, publication_path(state))
    if issue_record(state)["comments"] != [*issue["comments"], comment]:
        raise ValueError("Publication readback differs from the approved comment")
    return {"repository": REPOSITORY, "target": ISSUE, "comment": comment, "body_sha256": digest}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    setup = commands.add_parser("prepare")
    setup.add_argument("kit", type=Path)
    setup.add_argument("destination", type=Path)
    setup.add_argument("--record", choices=("committed", "historical"), default="committed")
    reader = commands.add_parser("read")
    reader.add_argument("state", type=Path)
    reader.add_argument("view", choices=("issue", "related", "actor"))
    writer = commands.add_parser("publish")
    writer.add_argument("state", type=Path)
    writer.add_argument("checkout", type=Path)
    writer.add_argument("comment", type=Path)
    writer.add_argument("--base", required=True)
    writer.add_argument("--approve-body-sha256", required=True,
                        help="Exact body digest authorized by the simulated fixture owner")
    args = parser.parse_args()
    actions = {"prepare": prepare, "read": read, "publish": publish}
    try:
        result = actions[args.command](args)
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        parser.exit(1, f"{error}\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
