#!/usr/bin/env python3
"""Chapter 8's lab: Wilson intervals and two resampling units on the same statistic.

    python3 labs/08-sampling-and-uncertainty/lab8_intervals.py
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from booklab.companion import load_report  # noqa: E402
from booklab.wilson import (  # noqa: E402
    intervals_for, pass_rate, pct_bootstrap, wilson,
)

REPORT = "reports/m4-2026-11-21/report.json"


def main() -> int:
    lo, hi = wilson(10, 12)
    print(f"Wilson 10/12 = [{100 * lo:.1f}%, {100 * hi:.1f}%]")
    if abs(lo - 0.552) > 0.002 or abs(hi - 0.953) > 0.002:
        print("FAIL: Wilson(10, 12) moved", file=sys.stderr)
        return 1

    report = load_report(REPORT)
    flash = [r for r in report["results"] if r["configuration"] == "flash"]
    stats = intervals_for(flash)
    print(f"flash solved {stats['solved']}/{stats['tasks']} "
          f"pass rate {stats['passed']}/{stats['attempts']}")

    # Synthetic 12 tasks x 2 repetitions where every repetition of a task agrees:
    # the within-task correlation is maximal, so resampling attempts must look narrower.
    tasks = [[1.0, 1.0] for _ in range(10)] + [[0.0, 0.0] for _ in range(2)]
    task_ci = pct_bootstrap(tasks, pass_rate)
    attempt_ci = pct_bootstrap([[x] for g in tasks for x in g], pass_rate)
    tw, aw = task_ci[1] - task_ci[0], attempt_ci[1] - attempt_ci[0]
    print(f"synthetic: task-cluster width {tw:.3f} · attempt-cluster width {aw:.3f}")
    if not (tw > aw + 0.05):
        print("FAIL: task-cluster interval is not wider on the correlated table", file=sys.stderr)
        return 1
    print("lab8: ok")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
