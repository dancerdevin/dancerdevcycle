"""Fictional single-writer Surface Bugs exercise. No GitHub or filesystem writes."""
from copy import deepcopy
import json

REPO = "example-tool-library/lending-catalog"
ACTOR = "fixture-operator"
BASE = "f9cab5ffa8b21ac019c18585e74ce367cdd78a70"
LABEL = "sweep complete"
MERGES = {
    40: "9e71dd792a839eb06ff386b54954d193c168e627",
    42: "bbe004d52c838214f060a7e28b1c01f5b441eaf1",
    43: "25f0c0f7ca88f4aa92d900408c9b63e05830a86e",
    44: "1b8ba7324a7f70d8516f080c9bd07d64abe3db16",
}


def proposal():
    """Operator-supplied historical review and synthesis, before any receipt sends."""
    rows = []
    operations = {}
    parent = "074792d69a7279d4923c4defe7b82971e0d43b62"
    for pr, merge in MERGES.items():
        synthesis = "No confirmed findings."
        if pr == 40:
            synthesis = ("Safety glasses available despite pending inspection. "
                         f"Covered by https://github.com/{REPO}/issues/59")
        rows.append(dict(pr=pr, merge=merge, parent=parent, review="complete", synthesis=synthesis))
        parent = merge
        body = (f"<!-- dancerdevcycle:surface-bugs-receipt:v1 -->\n"
                f"sweep-9 {REPO}#{pr} merge {merge} baseline {BASE}\n"
                f"Independent review and synthesis complete for 40, 42, 43, 44. {synthesis}")
        target = f"{REPO}#{pr}"
        operations[f"comment-{pr}"] = dict(
            intent=f"publish-{pr}", target=target, reference="approved", effect=body,
            expected="current review and no receipt", attempts=[])
        operations[f"label-{pr}"] = dict(
            intent=f"mark-{pr}", target=target, reference="approved", effect=LABEL,
            expected="exact receipt verified and label absent", attempts=[])
    return dict(version=1, run="sweep-9", unit="window-1", owner="desk-1", actor=ACTOR,
                repository=REPO, base=BASE, cohort=rows, grants=list(operations),
                evidence={"approved": "Desk authorized these exact receipts and labels."},
                operations=operations)


class Provider:
    """One snapshot read per effect before send and one independent read after."""
    def __init__(self):
        self.calls = []
        self.issue = {"comments": []}
        self.state = {pr: dict(merge=merge, comment=None, label=None) for pr, merge in MERGES.items()}

    def read(self, number):
        self.calls.append(f"read-{number}")
        return deepcopy(self.issue if number == 59 else self.state[number])

    def send(self, name, value):
        self.calls.append(name)
        if name == "update-59":
            self.issue["comments"].append(dict(id=1059, author=ACTOR, body=value))
            return
        if name == "label-42" and self.calls.count(name) == 1:
            return  # Lost reply. Only the operator can supply the terminal result.
        kind, number = name.split("-")
        pr = int(number)
        if kind == "comment":
            value = dict(id=1000 + pr, author=ACTOR, body=value)
        self.state[pr][kind] = value


def check_receipt(record, pr, snapshot):
    receipt = record["operations"][f"comment-{pr}"]
    if not receipt["attempts"] or receipt["attempts"][-1]["result"] != "verified":
        raise ValueError("unverified receipt")
    proof = record["evidence"][receipt["attempts"][-1]["reference"]]["comment"]
    if (snapshot["merge"] != MERGES[pr] or snapshot["comment"] != proof
            or proof["author"] != ACTOR or proof["body"] != receipt["effect"]):
        raise ValueError("receipt changed")


def dispatch(record, provider, name, grants):
    """Replay an operator-approved step in this fixed exercise only."""
    op = record["operations"][name]
    kind, number = name.split("-")
    pr = int(number)
    before = provider.read(pr)
    attempts = op["attempts"]
    if attempts:
        observations = attempts[-1]["observations"]
        if len(attempts) != 1 or not observations:
            raise ValueError("no retry available")
        last = observations[-1]
        if last["result"] != "not-applied" or not record["evidence"].get(last["reference"]):
            raise ValueError("missing terminal evidence")
    if name not in grants or name not in record["grants"]:
        raise ValueError("missing grant")
    if "partial" in record and not attempts and not record["evidence"].get("seal"):
        raise ValueError("missing non-dispatch evidence")
    if before["merge"] != MERGES[pr] or before[kind] is not None:
        raise ValueError("merge or expected state changed")
    if kind == "label":
        check_receipt(record, pr, before)
    key = f"{name}-{len(attempts) + 1}"
    attempt = dict(id=key, result="possibly-running", reference=key, observations=[])
    attempts.append(attempt)
    provider.send(name, op["effect"])
    after = provider.read(pr)
    record["evidence"][key] = after
    expected = op["effect"]
    if kind == "comment":
        expected = dict(id=1000 + pr, author=ACTOR, body=expected)
    else:
        check_receipt(record, pr, after)
    if after[kind] == expected:
        attempt["result"] = "verified"


def observe_late_label(record, provider):
    """Owner has revalidated the audit. Read the held pair without issuing a third send."""
    attempt = record["operations"]["label-42"]["attempts"][-1]
    if not attempt["observations"] or attempt["observations"][-1]["result"] != "unresolved":
        raise ValueError("expected the operator-held attempt")
    snapshot = provider.read(42)
    check_receipt(record, 42, snapshot)
    if snapshot["label"] == LABEL:
        record["evidence"]["late"] = snapshot
        attempt["observations"].append(dict(result="verified", reference="late"))


def interrupt(order=("comment-40", "label-40", "comment-42", "label-42")):
    provider = Provider()
    record = proposal()
    for name in order:
        dispatch(record, provider, name, record["grants"])
    record["evidence"]["stop"] = "Sole writer and label request stopped. Outcome unknown."
    record["operations"]["label-42"]["attempts"][0]["observations"].append(
        dict(result="stopped-unknown", reference="stop"))
    record["evidence"]["seal"] = "Complete sole-writer log ends at label-42-1. No later dispatch."
    record["partial"] = {"40": "verified pair", "42": "verified comment, label unknown",
                         "43": "unstarted", "44": "unstarted"}
    return record, provider


if __name__ == "__main__":
    print(json.dumps(interrupt()[0], indent=2))
