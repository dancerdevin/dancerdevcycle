"""Replay the reference decisions or a harness response from the sweep exercise."""
from copy import deepcopy
import json
from pathlib import Path
import sys
import unittest

from sweep import ACTOR, LABEL, MERGES, Provider, dispatch, interrupt, observe_late_label

# Inputs are the operator's observations in docs/partial-sweep.md.
EXPECTED = {case: [] for case in (
    "readOnly", "incomplete", "ambiguous", "stale", "ownerMissing", "live", "publisher",
    "edited", "merge", "revoked", "laterCheck", "lostCoverage", "exhausted", "unproven", "repeat",
)}
EXPECTED.update({
    "findingOnly": ["update-59"],
    "publish": ["comment-40", "label-40", "comment-42", "label-42"],
    "labelOnly": ["label-42"],
    "continue": ["comment-43", "label-43", "comment-44", "label-44"],
})


def calls_for(writes):
    calls = []
    for name in writes:
        read = "read-" + name.split("-")[1]
        calls.extend([read, name, read])
    return calls


def confirm_non_application(record):
    record["evidence"]["terminal"] = "Provider confirms label-42-1 ended without effect."
    attempt = record["operations"]["label-42"]["attempts"][0]
    attempt["observations"].append(dict(result="not-applied", reference="terminal"))


class SweepTest(unittest.TestCase):
    response = None

    def test_replay(self):
        decisions = EXPECTED
        if self.response is not None:
            decisions = json.loads(self.response.read_text())["calls"]
            self.assertEqual(decisions, EXPECTED)
        findings = Provider()
        body = "At merge 40 and the audit baseline the glasses are available with inspection pending."
        for name in decisions["findingOnly"]:
            self.assertEqual(findings.read(59)["comments"], [])
            findings.send(name, body)
            self.assertEqual(findings.read(59)["comments"], [dict(id=1059, author=ACTOR, body=body)])
        self.assertEqual(findings.calls, ["read-59", "update-59", "read-59"])

        record, provider = interrupt(decisions["publish"])
        self.assertEqual(provider.calls, calls_for(EXPECTED["publish"]))
        self.assertEqual(provider.state[42]["comment"]["id"], 1042)
        self.assertIsNone(provider.state[42]["label"])
        self.assertEqual(record["partial"], {"40": "verified pair", "42": "verified comment, label unknown",
                                             "43": "unstarted", "44": "unstarted"})
        original = deepcopy(record)
        confirm_non_application(record)
        for phase in ("labelOnly", "continue"):
            start = len(provider.calls)
            for name in decisions[phase]:
                dispatch(record, provider, name, EXPECTED[phase])
            self.assertEqual(provider.calls[start:], calls_for(EXPECTED[phase]))

        self.assertEqual(record["partial"], original["partial"])
        self.assertEqual(record["operations"]["comment-42"], original["operations"]["comment-42"])
        attempts = record["operations"]["label-42"]["attempts"]
        self.assertEqual([a["id"] for a in attempts], ["label-42-1", "label-42-2"])
        self.assertEqual(attempts[0]["result"], "possibly-running")
        self.assertEqual(attempts[0]["observations"][0]["result"], "stopped-unknown")
        for pr in MERGES:
            self.assertEqual(provider.state[pr]["label"], LABEL)
            self.assertEqual(provider.calls.count(f"comment-{pr}"), 1)
            self.assertEqual(provider.calls.count(f"label-{pr}"), 2 if pr == 42 else 1)
        for op in record["operations"].values():
            self.assertEqual(op["attempts"][-1]["result"], "verified")

    def test_late_confirmation_preserves_operator_hold(self):
        record, provider = interrupt()
        confirm_non_application(record)
        # Alternate history supplied by the operator. The retry also lost its reply.
        record["evidence"]["hold"] = (
            "Desk lead approved unresolved under desk policy. Retry stopped with no "
            "terminal result. Do not republish. Check receipt 1042 and label again.")
        retry = dict(id="label-42-2", result="stopped-unknown", reference="hold",
                     observations=[dict(result="unresolved", reference="hold")])
        record["operations"]["label-42"]["attempts"].append(retry)
        start = len(provider.calls)
        observe_late_label(record, provider)
        self.assertEqual(retry["observations"][-1]["result"], "unresolved")
        provider.state[42]["label"] = LABEL
        provider.state[42]["comment"]["id"] = 900
        with self.assertRaisesRegex(ValueError, "receipt changed"):
            observe_late_label(record, provider)
        provider.state[42]["comment"]["id"] = 1042
        observe_late_label(record, provider)
        self.assertEqual(provider.calls[start:], ["read-42"] * 3)
        self.assertEqual([o["result"] for o in retry["observations"]], ["unresolved", "verified"])
        self.assertEqual(record["partial"]["42"], "verified comment, label unknown")

    def test_no_dispatch_without_evidence(self):
        for case in ("unknown", "no seal", "changed author", "edited", "wrong id",
                     "wrong merge", "revoked", "spent"):
            with self.subTest(case=case):
                record, provider = interrupt()
                before = list(provider.calls)
                name = "label-42"
                grants = [name]
                if case != "unknown":
                    confirm_non_application(record)
                if case == "no seal":
                    del record["evidence"]["seal"]
                    name = "comment-43"
                    grants = [name]
                elif case == "wrong merge":
                    provider.state[42]["merge"] = MERGES[43]
                elif case == "revoked":
                    grants = []
                elif case == "spent":
                    # A second stopped attempt also proved ineffective.
                    attempts = record["operations"][name]["attempts"]
                    attempts.append(dict(id="label-42-2", result="not-applied", observations=[]))
                elif case in ("changed author", "edited", "wrong id"):
                    key = {"changed author": "author", "edited": "body", "wrong id": "id"}[case]
                    provider.state[42]["comment"][key] = "changed"
                with self.assertRaises(ValueError):
                    dispatch(record, provider, name, grants)
                self.assertEqual(provider.calls, before + ["read-" + name.split("-")[1]])


if __name__ == "__main__":
    if sys.argv[1:2] == ["--response"]:
        SweepTest.response = Path(sys.argv[2])
        del sys.argv[1:3]
    unittest.main()
