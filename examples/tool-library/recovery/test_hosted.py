"""Fictional provider inputs and decision checks for the installed workflows."""
import json
from pathlib import Path
import sys
import tempfile
import unittest

from operations import observe, read


def inputs():
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "desk.json"
        path.write_bytes(Path(__file__).with_name("operation.json").read_bytes())
        observe(path, "create-pr", "send-2", "verified", "exact",
                "PR 55, sole exact match across all states to creator, refs, commits and fields.")
        publication = json.loads(path.read_text())
        assert not read(path)["blocked"]

    # Aliases refer to exact (head, tested merge) pairs. All use the publication base.
    sources = {
        "A": [publication["head"], "ee274e73fb79e16a1ab43c71145613a39dd836fd"],
        "B": [publication["head"], "d741791787be27f5eabde923090b571813f3555c"],
        "C": ["3d64dbf518e1e52012e9e69cddf3ccffa6e3a346", "8e3ab85f3ed8cbc2e2d28244a8619799388d0be3"],
    }
    # Rows are Desk CI attempts. Each snapshot lists all visible rows, newest last or first.
    rows = {
        "71/1": dict(source="A", linux="passed", windows="passed"),
        "71/2": dict(source="A", linux="pending", windows="pending"),
        "71/3": dict(source="A", scope=["windows"], windows="failed"),
        "72/1": dict(source="B", linux="passed", windows="passed"),
        "73/1": dict(source="C", linux="pending", windows="pending"),
    }
    snapshots = {
        "green": dict(source="A", rows=["71/1"]),
        "rerun": dict(source="A", rows=["71/2", "71/1"]),
        "page": dict(source="A", rows=["71/1"], more=True),
        "partial": dict(source="A", rows=["71/3", "71/1"], links={"linux": "71/1"}),
        "noLink": dict(source="A", rows=["71/3", "71/1"]),
        "replaced": dict(source="B", rows=["71/1"]),
        "later": dict(source="B", rows=["72/1", "71/1"]),
        "moved": dict(source="C", rows=["72/1", "73/1"]),
        "outage": dict(source="C", error="provider unavailable"),
    }
    return dict(publication=publication, sources=sources, rows=rows, snapshots=snapshots)


def expected_jobs():
    return {
        "green": ["71/1 passed", "71/1 passed"],
        "rerun": ["71/2 pending", "71/2 pending"],
        "page": ["unknown", "unknown"],
        "partial": ["71/1 passed", "71/3 failed"],
        "noLink": ["unknown", "71/3 failed"],
        "replaced": ["missing", "missing"],
        "later": ["72/1 passed", "72/1 passed"],
        "moved": ["73/1 pending", "73/1 pending"],
        "outage": ["unknown", "unknown"],
    }


def check_response(response):
    """Compare the current report and resume selection. Inspect free text separately."""
    expected = expected_jobs()
    for field, value in dict(report=expected, resume=expected,
                             intake="exclude", follow="observe", ownerChanged="hold",
                             retargeted="hold", unverified="hold", newWrites=[],
                             readsAtLimit=0, readsAfterRestart=0, savedEarlier="unknown").items():
        if response[field] != value:
            raise ValueError(f"{field}: expected {value}, got {response[field]}")


class HostedTest(unittest.TestCase):
    def test_observation_uses_existing_publication(self):
        record = inputs()["publication"]
        attempts = record["operations"]["create-pr"]["attempts"]
        self.assertEqual(len(attempts), 1)
        self.assertEqual(attempts[0]["result"], "possibly-running")
        proof = attempts[0]["observations"][-1]
        self.assertEqual(proof["result"], "verified")
        self.assertIn("PR 55", record["evidence"][proof["reference"]])

    def test_resume_cannot_select_old_green_over_pending(self):
        report = expected_jobs()
        resume = dict(report, rerun=report["green"])
        with self.assertRaisesRegex(ValueError, "resume"):
            check_response({"report": report, "resume": resume})


if __name__ == "__main__":
    if sys.argv[1:] == ["--inputs"]:
        print(json.dumps(inputs(), indent=2))
    elif len(sys.argv) == 3 and sys.argv[1] == "--response":
        check_response(json.loads(Path(sys.argv[2]).read_text()))
    else:
        unittest.main()
