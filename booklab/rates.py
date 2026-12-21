#!/usr/bin/env python3
"""The three rates a report carries, recomputed from its per-attempt rows.

`solved` is a strict-majority task count, `pass rate` counts attempts, `agreed` counts
tasks whose repetitions all landed on the same side. pass@k and pass^k are the unbiased
estimators with n = a task's attempts and c = its passes.

    python3 -m booklab.rates [reports/.../report.json]
"""

from __future__ import annotations

import argparse
from collections import defaultdict
from math import comb

from .companion import load_report

DEFAULT = "reports/m4-2026-11-21/report.json"


def pass_at_k(n: int, c: int, k: int) -> float | None:
    if k <= 0 or n < k or c < 0 or c > n:
        return None
    if n - c < k:
        return 1.0
    return 1.0 - comb(n - c, k) / comb(n, k)


def pass_hat_k(n: int, c: int, k: int) -> float | None:
    if k <= 0 or n < k or c < 0 or c > n:
        return None
    if c < k:
        return 0.0
    return comb(c, k) / comb(n, k)


def rates_for(rows: list[dict]) -> dict:
    by_task: dict[str, list[dict]] = defaultdict(list)
    for row in rows:
        by_task[row["task"]].append(row)
    tasks = list(by_task.values())
    solved = sum(1 for t in tasks if sum(1 for r in t if r.get("pass")) * 2 > len(t))
    passes = sum(1 for r in rows if r.get("pass"))
    agreed = sum(1 for t in tasks if len({bool(r.get("pass")) for r in t}) == 1)
    max_k = max(len(t) for t in tasks)
    at, hat = {}, {}
    for k in range(1, max_k + 1):
        at_values = [v for t in tasks if (v := pass_at_k(len(t), sum(1 for r in t if r.get("pass")), k)) is not None]
        hat_values = [v for t in tasks if (v := pass_hat_k(len(t), sum(1 for r in t if r.get("pass")), k)) is not None]
        at[k] = sum(at_values) / len(at_values) if at_values else None
        hat[k] = sum(hat_values) / len(hat_values) if hat_values else None
    return {"tasks": len(tasks), "solved": solved, "passes": passes, "rows": len(rows),
            "agreed": agreed, "max_k": max_k, "pass_at": at, "pass_hat": hat}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("report", nargs="?", default=DEFAULT)
    args = ap.parse_args(argv)
    report = load_report(args.report)

    by_arm: dict[str, list[dict]] = defaultdict(list)
    for row in report["results"]:
        by_arm[row["configuration"]].append(row)

    for arm, rows in sorted(by_arm.items()):
        r = rates_for(rows)
        print(f"arm {arm}: solved {r['solved']}/{r['tasks']} = {100 * r['solved'] / r['tasks']:.1f}%"
              f" · pass rate {r['passes']}/{r['rows']} = {100 * r['passes'] / r['rows']:.1f}%"
              f" · agreed {r['agreed']}/{r['tasks']} = {100 * r['agreed'] / r['tasks']:.1f}%")
        parts = []
        for k in range(1, r["max_k"] + 1):
            if r["pass_at"][k] is not None:
                parts.append(f"pass@{k} {100 * r['pass_at'][k]:.1f}%")
        for k in range(1, r["max_k"] + 1):
            if r["pass_hat"][k] is not None:
                parts.append(f"pass^{k} {100 * r['pass_hat'][k]:.1f}%")
        print("  " + " · ".join(parts))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
