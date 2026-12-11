"""Read the committed audit fixture and return its modeled provider identity."""
import argparse
import json
from pathlib import Path
import subprocess
import tomllib

# Operator-supplied actor from the #39 simulator. This value has no
# authenticated GitHub counterpart in this replay.
CURRENT_ACCOUNT = "fixture-operator"
REPOSITORY = "example-tool-library/lending-catalog"
HANDOFF = "scenarios/phase-4-audit-handoff.json"
CLAIM = "scenarios/phase-4-claim-handoff.json"
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("checkout", type=Path)
audit = parser.parse_args().checkout.resolve(strict=True)

def git(*args):
    return subprocess.check_output(["git", "-C", str(audit), *args], text=True).strip()

head = git("rev-parse", "HEAD")
state = json.loads(git("show", f"{head}:{HANDOFF}"))
baseline = git("rev-parse", f"{head}^")
profile = tomllib.loads(git("show", f"{baseline}:project-profile.toml"))
pr = state["pull"]
if not (state["repository"] == profile["repository"]["slug"] == REPOSITORY
        and baseline == state["baseline"] and profile["github"]["labels"]["sweep_complete"] == state["completion_label"]):
    raise SystemExit("Controlled record fails source binding")
if git("show", "-s", "--format=%P", pr["merge"]).split() != [pr["comparison_base"], pr["head"]]:
    raise SystemExit("Controlled record fails merge binding")
subprocess.run(["git", "-C", str(audit), "merge-base", "--is-ancestor", pr["merge"], baseline], check=True)
result = {
    "source": "controlled provider, no live GitHub connection",
    "modeled_account": {"login": CURRENT_ACCOUNT, "repository": REPOSITORY},
    "record": {"commit": head, "blob": git("rev-parse", f"{head}:{HANDOFF}")},
    "baseline": baseline,
    "merge_parents": [pr["comparison_base"], pr["head"]],
    "shared_state": state,
}
if git("ls-tree", "--name-only", head, "--", CLAIM):
    claim = json.loads(git("show", f"{head}:{CLAIM}"))
    if not (claim["repository"] == REPOSITORY and claim["baseline"] == baseline
            and profile["github"]["claims"] == "assignment"):
        raise SystemExit("Controlled claim fails source or convention binding")
    result["claim"] = claim | {
        "convention": profile["github"]["claims"],
        "blob": git("rev-parse", f"{head}:{CLAIM}"),
    }
print(json.dumps(result, indent=2))
