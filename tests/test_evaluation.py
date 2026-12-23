"""Check the saved evaluation data without making model or network calls."""

import json
import unittest
from pathlib import Path


TESTS = Path(__file__).resolve().parent
FIRST_SIX = {
    "customer-support", "data-analyst", "director",
    "event-planner", "primary-teacher", "qa-engineer",
}


class EvaluationTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        path = TESTS / "evaluation" / "cases.json"
        cls.cases = json.loads(path.read_text(encoding="utf-8"))

    def test_coverage(self):
        roles = TESTS.parent / "skills" / "martin" / "references" / "roles"
        catalog = {p.stem for p in roles.glob("*.md")}
        original = [row for row in self.cases if row["id"].startswith("T")]
        extra = [row for row in self.cases if row["id"].startswith("H")]
        self.assertEqual(len(original), 94)
        self.assertEqual({row["role"] for row in original}, catalog - FIRST_SIX)
        self.assertEqual(len({r["id"] for r in self.cases}), len(self.cases))
        self.assertEqual(len({r["task"] for r in self.cases}), len(self.cases))
        flagged = set()
        for row in original:
            with self.subTest(case=row["id"]):
                for field in ("route_before", "route_after"):
                    self.assertIn(row[field], catalog)
                plain, old = row["initial"]
                self.assertEqual("retest" in row, old != "1111")
                if old.count("1") < max(3, plain.count("1")):
                    flagged.add(row["role"])
        self.assertEqual(sum("retest" in r for r in original), 38)
        self.assertEqual(sum("follow_up" in r for r in self.cases), 5)
        self.assertEqual(len(extra), 11)
        self.assertEqual({row["role"] for row in extra}, flagged)

    def test_same_roles_on_original_and_new_scenarios(self):
        by_id = {row["id"]: row for row in self.cases}
        fresh = [row for row in self.cases if row["id"].startswith("H")]
        originals = [by_id["T" + row["id"][1:]] for row in fresh]
        for original, new in zip(originals, fresh):
            self.assertEqual(original["role"], new["role"])
            self.assertNotEqual(original["task"], new["task"])

        def totals(rows, stage):
            pairs = [(r[stage][0].count("1"), r[stage][1].count("1")) for r in rows]
            return (sum(a for a, _ in pairs), sum(b for _, b in pairs),
                    sum(a < b for a, b in pairs), sum(a == b for a, b in pairs),
                    sum(a > b for a, b in pairs))

        # Each pair is scored in its own round. The later run reused the new questions.
        self.assertEqual(totals(originals, "retest"), (32, 43, 8, 3, 0))
        self.assertEqual(totals(fresh, "retest"), (32, 38, 5, 6, 0))
        self.assertEqual(totals(fresh, "full"), (31, 42, 7, 4, 0))

    def test_scores_and_answers(self):
        for row in self.cases:
            with self.subTest(case=row["id"]):
                self.assertEqual(len(set(row["checks"])), 4)
                self.assertTrue(all(item.strip() for item in row["checks"]))
                self.assertTrue(row["task"].strip())
                stages = ["initial"] if row["id"].startswith("T") else ["retest"]
                if "retest" in row and "initial" in stages:
                    stages.append("retest")
                stages.append("full")
                if "follow_up" in row:
                    stages.append("follow_up")
                for stage in stages:
                    self.assertEqual(len(row[stage]), 2)
                    for grade in row[stage]:
                        self.assertRegex(grade, "^[01]{4}$")
                    fields = {
                        "initial": ("plain", "before"),
                        "retest": ("before", "revision"),
                        "full": ("plain" if "initial" in row else "before", "full"),
                        "follow_up": ("full", "follow_up"),
                    }[stage]
                    for field in fields:
                        self.assertTrue(row["answers"][field].strip())
