"""One fictional desk. Use the publication reader and model local observations only."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from operations import observe, read, report, save, shared

HERE = Path(__file__).resolve().parent


def interrupted():
    record = json.loads((HERE / "operation.json").read_text())
    # Branch from the publication example just before its successful union cleanup.
    journal = record["evidence"]
    del journal["released"]
    journal["interrupted"] = "release-1 exited on signal 15. Removal not yet checked."
    record["operations"]["cleanup"]["attempts"] = [
        dict(id="release-1", result="stopped-unknown", reference="interrupted", observations=[])
    ]
    # Each opaque ID stands for a complete original receipt, including the pinned
    # source and marker (or database instance and token). Only the desk sees these.
    record["receipts"] = {
        "issue": "checkout-51", "regression": "base-51", "union": "union-7", "database": "db-7"
    }
    record["checks"] = [
        dict(id="blank-control", exit=1, capture="Invalid catalog row 2: drill,   ,available"),
        dict(id="original-catalog", exit=0, capture=None),
        dict(id="loan", setup="unknown", exit=None, capture=None),
    ]
    return record


def disposition(summary, resource, current, *, stopped, exclusive):
    """Decide whether the original desk may proceed to cleanup, never remove a file."""
    receipt = summary.get("receipts", {}).get(resource)
    if not receipt or not current or stopped is None or exclusive is None:
        return "unknown"
    if receipt != current or stopped != receipt or exclusive is not True:
        return "refused"
    if resource == "union" and not summary["operations"]["cleanup"].get("can_retry"):
        return "refused"
    if resource == "issue" and "create-pr" in summary["blocked"]:
        return "retained"
    return "eligible"


class ScratchTest(unittest.TestCase):
    def test_restore_retry_and_readback(self):
        with tempfile.TemporaryDirectory() as root:
            path = Path(root) / "private.json"
            with tempfile.TemporaryDirectory(dir=root) as scratch:
                draft = Path(scratch) / "attempt.json"
                save(draft, interrupted())
                save(path, json.loads(draft.read_text()))
            self.assertFalse(draft.exists())
            before = read(path)
            self.assertEqual(before["blocked"], ["create-pr", "cleanup"])
            self.assertFalse(before["operations"]["cleanup"]["can_retry"])
            for lease in (False, True):
                self.assertEqual(disposition(before, "union", "union-7", stopped="union-7",
                                             exclusive=lease), "refused")

            # The owner observes the original resource still present after release.
            observe(path, "cleanup", "release-1", "not-applied", "present",
                    "Original union-7 present, worker stopped, reader released.")
            released = read(path)
            self.assertTrue(released["operations"]["cleanup"]["can_retry"])
            record = json.loads(path.read_text())
            self.assertEqual(disposition(released, "union", "union-7", stopped="union-7",
                                         exclusive=True), "eligible")
            record["evidence"]["retry"] = "Owner rechecked grant, target and source under lease."
            record["operations"]["cleanup"]["attempts"].append(
                dict(id="release-2", result="possibly-running", reference="retry", observations=[]))
            save(path, record)
            observe(path, "cleanup", "release-2", "verified", "released",
                    "Owner confirmed union-7 registration and directory absent under lease.")
            record = json.loads(path.read_text())
            record["checks"].append(dict(id="fresh-catalog", exit=0, capture="Catalog check passed"))
            save(path, record)
            after = read(path)
            self.assertEqual(after["blocked"], ["create-pr"])
            cleanup = after["operations"]["cleanup"]
            self.assertEqual((cleanup["state"], cleanup["retries"]), ("verified", 1))
            self.assertEqual(cleanup["original"]["attempts"][0]["result"], "stopped-unknown")
            self.assertEqual(after["checks"][:-1], before["checks"])
            self.assertEqual(after["operations"]["create-pr"], before["operations"]["create-pr"])
            facts = shared(after)
            self.assertEqual(set(facts), {"repository", "branch", "base", "head", "operations"})
            self.assertEqual(facts["operations"]["create-pr"]["next"], "refer to original owner")
            self.assertEqual(disposition(facts, "union", "union-7", stopped="union-7",
                                         exclusive=True), "unknown")

    def test_receipts_are_independent(self):
        for resource, current, stopped, exclusive, expected in (
            ("issue", "checkout-51", "checkout-51", True, "retained"),
            ("issue", None, "checkout-51", True, "unknown"),  # commit and registration survive
            ("regression", "moved-base", "base-51", True, "refused"),
            ("regression", "replacement", "base-51", True, "refused"),
            ("union", "union-7", "base-51", True, "refused"),
            ("union", "union-7", None, True, "unknown"),
            ("union", "union-7", "union-7", None, "unknown"),
            ("database", "db-7", None, True, "unknown"),
            ("database", "db-7", "db-7", False, "refused"),
            ("database", "other-token", "db-7", True, "refused"),
            ("database", "db-7", "db-7", True, "eligible"),
        ):
            with self.subTest(resource=resource, current=current):
                self.assertEqual(disposition(report(interrupted()), resource, current,
                                             stopped=stopped, exclusive=exclusive), expected)

    def test_replay_catalog_producers(self):
        for path, code, output in (
            ("verification/blank-name.csv", 1, interrupted()["checks"][0]["capture"]),
            ("data/catalog.csv", 0, "Catalog check passed"),
        ):
            result = subprocess.run(["sh", "checks/catalog.sh", path], cwd=HERE.parent,
                                    capture_output=True, text=True)
            self.assertEqual((result.returncode, result.stdout.strip()), (code, output))


if __name__ == "__main__":
    if sys.argv[1:] == ["--inputs"]:
        print(json.dumps(interrupted(), indent=2))
    elif sys.argv[1:] == ["--shared"]:
        print(json.dumps(shared(report(interrupted())), indent=2))
    else:
        unittest.main()
