#!/usr/bin/env python3
"""Render a v1 project profile into a new, separate preview directory."""

import argparse
import os
import re
import subprocess
import sys
import tomllib
from collections import defaultdict
from functools import cache
from pathlib import Path


KIT = Path(__file__).resolve().parents[1]
WORKFLOWS = (
    "shape-issue", "issue-preflight", "technical-design", "issue-pipeline", "design-pass",
    "bugs-and-chores", "cluster-review-and-fix", "surface-bugs",
)
DESTINATIONS = {
    "workflow.md.tmpl": "docs/workflows/{workflow}.md",
    "codex/SKILL.md.tmpl": ".agents/skills/{workflow}/SKILL.md",
    "claude-code/SKILL.md.tmpl": ".claude/skills/{workflow}/SKILL.md",
}
OPTIONAL_LINES = {
    "PROJECT_GUIDANCE_LINE": ("guidance.project", "Project guidance"),
    "TESTING_GUIDANCE_LINE": ("guidance.testing", "Testing guidance"),
    "DESIGN_GUIDANCE_LINE": ("guidance.design", "Design guidance"),
    "FOCUSED_HOOK_LINE": ("hooks.focused", "Focused check procedure"),
    "HOSTED_HOOK_LINE": ("hooks.hosted", "Hosted check procedure"),
    "MANUAL_HOOK_LINE": ("hooks.manual", "Manual check procedure"),
    "DATABASE_HOOK_LINE": ("hooks.database", "Database procedure"),
    "BROWSER_HOOK_LINE": ("hooks.browser", "Browser capture procedure"),
    "BUG_LABEL_LINE": ("github.labels.bug", "Bug label"),
    "CHORE_LABEL_LINE": ("github.labels.chore", "Chore label"),
    "DEFERRED_LABEL_LINE": ("github.labels.deferred", "Deferred issue label"),
    "SWEEP_COMPLETE_LABEL_LINE": ("github.labels.sweep_complete", "Sweep completion label"),
}
ROLE_NAMES = ("coordinator", "implementer", "reviewer", "fresh_reader")
HARNESS_NAMES = ("codex", "claude_code")
HARNESS_FIELDS = {"modes": list, "roles": dict.fromkeys(ROLE_NAMES, str)}
PROFILE_FIELDS = {
    "version": int,
    "workflows": list,
    "repository": {"slug": str, "base_branch": str, "branch_prefix": str},
    "github": {"claims": str, "labels": dict.fromkeys(
        ("bug", "chore", "deferred", "sweep_complete"), str
    )},
    "guidance": dict.fromkeys(("project", "testing", "design"), str),
    "hooks": dict.fromkeys(("focused", "hosted", "manual", "database", "browser"), str),
    "harnesses": dict.fromkeys(HARNESS_NAMES, HARNESS_FIELDS),
}
TOKEN = re.compile(r"\{\{([^{}\n]+)\}\}")
CONFLICT_EXIT_STATUS = 3


@cache
def git_environment():
    # Prevent a caller's Git directory, worktree, or index from overriding -C.
    local = subprocess.check_output(["git", "rev-parse", "--local-env-vars"], text=True).splitlines()
    return {key: value for key, value in os.environ.items() if key not in local}


def git_read(directory, *args):
    return subprocess.run(
        ["git", "--no-optional-locks", "--literal-pathspecs", "-C", directory, *args],
        capture_output=True, env=git_environment(), check=False,
    )


def is_worktree_root(directory):
    result = git_read(directory, "rev-parse", "--show-toplevel")
    if result.returncode:
        return False
    return Path(os.fsdecode(result.stdout.removesuffix(b"\n"))).resolve() == directory


def flatten_profile(table, fields, prefix=""):
    for key, value in table.items():
        field = prefix + key
        if key not in fields:
            raise ValueError(f"{field}: unknown profile field")
        spec = fields[key]
        if isinstance(spec, dict):
            if not isinstance(value, dict):
                raise ValueError(f"{field}: expected a table")
            yield from flatten_profile(value, spec, field + ".")
        else:
            if type(value) is not spec:
                raise ValueError(f"{field}: expected {spec.__name__}")
            if spec is str and any(character in value for character in "\r\n\0"):
                raise ValueError(f"{field}: expected a single-line value without NUL characters")
            yield field, value


def validate_choices(profile, field, allowed):
    choices = profile[field]
    if not choices:
        raise ValueError(f"{field}: select at least one value")
    seen = set()
    for choice in choices:
        if not isinstance(choice, str) or choice not in allowed:
            raise ValueError(f"{field}: unsupported value {choice!r}")
        if choice in seen:
            raise ValueError(f"{field}: duplicate value {choice!r}")
        seen.add(choice)


