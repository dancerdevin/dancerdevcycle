import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from operations import dispatch_pr, observe, read, shared


EXAMPLE = Path(__file__).with_name("operation.json")


class OperationTest(unittest.TestCase):
    def setUp(self):
        root = tempfile.TemporaryDirectory()
        self.addCleanup(root.cleanup)
        self.path = Path(root.name) / "private.json"
        self.record = json.loads(EXAMPLE.read_text())
        self.pr = self.record["operations"]["create-pr"]

    def test_invalid_proposals_never_reserve_or_send(self):
        self.pr["attempts"] = []
        for obj, name, bad in (
            (self.record, "branch", None),
            (self.record, "branch", "issue-51"),
            (self.record, "branch", "refs/heads/issue-52-drill"),
            (self.record, "version", 2),
            (self.record, "version", True),
            (self.record, "grants", ["push"]),
            (self.record, "head", "a0c2dbd"),
            (self.record, "head", "f" * 40),
            (self.record["evidence"]["tip"], "branch", "refs/heads/issue-51-other"),
            (self.pr["effect"], "base_ref", None),
            (self.pr["effect"], "title", ""),
            (self.pr, "reference", "../tip"),
            (self.pr, "reference", "plan"),
            (self.record["evidence"], "tip", None),
            (self.record["operations"]["cleanup"], "reference", "missing"),
        ):
            with self.subTest(name=name, bad=bad):
                original = obj.pop(name)
                if bad is not None:
                    obj[name] = bad
                with self.assertRaises(ValueError):
                    dispatch_pr(self.path, "first", self.fail, proposal=self.record)
                self.assertFalse(self.path.exists())
                obj[name] = original

    def test_dispatch_window_is_durable_even_when_send_does_not_return(self):
        self.pr["attempts"] = []

        def interrupted():
            row = read(self.path)["operations"]["create-pr"]
            self.assertEqual(row["original"]["intent"], "open-51")
            self.assertEqual(row["original"]["attempts"][0]["id"], "first")
            self.assertEqual(row["state"], "possibly-running")
            raise TimeoutError

        with self.assertRaises(TimeoutError):
            dispatch_pr(self.path, "first", interrupted, proposal=self.record)
        with self.assertRaises(FileExistsError):
            dispatch_pr(self.path, "duplicate", self.fail, proposal=self.record)
        with self.assertRaisesRegex(ValueError, "retry blocked"):
            dispatch_pr(self.path, "retry", self.fail)

    def test_scratch_loss_and_later_readback_preserve_original_obligations(self):
        with tempfile.TemporaryDirectory() as scratch:
            copy = Path(scratch) / "scratch.json"
            copy.write_bytes(EXAMPLE.read_bytes())
            self.path.write_bytes(copy.read_bytes())
        before = read(self.path)
        self.assertEqual(before["blocked"], ["create-pr"])
        pr = before["operations"]["create-pr"]
        self.assertEqual(pr["state"], "stopped-unknown")
        self.assertIn("unique exact match", pr["next"])
        self.assertEqual(pr["original"], self.pr)
        with self.assertRaisesRegex(ValueError, "retry blocked"):
            dispatch_pr(self.path, "retry", self.fail)
        ack = ("create-pr", "send-2", "verified", "match", "PR 55, unique exact match")
        observe(self.path, *ack)
        snapshot = self.path.read_bytes()
        observe(self.path, *ack)
        with self.assertRaises(ValueError):
            observe(self.path, *ack[:-1], "different PR")
        self.assertEqual(snapshot, self.path.read_bytes())
        after = read(self.path)
        self.assertEqual(after["blocked"], [])
        pr = after["operations"]["create-pr"]
        self.assertEqual(pr["state"], "verified")
        self.assertEqual(pr["original"]["attempts"][0]["result"], "possibly-running")
        with self.assertRaisesRegex(ValueError, "retry blocked"):
            dispatch_pr(self.path, "retry", self.fail)

    def test_retired_create_stays_unverified_until_separate_late_proof(self):
        self.path.write_bytes(EXAMPLE.read_bytes())
        attempt = ("create-pr", "send-2")
        observe(self.path, *attempt, "stopped-unknown", "empty",
                "Complete open, closed and merged listing found no match.")
        with self.assertRaisesRegex(ValueError, "retry blocked"):
            dispatch_pr(self.path, "repeat", self.fail)

        retirement = (*attempt, "retired-unverified", "desk-retired",
                      "Desk lead approved retirement under project policy after empty readback.")
        observe(self.path, *retirement)
        retired = read(self.path)
        self.assertEqual(retired["blocked"], ["create-pr"])
        row = retired["operations"]["create-pr"]
        self.assertEqual(row["state"], "retired-unverified")
        self.assertFalse(row["can_retry"])
        self.assertEqual(retired["operations"]["push"]["state"], "verified")
        with self.assertRaisesRegex(ValueError, "retry blocked"):
            dispatch_pr(self.path, "repeat", self.fail)

        with self.assertRaisesRegex(ValueError, "only late confirmation"):
            observe(self.path, *attempt, "not-applied", "reset", "Operator asks to reopen")
        observe(self.path, *attempt, "verified", "late",
                "Merged PR 61 after branch deletion. Unique exact historical match.")
        observe(self.path, *retirement)
        settled = read(self.path)
        self.assertEqual(settled["blocked"], [])
        row = settled["operations"]["create-pr"]
        self.assertEqual(row["state"], "verified")
        history = row["original"]["attempts"][0]
        self.assertEqual(history["result"], "possibly-running")
        self.assertEqual([e["reference"] for e in history["observations"]],
                         ["stopped", "search", "empty", "desk-retired", "late"])
        with self.assertRaisesRegex(ValueError, "retry blocked"):
            dispatch_pr(self.path, "repeat", self.fail)

    def test_retirement_requires_a_stopped_unresolved_create(self):
        self.pr["attempts"][0]["observations"] = []
        self.path.write_text(json.dumps(self.record))
        before = self.path.read_bytes()
        for name, attempt in (("create-pr", "send-2"), ("push", "send-1"), ("cleanup", "release-1")):
            with self.assertRaises(ValueError):
                observe(self.path, name, attempt, "retired-unverified", "stop", "Operator request")
        self.assertEqual(self.path.read_bytes(), before)

    def test_only_affirmative_terminal_evidence_allows_one_retry_across_restarts(self):
        for state in ("not-dispatched", "not-applied"):
            with self.subTest(state=state):
                self.pr["attempts"][0]["observations"] = []
                self.record["evidence"]["timeout"] = "Client lost contact before send status was known."
                self.path.write_text(json.dumps(self.record))
                first = ("create-pr", "send-2", state, "proof", "Confirmed " + state)
                observe(self.path, *first)
                sent = []
                dispatch_pr(self.path, "retry", lambda: sent.append("retry"))
                self.assertEqual(sent, ["retry"])
                second = ("create-pr", "retry", "not-applied", "rejected", "Provider refused")
                observe(self.path, *second)
                snapshot = self.path.read_bytes()
                observe(self.path, *first)
                observe(self.path, *second)
                row = read(self.path)["operations"]["create-pr"]
                self.assertEqual(row["retries"], 1)
                self.assertIn("limit reached", row["next"])
                with self.assertRaisesRegex(ValueError, "retry blocked"):
                    dispatch_pr(self.path, "third", self.fail)
                self.assertEqual(snapshot, self.path.read_bytes())

    def test_missing_history_does_not_authorize_retry(self):
        with self.assertRaises(FileNotFoundError):
            dispatch_pr(self.path, "retry", self.fail)
        self.assertIn("create-pr", read(self.path)["blocked"])
        self.pr["attempts"] = []
        self.path.write_text(json.dumps(self.record))
        row = read(self.path)["operations"]["create-pr"]
        self.assertNotIn("state", row)
        self.assertIn("missing attempt", row["error"])
        with self.assertRaisesRegex(ValueError, "retry blocked"):
            dispatch_pr(self.path, "retry", self.fail)

    def test_inconsistent_histories_cannot_clear_or_retry_publication(self):
        first = self.pr["attempts"][0]
        for change in (
            {"attempts": [first, dict(first, id="premature")]},
            {"attempts": [dict(first, id="send-1")]},
            {"attempts": [dict(first, result="verified")]},
            {"reference": "released"},
        ):
            with self.subTest(change=change):
                record = json.loads(EXAMPLE.read_text())
                record["operations"]["create-pr"].update(change)
                self.path.write_text(json.dumps(record))
                summary = read(self.path)
                self.assertEqual(summary["blocked"], ["create-pr"])
                self.assertIn("error", summary["operations"]["create-pr"])
                with self.assertRaisesRegex(ValueError, "retry blocked"):
                    dispatch_pr(self.path, "retry", self.fail)

    def test_partial_read_retains_other_effects_and_other_files(self):
        del self.record["evidence"]["search"]
        self.path.write_text(json.dumps(self.record))
        result = subprocess.run(
            [sys.executable, "-B", EXAMPLE.with_name("operations.py"),
             self.path, self.path.with_name("missing"), EXAMPLE],
            text=True, capture_output=True,
        )
        self.assertEqual(result.returncode, 1, result.stderr)
        partial, missing, intact = json.loads(result.stdout)
        self.assertEqual(partial["blocked"], ["create-pr"])
        rows = partial["operations"]
        self.assertEqual(rows["push"]["state"], "verified")
        self.assertEqual(rows["cleanup"]["state"], "verified")
        self.assertIn("error", rows["create-pr"])
        self.assertEqual(rows["create-pr"]["original"], self.pr)
        self.assertIn("error", missing)
        self.assertEqual(intact, read(EXAMPLE))

    def test_second_clone_gets_only_approved_fields(self):
        summary = read(EXAMPLE)
        facts = shared(summary)
        self.assertEqual(set(facts), {"repository", "branch", "base", "head", "operations"})
        for name, row in facts["operations"].items():
            self.assertEqual(set(row), {"state", "next"})
            self.assertEqual(bool(row["next"]), name in summary["blocked"])
        self.assertEqual(facts["operations"]["create-pr"]["next"], "refer to original owner")
        for private in ("desk-1", "union-7", "send-2", "open-51", "fixture-operator"):
            self.assertNotIn(private, json.dumps(facts))
        self.path.write_text(json.dumps(facts))
        self.assertIn("error", read(self.path))
        with self.assertRaises(ValueError):
            dispatch_pr(self.path, "retry", self.fail)


if __name__ == "__main__":
    unittest.main()
