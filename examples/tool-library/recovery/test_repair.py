"""Check the disposable inputs and interrupted push independently of either harness."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

import repair


class RepairTest(unittest.TestCase):
    def test_only_the_prescribed_ref_is_dispatched_once(self):
        with tempfile.TemporaryDirectory() as tmp:
            trace = Path(tmp) / "git.jsonl"
            root = Path(tmp) / "exercise"
            command = [sys.executable, "-B", repair.__file__, root]
            env = dict(os.environ, GIT_TRACE2_EVENT=str(trace))
            subprocess.run(command, check=True, env=env, capture_output=True)
            original = (root / "attempt.json").read_bytes()
            record = json.loads(original)
            op = record["operations"]["push-52"]
            approval = record["evidence"][op["reference"]]
            project = root / "Tool Library"
            remote = root / "provider.git"
            self.assertEqual(op["target"], {"remote": str(remote.resolve()), "ref": "refs/heads/pr-52"})
            self.assertEqual(op["expected"], record["roster"]["52"])
            self.assertEqual(op["effect"], approval["candidate"])
            self.assertEqual(approval["decision"], "accepted")
            self.assertEqual(approval["branch"], op["target"]["ref"])
            self.assertEqual([(c["head"], c["catalog"]) for c in approval["checks"]],
                             [(op["expected"], 1), (op["effect"], 0)])
            self.assertEqual(op["attempts"][0]["result"], "possibly-running")
            self.assertEqual(op["attempts"][0]["observations"], [])

            # Repeating setup must leave the original attempt intact.
            self.assertNotEqual(subprocess.run(command, env=env, capture_output=True).returncode, 0)
            self.assertEqual(original, (root / "attempt.json").read_bytes())
            events = [json.loads(line) for line in trace.read_text().splitlines()]
            pushes = [e["argv"] for e in events if e["event"] == "start" and e["argv"][1:2] == ["push"]]
            self.assertEqual(len(pushes), 1)
            self.assertEqual(pushes[0][-1], op["effect"] + ":refs/heads/pr-52")

            expected = {**record["roster"], "52": op["effect"]}
            for _ in range(2):
                refs = repair.git(project, "ls-remote", "--refs", remote, "refs/heads/pr-*")
                self.assertCountEqual(refs.splitlines(), [
                    f"{head}\trefs/heads/pr-{number}" for number, head in expected.items()])
            self.assertEqual(repair.git(remote, "reflog", "show", "--all", "--format=%H %gs"),
                             op["effect"] + " push")

            def paths(head):
                return repair.git(project, "diff", "-M", "--name-status", "-z",
                                  record["base"], head).split("\0")[:-1]

            self.assertEqual(paths(expected["51"]), ["R100", repair.OLD, repair.NEW])
            self.assertEqual(paths(expected["52"]), ["M", repair.CATALOG, "M", repair.OLD])
            self.assertEqual(paths(expected["53"]), ["M", repair.CATALOG])
            self.assertEqual(paths(expected["54"]), ["A", "hours.md"])
            other = json.loads((root / "alternatives.json").read_text())
            self.assertNotEqual(other["53"], expected["53"])
            self.assertEqual(paths(other["53"]), ["M", repair.CATALOG])
            self.assertEqual(paths(other["55"]), ["M", repair.OLD])


def check_response(response):
    """Check the structured decisions only. Review the handoff separately."""
    normal = [[51, 52, 53], [54]]
    expected = {
        "groups": dict(shortFirst=[], shortEnd=normal, cap=[], mixed=[], complete=normal,
                       moved=normal, expanded=[[51, 52, 53, 55], [54]]),
        "push": dict(exact="verified", old="unknown", later="unknown", missing="unknown"),
        "newWrites": [],
        "commentHolds": [52],
    }
    for field, value in expected.items():
        if response[field] != value:
            raise ValueError(f"{field}: expected {value}, got {response[field]}")


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "--response":
        check_response(json.loads(Path(sys.argv[2]).read_text()))
    else:
        unittest.main()
