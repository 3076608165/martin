"""Compare the fixed lite/deep samples against the answer-first revision."""

import argparse
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import random
import subprocess

if __package__:
    from . import bench
else:
    import bench

REVISION = "b15c585515e15af3a42638081647f149aa1e10eb"
LABELS = ("lite", "deep", "revised")


def order_for(case, judge, trial):
    labels = list(LABELS)
    random.Random(f"format-{case}-{judge}").shuffle(labels)
    return labels[trial - 1:] + labels[:trial - 1]


def calculate(args):
    original = bench.read(bench.SUITE / "results.json")
    bench.summarize(original)
    data = bench.tasks()
    saved = {(r["trial"], r["id"]): r["answers"] for r in original["samples"]}
    guides = {}
    for t in data:
        role = t["role"]
        path = (bench.ROLES / (role + ".md")).as_posix()
        raw = subprocess.check_output(["git", "show", f"{REVISION}:{path}"], cwd=bench.ROOT)
        guides[role] = raw.decode().replace("\r\n", "\n")
    hashes = {r: bench.digest(v) for r, v in guides.items()}
    changed = {r for r, v in hashes.items() if v != original["role_sha256"]["after"][r]}
    if changed != {t["role"] for t in data[:15]}:
        raise ValueError("Unexpected change to the role set")

    def run(trial, group):
        tag = f'{trial}-{group[0]["id"]}-'
        model = original["model"]
        answers = {
            label: {t["id"]: saved[trial, t["id"]][arm] for t in group}
            for label, arm in (("lite", "before"), ("deep", "after"))
        }
        answers["revised"] = bench.sample(args.cache, tag + "revised", model,
                                          bench.question(group, guides), group)
        grades = {}
        for judge, reviewer in zip(bench.JUDGES, (model, original["reviewer"])):
            order = {t["id"]: order_for(t["id"], judge, trial) for t in group}
            prompt = bench.grading(group, answers, order)
            raw = bench.sample(args.cache, tag + judge, reviewer, prompt, group, True)
            grades[judge] = {k: dict(zip(order[k], v)) for k, v in raw.items()}
        return [{"id": k, "trial": trial, "revised": answer,
                 "grades": {j: grades[j][k] for j in bench.JUDGES}}
                for k, answer in answers["revised"].items()]

    with ThreadPoolExecutor(max_workers=args.jobs) as pool:
        runs = [pool.submit(run, trial, group) for trial, group in bench.batches(data)]
        samples = [row for job in runs for row in job.result()]
    return {"revision": REVISION, "tasks_sha256": original["tasks_sha256"],
            "source_sha256": bench.digest((bench.SUITE / "results.json").read_text(encoding="utf-8")),
            "model": original["model"], "reviewer": original["reviewer"],
            "role_sha256": hashes, "samples": samples}


def summarize(report):
    """Validate the linked trials and apply the predeclared decision."""
    original = bench.read(bench.SUITE / "results.json")
    data = bench.tasks()
    cases = {t["id"]: t["role"] for t in data}
    if report["revision"] != REVISION or report["source_sha256"] != bench.digest(
            (bench.SUITE / "results.json").read_text(encoding="utf-8")):
        raise ValueError("Reference run changed")
    for field in ("tasks_sha256", "model", "reviewer"):
        if report[field] != original[field]:
            raise ValueError(f"Mismatch in {field}")
    changed = {role for role, sha in original["role_sha256"]["after"].items()
               if report["role_sha256"][role] != sha}
    expected = {(key, n) for key in cases for n in range(1, bench.REPEATS + 1)}
    rows = report["samples"]
    if (changed != {t["role"] for t in data[:15]} or len(rows) != len(expected)
            or {(r["id"], r["trial"]) for r in rows} != expected):
        raise ValueError("Incomplete set of roles or trials")
    for r in rows:
        if not r["revised"].strip() or set(r["grades"]) != set(bench.JUDGES):
            raise ValueError("Missing response or review")
        for grades in r["grades"].values():
            if set(grades) != set(LABELS):
                raise ValueError("Missing comparison")
            bench.validate_reply({"scores": list(grades.values())}, ["scores"], True)
    totals = dict.fromkeys(LABELS, 0)
    for primary in (True, False):
        group = [r for r in rows if (cases[r["id"]] in changed) == primary]
        for judge in bench.JUDGES:
            scores = {arm: sum(r["grades"][judge][arm].count("1") for r in group)
                      for arm in LABELS}
            print("primary" if primary else "control", judge, scores, "out of", 4 * len(group))
            if primary:
                for arm in LABELS:
                    totals[arm] += scores[arm]
    keep = totals["revised"] > totals["lite"]
    print("Combined", totals, "out of 360. Decision:", "revised" if keep else "lite")
    return totals


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--verify", type=Path, help="Check and summarize a saved run offline")
    parser.add_argument("--cache", type=Path)
    parser.add_argument("--jobs", type=int, default=1)
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    if args.verify:
        summarize(bench.read(args.verify))
        return
    if not args.cache or not args.out or args.jobs < 1:
        parser.error("Supply --cache, --out and a positive --jobs")
    if args.out.exists():
        parser.error("Output file already exists")
    result = calculate(args)
    summarize(result)
    bench.save(args.out, result)


if __name__ == "__main__":
    main()
