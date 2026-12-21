#!/usr/bin/env python3
"""Intervals two ways: Wilson's score interval, and a percentile bootstrap over tasks
versus over attempts.

The point of the comparison: repetitions of one task are correlated, so resampling
attempts reports an interval narrower than the data supports. The same statistic
(pass rate), the same rows, two resampling units.

    python3 -m booklab.wilson [reports/.../report.json]
"""

from __future__ import annotations

import argparse
import json
import random
from collections import defaultdict
from math import sqrt

from .companion import resolve

Z95 = 1.959963984540054
DEFAULT = "reports/m4-2026-11-21/report.json"


def wilson(k: int, n: int, z: float = Z95) -> tuple[float, float]:
    if n == 0:
        return (0.0, 1.0)
    p = k / n
    denom = 1 + z * z / n
    centre = (p + z * z / (2 * n)) / denom
    half = z * sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / denom
    return (max(0.0, centre - half), min(1.0, centre + half))


def pct_bootstrap(groups: list[list[float]], stat, *, resamples: int = 2000,
                  seed: int = 0) -> tuple[float, float]:
    rng = random.Random(seed)
    n = len(groups)
    if n == 0:
        return (0.0, 1.0)
    vals = []
    for _ in range(resamples):
        sample = [groups[rng.randrange(n)] for _ in range(n)]
        vals.append(stat(sample))
    vals.sort()
    lo = vals[int(0.025 * resamples)]
    hi = vals[min(resamples - 1, int(0.975 * resamples) - 1)]
    return (lo, hi)


def pass_rate(groups: list[list[float]]) -> float:
    total = sum(len(g) for g in groups)
    return (sum(sum(g) for g in groups) / total) if total else 0.0


def intervals_for(rows: list[dict]) -> dict:
    by_task: dict[str, list[float]] = defaultdict(list)
    for row in rows:
        by_task[row["task"]].append(1.0 if row["pass"] else 0.0)
    task_groups = list(by_task.values())
    attempt_groups = [[x] for g in task_groups for x in g]
    solved = sum(1 for g in task_groups if all(x == 1.0 for x in g))
    n_tasks = len(task_groups)
    n_attempts = len(attempt_groups)
    passed = int(sum(sum(g) for g in task_groups))
    return {
        "solved": solved,
        "tasks": n_tasks,
        "passed": passed,
        "attempts": n_attempts,
        "wilson": wilson(solved, n_tasks),
        "task_cluster": pct_bootstrap(task_groups, pass_rate),
        "attempt_cluster": pct_bootstrap(attempt_groups, pass_rate),
    }


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("report", nargs="?", default=DEFAULT)
    args = ap.parse_args(argv)

    report = json.loads(resolve(args.report).read_text(encoding="utf-8"))
    by_arm: dict[str, list[dict]] = defaultdict(list)
    for row in report["results"]:
        by_arm[row["configuration"]].append(row)
    for arm, rows in sorted(by_arm.items()):
        r = intervals_for(rows)
        lo, hi = r["wilson"]
        tlo, thi = r["task_cluster"]
        alo, ahi = r["attempt_cluster"]
        print(
            f"arm {arm}: solved {r['solved']}/{r['tasks']} = {100 * r['solved'] / r['tasks']:.1f}%"
            f" · Wilson [{100 * lo:.1f}%, {100 * hi:.1f}%]"
        )
        print(
            f"  pass rate {r['passed']}/{r['attempts']} = {100 * r['passed'] / r['attempts']:.1f}%"
            f" · task-cluster [{100 * tlo:.1f}%, {100 * thi:.1f}%] width {thi - tlo:.3f}"
            f" · attempt-cluster [{100 * alo:.1f}%, {100 * ahi:.1f}%] width {ahi - alo:.3f}"
        )

    # A synthetic table where every repetition of a task agrees: the correlation the
    # resampling unit has to respect is maximal and the gap between the two widths
    # is visible without any model.
    tasks = [[1.0, 1.0] for _ in range(10)] + [[0.0, 0.0] for _ in range(2)]
    t = pct_bootstrap(tasks, pass_rate)
    a = pct_bootstrap([[x] for g in tasks for x in g], pass_rate)
    print(
        f"synthetic 12 tasks x 2 identical reps (pass rate 20/24):"
        f" task-cluster width {t[1] - t[0]:.3f} · attempt-cluster width {a[1] - a[0]:.3f}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
