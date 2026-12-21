#!/usr/bin/env python3
"""More resamples sharpen an interval; more repetitions do not add a unit of evidence.

Two demonstrations on the committed m4 rows:
  * a task-clustered bootstrap of the flash pass rate at 200, 2000 and 10000 resamples
    (seed 0) — the interval drifts by a little, never changes its story;
  * the paired task-level contrast (b, c discordant tasks) and the same contrast computed
    after doubling the repetitions while counting attempts as the unit — which changes
    the p-value, because it is the wrong unit.

    python3 -m booklab.resample [reports/.../report.json]
"""

from __future__ import annotations

import sys
from collections import defaultdict

from .companion import load_report
from .mcnemar_table import exact_mcnemar
from .wilson import pass_rate, pct_bootstrap

DEFAULT = "reports/m4-2026-11-21/report.json"
RESAMPLES = (200, 2000, 10000)


def task_solved(rows: list[dict]) -> dict[str, bool]:
    by_task: dict[str, list[dict]] = defaultdict(list)
    for row in rows:
        by_task[row["task"]].append(row)
    return {
        task: sum(1 for r in task_rows if r.get("pass")) * 2 > len(task_rows)
        for task, task_rows in by_task.items()
    }


def main(argv: list[str] | None = None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    rel = argv[0] if argv else DEFAULT
    report = load_report(rel)
    by_arm: dict[str, list[dict]] = defaultdict(list)
    for row in report["results"]:
        by_arm[row["configuration"]].append(row)

    flash = by_arm["flash"]
    grouped: dict[str, list[list[float]]] = defaultdict(list)
    task_rows: dict[str, list[dict]] = defaultdict(list)
    for row in flash:
        task_rows[row["task"]].append(row)
    groups = [[1.0 if r.get("pass") else 0.0 for r in rows] for rows in task_rows.values()]
    widths = []
    for count in RESAMPLES:
        lo, hi = pct_bootstrap(groups, pass_rate, resamples=count, seed=0)
        widths.append(hi - lo)
        print(f"{count} resamples: [{100 * lo:.1f}%, {100 * hi:.1f}%] width {hi - lo:.3f}")
    print(f"max width drift across resample counts: {max(widths) - min(widths):.3f}")

    solved_flash = task_solved(by_arm["flash"])
    solved_local = task_solved(by_arm["local"])
    b = sum(1 for t, ok in solved_flash.items() if ok and not solved_local.get(t, False))
    c = sum(1 for t, ok in solved_local.items() if ok and not solved_flash.get(t, False))
    print(f"paired by task (m4): b={b} c={c} -> exact McNemar p = {exact_mcnemar(b, c):.3f}")
    print(f"reps doubled, attempts counted as units: b={2 * b} c={2 * c}"
          f" -> p = {exact_mcnemar(2 * b, 2 * c):.3f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
