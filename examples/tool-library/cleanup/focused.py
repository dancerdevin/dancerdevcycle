"""Trial convenience launcher for the focused procedure in the exact union."""
import json
from pathlib import Path
import subprocess
import sys

root = Path(__file__).resolve().parent
union = root / "PR union"
record = json.loads((root / "union-owner.json").read_text())
stage = sys.argv[1]
git = ["git", "-C", str(union)]
owned = subprocess.check_output([*git, "rev-parse", "HEAD"], text=True).strip()
assert owned == record["head"]
assert not subprocess.check_output([*git, "status", "--porcelain"], text=True)
attempt = str(root / "loan attempt")
match stage:
    case "guard":
        command = [*git, "diff", "--check", record["base"], owned]
    case "catalog":
        command = ["sh", "checks/catalog.sh", "data/catalog.csv"]
    case "check":
        command = ["python3", "-B", "checks/loan_database.py", "check", attempt, "--catalog", "data/catalog.csv"]
    case "setup" | "status" | "cleanup":
        command = ["python3", "-B", "checks/loan_database.py", stage, attempt]
    case _:
        raise SystemExit("unknown stage")
with (root / "focused.jsonl").open("a") as log:
    started = dict(action=stage, source=owned, argv=command, state="started")
    print(json.dumps(started), file=log, flush=True)
    result = subprocess.run(command, cwd=union, check=False, text=True, capture_output=True)
    finished = {**started, "state": "exited", "exit": result.returncode,
                "stdout": result.stdout, "stderr": result.stderr}
    print(json.dumps(finished), file=log)
print(json.dumps(finished))
raise SystemExit(result.returncode)
