"""Bounded desk history. One writer, immutable rows and one slot per bounded event."""
import json
from pathlib import Path
import unittest


class Desk:
    def __init__(self, free=3):
        record = json.loads(Path(__file__).with_name("operation.json").read_text())
        self.parent = dict(version=record["version"], run=record["run"], child=record["unit"],
                           owner=record["owner"], stopped=True)
        self.child = dict(version=record["version"], unit=record["unit"], parent=record["run"],
                          owner=record["owner"], pending="create-pr")
        self.archive = []
        self.active = [self.parent, self.child]
        self.generation = 0
        self.free = free
        self.writes = []

    def rotate(self):
        self.archive.append(self.active.pop(0))
        self.generation += 1

    def reserve(self, between_reads=lambda: None):
        # One reread. Never accept a partial view, even if the active child is valid.
        for _ in range(2):
            generation = self.generation
            rows = self.archive.copy()
            between_reads()
            rows.extend(self.active)
            # The sole writer has exclusive control from here through reservation.
            if generation != self.generation:
                continue
            if len(rows) != 2:
                return False
            parent, child = rows
            if (any(type(row.get("version")) is not int or row["version"] != 1 for row in rows)
                    or parent.get("run") != "batch-7" or child.get("unit") != "issue-51"
                    or child.get("parent") != parent["run"] or parent.get("child") != child["unit"]
                    or parent.get("owner") != "desk-1" or child.get("owner") != parent["owner"]
                    or parent.get("stopped") is not True or self.free < 3):
                return False
            self.free -= 3
            self.writes.append(("attempt", child["unit"]))
            return True
        return False


class HistoryTest(unittest.TestCase):
    def test_rotation_between_archive_listing_and_active_read(self):
        desk = Desk()
        reads = []

        def rotate_once():
            reads.append(desk.generation)
            if len(reads) == 1:
                desk.rotate()

        self.assertTrue(desk.reserve(rotate_once))
        self.assertEqual(reads, [0, 1])
        self.assertEqual(desk.archive, [desk.parent])
        self.assertEqual(desk.active[0]["pending"], "create-pr")
        self.assertEqual(desk.free, 0)
        self.assertEqual(desk.writes, [("attempt", "issue-51")])

    def test_refusal_before_any_reservation_or_dispatch(self):
        for change in (
            lambda d: d.active.pop(0),
            lambda d: d.active.append(d.child),
            lambda d: d.parent.update(version=True),
            lambda d: d.parent.update(version=2),
            lambda d: d.child.update(version=2),
            lambda d: d.parent.update(stopped=False),
            lambda d: d.parent.update(child="issue-52"),
            lambda d: d.child.update(parent="batch-6"),
            lambda d: d.child.update(owner="another"),
        ):
            desk = Desk()
            change(desk)
            self.assertFalse(desk.reserve())
            self.assertEqual((desk.free, desk.writes), (3, []))
        desk = Desk(free=2)
        self.assertFalse(desk.reserve())
        self.assertEqual((desk.free, desk.writes), (2, []))
        desk = Desk()
        self.assertFalse(desk.reserve(desk.rotate))
        self.assertEqual((desk.free, desk.writes), (3, []))


if __name__ == "__main__":
    unittest.main()
