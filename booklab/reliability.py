#!/usr/bin/env python3
"""Reliability, from a report's per-attempt rows.

An observation = true value + error. On pass/fail rows one can split the variance of
the binary outcome into a between-task part (which tasks are hard) and a within-task
part (the noise you get by repeating the same task). The within-task part is the
unreliability; repeat agreement is its readable, report-level version.

    python3 -m booklab.reliability [reports/.../report.json]
"""

from __future__ import annotations

import argparse
import sys
from collections import defaultdict

from .companion import resolve
import json

DEFAULT = "reports/m4-2026-11-21/report.json"


def variance_parts(rows: list[dict]) -> dict:
    """Total Bernoulli variance split into between-task and within-task parts."""
    by_task: dict[str, list[float]] = defaultdict(list)
    for row in rows:
        by_task[row["task"]].append(1.0 if row["pass"] else 0.0)
    n = sum(len(v) for v in by_task.values())
    if n == 0:
        return {}
    p = sum(sum(v) for v in by_task.values()) / n
    total = p * (1 - p)
    within = sum(len(v) * (sum(v) / len(v)) * (1 - sum(v) / len(v)) for v in by_task.values()) / n
    between = total - within
    agreed = sum(1 for v in by_task.values() if len(set(v)) == 1)
    return {
        "n": n,
        "p": p,
        "total": total,
        "between": between,
        "within": within,
        "agreement": agreed / len(by_task),
        "tasks": len(by_task),
    }


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("report", nargs="?", default=DEFAULT)
    args = ap.parse_args(argv)

    path = resolve(args.report)
    report = json.loads(path.read_text(encoding="utf-8"))
    by_arm: dict[str, list[dict]] = defaultdict(list)
    for row in report["results"]:
        by_arm[row["configuration"]].append(row)

    for arm, rows in sorted(by_arm.items()):
        parts = variance_parts(rows)
        print(
            f"arm {arm}: pass {parts['p']:.3f} · total var {parts['total']:.4f}"
            f" · between-task {parts['between']:.4f} · within-task {parts['within']:.4f}"
        )
        print(f"  agreement {parts['agreement'] * 100:.0f}% of {parts['tasks']} tasks"
              f" · within-share {100 * parts['within'] / parts['total'] if parts['total'] else 0:.1f}%")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
