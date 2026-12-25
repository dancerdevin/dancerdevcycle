"""Read the private Tool Library publication record. No provider or resource access."""
from copy import deepcopy
import json
from pathlib import Path
import re
import sys
import tempfile

OPERATIONS = ("push", "create-pr", "cleanup")
RETRYABLE = {"not-dispatched", "not-applied"}
NEXT = {
    "possibly-running": "check original request liveness",
    "stopped-unknown": "read back the exact effect",
    "verified": None,
    "retired-unverified": "suppress replay and retain for late creation evidence",
    "not-dispatched": "recheck authority, source and target before retry",
    "not-applied": "recheck authority, source and target before retry",
}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def field(obj, key, pattern=r"\S.*"):
    value = obj.get(key) if isinstance(obj, dict) else None
    require(isinstance(value, str) and re.fullmatch(pattern, value), f"invalid {key}")
    return value


def evidence(record, item, *, tip=False):
    key = field(item, "reference", r"[a-z0-9-]+")
    journal = record.get("evidence")
    if tip:
        expected = {name: record[name] for name in ("repository", "branch", "head")}
        require(isinstance(journal, dict) and journal.get(key) == expected, "wrong remote tip")
    else:
        field(journal, key)


def validate(record):
    """Check the common binding before interpreting individual operations."""
    require(isinstance(record, dict) and type(record.get("version")) is int
            and record["version"] == 1, "unsupported version")
    for name in ("run", "owner", "actor"):
        field(record, name)
    for name in ("head", "base"):
        field(record, name, r"[0-9a-f]{40}")
    field(record, "repository", "example-tool-library/lending-catalog")
    unit = field(record, "unit", r"issue-[1-9][0-9]*")
    field(record, "branch", rf"refs/heads/{unit}-[a-z0-9-]+")
    grants = record.get("grants")
    require(isinstance(grants, list) and all(name in grants for name in OPERATIONS),
            "missing grant")
    ops = record.get("operations")
    require(isinstance(ops, dict) and ops.keys() <= set(OPERATIONS), "invalid operations")


def replay(record, name, op, seen, rows):
    intent = field(op, "intent")
    require(intent not in seen, "duplicate intent")
    seen.add(intent)
    field(op, "expected")
    evidence(record, op, tip=name == "create-pr")
    if name == "create-pr":
        field(op, "readback")
        push = rows["push"]
        require(push.get("state") == "verified", "unconfirmed push")
        require(op["reference"] == push["last_reference"], "expected push evidence")
        effect = op.get("effect")
        field(effect, "base_ref", "refs/heads/main")
        field(effect, "title")
        field(effect, "body")
    else:
        field(op, "effect")

    attempts = op.get("attempts")
    require(isinstance(attempts, list) and attempts, "missing attempt")
    require(len(attempts) <= 2, "retry limit exceeded")
    state = None
    for attempt in attempts:
        require(state is None or state in RETRYABLE, "unsafe retry")
        identity = field(attempt, "id")
        require(identity not in seen, "duplicate attempt")
        seen.add(identity)
        observations = attempt.get("observations")
        require(isinstance(observations, list), "missing observations")
        state = None
        for event in [attempt, *observations]:
            result = field(event, "result")
            require(result in NEXT, "unknown result")
            evidence(record, event, tip=name == "push" and result == "verified")
            if result == "retired-unverified":
                require(name == "create-pr" and state == "stopped-unknown",
                        "retirement requires a stopped unresolved PR creation")
            elif state == "retired-unverified":
                require(result == "verified", "retired creation accepts only late confirmation")
            elif state is not None:
                require(state in ("possibly-running", "stopped-unknown"), "already terminal")
                if state == "stopped-unknown":
                    require(result not in ("possibly-running", "not-dispatched"), "invalid transition")
            state = result
    retries = len(attempts) - 1
    action = NEXT[state]
    if name == "create-pr" and state == "stopped-unknown":
        action = op["readback"]
    if state in RETRYABLE and retries:
        action = "retry limit reached, return to owner"
    return {"state": state, "last_reference": event["reference"], "retries": retries, "next": action,
            "can_retry": state in RETRYABLE and not retries}


