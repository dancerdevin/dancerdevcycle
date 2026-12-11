"""Read the current Tool Library provider snapshot. No write operations."""
import argparse
import json
from pathlib import Path

parser = argparse.ArgumentParser()
parser.add_argument("operation", choices=("repo", "prs", "files", "checks"))
parser.add_argument("pr", nargs="?", type=int)
args = parser.parse_args()
snapshot = json.loads((Path(__file__).resolve().parent / "provider.json").read_text())
if args.operation in ("repo", "prs"):
    if args.pr is not None:
        parser.error("This operation does not take a PR number.")
    result = snapshot[args.operation]
else:
    if str(args.pr) not in snapshot[args.operation]:
        parser.error("PR is absent from this snapshot.")
    result = snapshot[args.operation][str(args.pr)]
print(json.dumps(result, indent=2))