def validate_branch(project, field, branch):
    result = git_read(project, "check-ref-format", "--branch", branch)
    # --branch can expand previous-checkout shorthand. The profile is literal.
    if result.returncode or result.stdout != os.fsencode(branch + "\n"):
        raise ValueError(f"{field}: invalid Git branch name {branch!r}")


def validate_reference(project, field, value):
    path = Path(value)
    if not value or path.is_absolute() or ".." in path.parts:
        raise ValueError(f"{field}: expected a relative file path without parent traversal")
    if any(part.casefold() == ".git" for part in path.parts):
        raise ValueError(f"{field}: Git metadata cannot be used as a project reference")
    try:
        resolved = (project / path).resolve(strict=True)
    except (OSError, RuntimeError) as error:
        raise ValueError(f"{field}: cannot resolve {value!r} in the project checkout") from error
    if not resolved.is_relative_to(project) or not resolved.is_file():
        raise ValueError(f"{field}: {value!r} must resolve to a file inside the project checkout")
    relative = resolved.relative_to(project)
    if any(part.casefold() == ".git" for part in relative.parts):
        raise ValueError(f"{field}: Git metadata cannot be used as a project reference")

    # A tracked symlink can also depend on an untracked file.
    names = sorted({path.as_posix(), relative.as_posix()})
    tracked = git_read(project, "ls-files", "--cached", "-z", "--", *names)
    if tracked.returncode:
        raise ValueError(f"{field}: could not check Git tracking for {value!r}")
    tracked_paths = set(tracked.stdout.split(b"\0"))
    for name in names:
        if os.fsencode(name) not in tracked_paths:
            print(f"Untracked: {field}: {name!r}", file=sys.stderr)


def load_profile(path, project):
    with path.open("rb") as source:
        profile = dict(flatten_profile(tomllib.load(source), PROFILE_FIELDS))
    for field in ("version", "workflows", "repository.slug", "repository.base_branch"):
        if field not in profile:
            raise ValueError(f"{field}: required profile field")
    if profile["version"] != 1:
        raise ValueError("version: expected profile version 1")
    validate_choices(profile, "workflows", WORKFLOWS)

    slug = profile["repository.slug"]
    if not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", slug) or any(
        part in (".", "..") for part in slug.split("/")
    ):
        raise ValueError("repository.slug: expected a GitHub owner/repo slug")
    validate_branch(project, "repository.base_branch", profile["repository.base_branch"])
    prefix = profile.setdefault("repository.branch_prefix", "issue-")
    validate_branch(project, "repository.branch_prefix", f"{prefix}42-example")

    if profile.setdefault("github.claims", "none") not in ("none", "assignment"):
        raise ValueError("github.claims: expected 'none' or 'assignment'")
    for harness in HARNESS_NAMES:
        field = f"harnesses.{harness}.modes"
        profile.setdefault(field, ["interactive"])
        validate_choices(profile, field, ("interactive", "background-handoff"))
        for role in ROLE_NAMES:
            profile.setdefault(f"harnesses.{harness}.roles.{role}", "default")

    for field, value in profile.items():
        if field.startswith(("guidance.", "hooks.")):
            validate_reference(project, field, value)
        if (field.startswith("github.labels.") or ".roles." in field) and not value.strip():
            raise ValueError(f"{field}: expected a nonempty value")
    return profile


def inline_code(value):
    if not value:
        return '`""`'
    runs = re.findall(r"`+", value)
    fence = "`" * (max(map(len, runs), default=0) + 1)
    if value.startswith(("`", " ")) or value.endswith(("`", " ")):
        value = f" {value} "
    return f"{fence}{value}{fence}"


