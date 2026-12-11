"""Disposable SQLite hook for the optional Tool Library exercise."""

import argparse
import csv
from contextlib import closing
import fcntl
import json
import os
from pathlib import Path
import sqlite3
import stat
import uuid

TOOLS = ("cordless-drill", "step-ladder")


def identity(path, kind):
    info = path.lstat()
    if stat.S_IFMT(info.st_mode) != kind:
        raise ValueError(f"Unexpected file type for {path.name}")
    return [info.st_dev, info.st_ino]


def setup(attempt):
    attempt.mkdir(mode=0o700)
    lock_path = attempt / "lease"
    lock_path.touch(exist_ok=False)
    with lock_path.open("rb") as lease:
        fcntl.flock(lease, fcntl.LOCK_EX)
        database = attempt / "loans.sqlite3"
        owner = uuid.uuid4().hex
        with closing(sqlite3.connect(database)) as connection, connection:
            connection.execute("CREATE TABLE owner (token TEXT NOT NULL)")
            connection.execute("INSERT INTO owner VALUES (?)", (owner,))
            connection.execute("CREATE TABLE loan (tool_id TEXT PRIMARY KEY)")
            connection.executemany("INSERT INTO loan VALUES (?)", [(tool,) for tool in TOOLS])
        receipt = {
            "owner": owner,
            "attempt": identity(attempt, stat.S_IFDIR),
            "lease": identity(lock_path, stat.S_IFREG),
            "database": identity(database, stat.S_IFREG),
        }
        with (attempt / "receipt.json").open("x") as record:
            json.dump(receipt, record)
    return {"database": "allocated", "receipt": receipt}


def observe(database, receipt):
    try:
        current = identity(database, stat.S_IFREG)
    except FileNotFoundError:
        return "absent"
    if current != receipt["database"]:
        return "unknown"
    with closing(sqlite3.connect(database.as_uri() + "?mode=ro", uri=True)) as connection:
        owners = connection.execute("SELECT token FROM owner").fetchall()
    return "owned" if owners == [(receipt["owner"],)] else "unknown"


def check(database, catalog):
    with catalog.open(newline="", encoding="utf-8") as source:
        statuses = {row["id"]: row["status"] for row in csv.DictReader(source)}
    with closing(sqlite3.connect(database.as_uri() + "?mode=ro", uri=True)) as connection:
        rows = connection.execute("SELECT tool_id FROM loan ORDER BY tool_id").fetchall()
    if rows != [(tool,) for tool in TOOLS] or any(
        statuses.get(tool) != "on-loan" for tool in TOOLS
    ):
        return {"check": "failed", "loans": rows}
    return {"check": "passed", "loans": rows}


def use_attempt(command, attempt, catalog):
    attempt_identity = identity(attempt, stat.S_IFDIR)
    receipt = json.loads((attempt / "receipt.json").read_text())
    lock_path = attempt / "lease"
    if attempt_identity != receipt["attempt"]:
        return {"database": "unknown", "reason": "attempt identity changed"}
    with os.fdopen(os.open(lock_path, os.O_RDONLY | os.O_NOFOLLOW), "rb") as lease:
        info = os.fstat(lease.fileno())
        if not stat.S_ISREG(info.st_mode) or [info.st_dev, info.st_ino] != receipt["lease"]:
            return {"database": "unknown", "reason": "lease identity changed"}
        mode = fcntl.LOCK_SH if command == "check" else fcntl.LOCK_EX
        try:
            fcntl.flock(lease, mode | fcntl.LOCK_NB)
        except BlockingIOError:
            return {"database": "preserved", "consumers": "lease held"}
        database = attempt / "loans.sqlite3"
        state = observe(database, receipt)
        if command == "check":
            return check(database, catalog) if state == "owned" else {"database": state}
        result = {"database": state, "owner": receipt["owner"],
                  "consumers": "exclusive lease acquired"}
        if command == "cleanup" and state == "owned":
            database.unlink()
            result.update(database=observe(database, receipt), cleanup="removed")
        return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("setup", "status", "check", "cleanup"))
    parser.add_argument("attempt", type=Path, help="fresh or recorded attempt directory outside the checkout")
    parser.add_argument("--catalog", type=Path)
    args = parser.parse_args()
    if (args.command == "check") != (args.catalog is not None):
        parser.error("--catalog is required for check and allowed only for check")
    attempt = args.attempt.absolute()
    try:
        result = (
            setup(attempt) if args.command == "setup"
            else use_attempt(args.command, attempt, args.catalog)
        )
    except (OSError, ValueError, KeyError, sqlite3.Error) as error:
        result = {"database": "unknown", "reason": str(error)}
    print(json.dumps(result))
    return int(result.get("database") in {"unknown", "preserved"} or
               (args.command == "check" and result.get("check") != "passed"))


if __name__ == "__main__":
    raise SystemExit(main())
