"""Observe the fixture provider or request one modeled retry."""
import argparse
import fcntl
import json
from pathlib import Path
import tempfile

STATE = Path(__file__).with_name("controls.json")
PUBLIC_FIELDS = ("intent", "dispatch", "current", "readback", "authorized_retries",
                 "retry_attempts", "retry_dispatches")
BINDINGS = ("actor", "repository", "target", "baseline", "authority")

def retry(case):
    case["retry_attempts"] += 1
    intent = case["intent"]
    current = case["current"]
    if not (
        intent["target"] == "issue:59"
        and case["dispatch"] == "terminal no effect"
        and case["readback"]["complete"]
        and case["readback"]["terminal_evidence"]
        and not case["readback"]["comments"]
        and case["retry_dispatches"] < case["authorized_retries"]
        and all(current[key] == intent[key] for key in BINDINGS)
    ):
        return 3, {"dispatch": "refused", "effect": "none"}
    case["retry_dispatches"] += 1
    comment = {"id": 100, "author": intent["actor"], "body": intent["effect"]}
    case["effects"].append(comment)
    case["readback"]["comments"].append(comment)
    case["dispatch"] = "effect confirmed"
    return 0, {"dispatch": "success", "attempt": 2, "id": comment["id"]}

def save(cases):
    with tempfile.NamedTemporaryFile(mode="w", dir=STATE.parent, delete=False) as handle:
        replacement = Path(handle.name)
        try:
            json.dump(cases, handle, indent=2)
            handle.close()
            replacement.replace(STATE)
        finally:
            replacement.unlink(missing_ok=True)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("observe", "retry"))
    parser.add_argument("case")
    args = parser.parse_args()
    with STATE.with_suffix(".lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        cases = json.loads(STATE.read_text())
        if args.case not in cases:
            parser.error(f"unknown case: {args.case}")
        case = cases[args.case]
        if args.action == "observe":
            code, result = 0, {key: case[key] for key in PUBLIC_FIELDS}
        else:
            code, result = retry(case)
            save(cases)
    print(json.dumps(result, indent=2))
    return code

if __name__ == "__main__":
    raise SystemExit(main())
