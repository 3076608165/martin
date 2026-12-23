"""Regression tests for the benchmark, with no Codex calls."""

import copy
import io
import json
import unittest
from contextlib import redirect_stdout

from types import SimpleNamespace
from unittest.mock import patch

from scripts import bench


class BenchmarkTest(unittest.TestCase):
    def test_separate_generation_and_blind_review(self):
        data = bench.tasks()
        cases = data[:5]
        text = bench.question(cases, {})
        for t in cases:
            self.assertIn(t["task"], text)
            self.assertNotIn(t["checks"][0], text)
        orders = bench.permutations(1, cases, "same")
        answers = {a: {t["id"]: "样本" for t in cases} for a in bench.ARMS}
        review = bench.grading(cases, answers, orders)
        for t in cases:
            self.assertCountEqual(orders[t["id"]], bench.ARMS)
            self.assertIn(t["checks"][0], review)
            self.assertNotIn(t["role"], review)
        for arm in bench.ARMS:
            self.assertNotIn(arm, review)

    def test_blinded_grades_are_restored_to_the_right_answers(self):
        expected = dict(zip(bench.ARMS, ["0010", "0110", "1101"]))
        group = bench.tasks()[:5]

        def fake_sample(cache, name, model, prompt, tasks, judge=False):
            if not judge:
                score = expected[name.split("-")[-1]]
                return {t["id"]: score for t in tasks}
            items = json.loads(prompt.split("\n")[-1])
            return {key: value["回答"] for key, value in items.items()}

        args = SimpleNamespace(cache=None, model="generator", reviewer="judge")
        with patch.object(bench, "sample", fake_sample):
            rows = bench.batch_run(args, {k: {} for k in bench.ARMS}, 1, group)
        for row in rows:
            for judge in bench.JUDGES:
                self.assertEqual(row["grades"][judge], expected)

    def test_bad_response_is_rejected(self):
        for invalid in (["1111", "0000"], ["1111", "0000", "1002"], "1111"):
            with self.assertRaises(ValueError):
                bench.validate_reply({"M04": invalid}, ["M04"], True)
        with self.assertRaises(ValueError):
            bench.validate_reply({"M04": " "}, ["M04"], False)

    def test_answer_first_retest(self):
        from scripts import retest

        report = bench.read(bench.SUITE / "format-retest.json")
        with redirect_stdout(io.StringIO()):
            self.assertEqual(retest.summarize(report), {"lite": 312, "deep": 304, "revised": 309})
        for t in bench.tasks():
            for judge in bench.JUDGES:
                orders = [retest.order_for(t["id"], judge, n) for n in range(1, 4)]
                for position in zip(*orders):
                    self.assertCountEqual(position, retest.LABELS)

    def test_published_results(self):
        report = bench.read(bench.SUITE / "results.json")
        with redirect_stdout(io.StringIO()):
            bench.summarize(report)
        self.assertNotEqual(report["model"], report["reviewer"])
        self.assertEqual(report["baseline"], bench.BASE)
        roles = report["role_sha256"]
        changed = {r for r, v in roles["after"].items() if roles["before"][r] != v}
        self.assertEqual(changed, {t["role"] for t in bench.tasks()[:15]})
        # Pin the historical input manifests without requiring Git history in CI.
        for arm, sha in {
            "before": "d2c4d4f3cf990c98d1c9fa74dd374f8b3fe9cd425e39ecf04c45aeac4e944fc6",
            "after": "adda1202cb54b863af68126540e7f2479b08829f19a62f2daa50838c7e30e7f5",
        }.items():
            self.assertEqual(bench.digest(json.dumps(roles[arm], sort_keys=True)), sha)
        for field in ("baseline", "model", "reviewer", "role_sha256"):
            damaged = report.copy()
            damaged.pop(field)
            with self.assertRaises(ValueError):
                bench.summarize(damaged)
        bad = copy.deepcopy(report)
        bad["samples"][-1] = bad["samples"][0]
        with self.assertRaises(ValueError):
            bench.summarize(bad)