def report(record):
    """Selection and recovery consume the same obligations as the operator."""
    validate(record)
    seen = set()
    rows = {}
    for name in OPERATIONS:
        op = record["operations"].get(name)
        try:
            current = replay(record, name, op, seen, rows)
        except ValueError as error:
            current = {"error": str(error), "next": "recover original evidence with owner"}
        rows[name] = {"original": op, **current}
    if any("error" in row for row in rows.values()):
        for row in rows.values():
            if row.get("can_retry"):
                row.update(can_retry=False, next="restore the incomplete record before retry")
    return {**record, "operations": rows,
            "blocked": [name for name, row in rows.items() if row["next"]]}


def read(path):
    try:
        return report(json.loads(path.read_text(encoding="utf-8")))
    except (OSError, ValueError) as error:
        return {"error": str(error), "blocked": list(OPERATIONS),
                "next": "recover original record with owner"}


def save(path, record):
    # One private writer. A restart sees either complete snapshot.
    with tempfile.NamedTemporaryFile(mode="w", dir=path.parent, delete=False) as file:
        json.dump(record, file)
    Path(file.name).replace(path)


def dispatch_pr(path, attempt_id, send, *, proposal=None):
    """Model one owner after fresh grant and target checks. Only new work supplies a proposal."""
    record = deepcopy(proposal) if proposal is not None else json.loads(path.read_text())
    validate(record)
    pr = record["operations"].get("create-pr")
    require(isinstance(pr, dict), "missing PR intent")
    if proposal is not None:
        require(pr.get("attempts") == [], "expected a fresh proposal")
    else:
        require(report(record)["operations"]["create-pr"].get("can_retry"), "retry blocked")

    # Open the dispatch window conservatively, even if send never returns.
    marker = f"window-{attempt_id}"
    journal = record.get("evidence")
    require(isinstance(journal, dict) and marker not in journal, "invalid evidence or reused ID")
    journal[marker] = "Dispatch window opened. Check request liveness with the owner."
    pr["attempts"].append({"id": attempt_id, "result": "possibly-running",
                           "reference": marker, "observations": []})
    rows = report(record)["operations"]
    for row in rows.values():
        require("error" not in row, row.get("error"))
    if proposal is not None:
        with path.open("x") as reservation:
            json.dump(record, reservation)
    else:
        save(path, record)
    send()


def observe(path, name, attempt_id, result, reference, detail):
    """Append an observation once, including a delayed acknowledgement."""
    record = json.loads(path.read_text())
    row = report(record)["operations"][name]
    require("error" not in row, row.get("error"))
    attempts = record["operations"][name]["attempts"]
    attempt = next((a for a in attempts if a["id"] == attempt_id), None)
    require(attempt, "unknown attempt")
    event = {"result": result, "reference": reference}
    field(event, "reference", r"[a-z0-9-]+")
    prior = [attempt, *attempt["observations"]]
    if reference in record["evidence"]:
        require(record["evidence"][reference] == detail and
                any(e["result"] == result and e["reference"] == reference for e in prior),
                "conflicting evidence")
        return
    record["evidence"][reference] = detail
    attempt["observations"].append(event)
    check = report(record)["operations"][name]
    require("error" not in check, check.get("error"))
    save(path, record)


def shared(summary):
    """Only these facts from an operator-approved report may cross to the other clone."""
    require("error" not in summary, "no verified binding")
    facts = {key: summary[key] for key in ("repository", "branch", "base", "head")}
    facts["operations"] = {
        name: {"state": row.get("state", "unknown"),
               "next": "refer to original owner" if row["next"] else None}
        for name, row in summary["operations"].items()
    }
    return facts


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit("usage: operations.py RECORD [RECORD ...]")
    summaries = [read(Path(filename)) for filename in sys.argv[1:]]
    print(json.dumps(summaries, indent=2))
    sys.exit(1 if any(item["blocked"] for item in summaries) else 0)