def substitutions(profile):
    values = {
        "HOSTED_CHECKS": (KIT / "templates/hosted-checks.md.tmpl").read_text(
            encoding="utf-8"
        ).rstrip(),
        "FOCUSED_EVIDENCE": (KIT / "templates/focused-evidence.md.tmpl").read_text(
            encoding="utf-8"
        ).rstrip(),
        "PR_PUBLICATION": (KIT / "templates/pr-publication.md.tmpl").read_text(
            encoding="utf-8"
        ).rstrip(),
        "OPERATION_RECORD": (KIT / "templates/operation-record.md.tmpl").read_text(
            encoding="utf-8"
        ).rstrip(),
        "REPOSITORY_SLUG": inline_code(profile["repository.slug"]),
        "BASE_BRANCH": inline_code(profile["repository.base_branch"]),
        "BRANCH_PREFIX": inline_code(profile["repository.branch_prefix"]),
        "CLAIMS": inline_code(profile["github.claims"]),
    }
    for token, (field, label) in OPTIONAL_LINES.items():
        values[token] = f"- {label} **{inline_code(profile[field])}**" if field in profile else None
    for harness in HARNESS_NAMES:
        prefix = harness.upper()
        for role in ROLE_NAMES:
            values[f"{prefix}_{role.upper()}"] = inline_code(
                profile[f"harnesses.{harness}.roles.{role}"]
            )
        values[f"{prefix}_MODES"] = ", ".join(
            map(inline_code, profile[f"harnesses.{harness}.modes"])
        )
    return values


def render_template(source, values, omitted):
    def replace(match):
        token = match[1]
        if token not in values:
            raise ValueError(f"{source.relative_to(KIT)}: unknown template token {token}")
        if token in OPTIONAL_LINES:
            raise ValueError(f"{source.relative_to(KIT)}: {token} must occupy its own line")
        return values[token]

    lines = []
    for line in source.read_text(encoding="utf-8").splitlines(keepends=True):
        match = TOKEN.fullmatch(line.strip())
        if match and match[1] in OPTIONAL_LINES:
            token = match[1]
            if values[token] is None:
                omitted.add(OPTIONAL_LINES[token][0])
            else:
                lines.append(values[token] + "\n")
        else:
            lines.append(TOKEN.sub(replace, line))
    return "".join(lines)


def project_conflict(project, destination):
    for parent in reversed(destination.parents):
        path = project / parent
        if path.is_symlink() or (path.exists() and not path.is_dir()):
            return f"{parent} is a symlink or is occupied by a non-directory"
    path = project / destination
    if path.exists() or path.is_symlink():
        return "destination already exists"
    return None


def warn_if_kit_modified():
    if is_worktree_root(KIT):
        status = git_read(KIT, "status", "--porcelain=v1", "--untracked-files=all", "--",
                          "templates", "tools/preview_scaffold.py")
        if status.returncode or status.stdout:
            print("Warning: kit templates or helper may differ from the checked-out revision; "
                  "use a clean kit checkout for a pinned preview.", file=sys.stderr)


def preview(profile_path, project_path, output_path):
    project = project_path.resolve(strict=True)
    if not project.is_dir() or not is_worktree_root(project):
        raise ValueError("--project must point to the root of a Git worktree")
    output = output_path.parent.resolve(strict=True) / output_path.name
    if output.is_relative_to(project):
        raise ValueError("--output must be outside the project checkout")
    if output.exists() or output.is_symlink():
        raise ValueError(f"--output already exists: {output}")

    profile = load_profile(profile_path, project)
    warn_if_kit_modified()
    values = substitutions(profile)
    contents = {}
    missing = defaultdict(list)
    conflict_count = 0
    for workflow in profile["workflows"]:
        omitted = set()
        for template, destination in DESTINATIONS.items():
            source = KIT / "templates" / workflow / template
            relative = Path(destination.format(workflow=workflow))
            contents[relative] = render_template(source, values, omitted)
            conflict = project_conflict(project, relative)
            if conflict:
                conflict_count += 1
                print(f"Conflict: {relative}: {conflict}", file=sys.stderr)
        for field in sorted(omitted):
            if field.startswith(("hooks.", "github.labels.")):
                missing[field].append(workflow)

    output.mkdir()
    for relative, content in contents.items():
        path = output / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("x", encoding="utf-8", newline="\n") as destination:
            destination.write(content)
    for field, workflows in sorted(missing.items()):
        print(f"Unconfigured: {field} ({', '.join(workflows)})", file=sys.stderr)
    print(f"Previewed {len(contents)} files for {', '.join(profile['workflows'])} in {output}")
    if conflict_count:
        print(f"Preview has {conflict_count} destination conflict(s) to review.", file=sys.stderr)
        return CONFLICT_EXIT_STATUS
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", required=True, type=Path, help="consuming checkout root")
    parser.add_argument("--profile", required=True, type=Path, help="version 1 TOML profile")
    parser.add_argument("--output", required=True, type=Path, help="new directory outside the project")
    args = parser.parse_args()
    try:
        return preview(args.profile, args.project, args.output)
    except (OSError, RuntimeError, ValueError, subprocess.SubprocessError) as error:
        parser.exit(1, f"Preview failed: {error}\n")


if __name__ == "__main__":
    sys.exit(main())
