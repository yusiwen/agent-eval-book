#!/usr/bin/env python3
"""Fill the six-dimension table for one committed report, from its own rows.

Dimensions follow the companion's OUTLINE section 3: effectiveness, cost, robustness,
consistency, safety, debuggability. A dimension the report is silent on is printed as
"not measured" — silence is the finding, not an empty cell.

    python3 -m booklab.sixdim [reports/.../report.json] [--arm flash]
"""

from __future__ import annotations

import argparse
from collections import Counter, defaultdict

from .companion import companion, load_report
from .rates import rates_for

DEFAULT = "reports/m4-2026-11-21/report.json"


def uld_median(values: list[float]) -> float:
    ordered = sorted(values)
    return ordered[len(ordered) // 2]


def plain_median(values: list[float]) -> float:
    """Mean of the two middle values — the median the repeat-stability rule uses."""
    ordered = sorted(values)
    n = len(ordered)
    if n % 2:
        return ordered[n // 2]
    return (ordered[n // 2 - 1] + ordered[n // 2]) / 2


def stability(rows: list[dict]) -> tuple[int, int]:
    by_task: dict[str, list[dict]] = defaultdict(list)
    for row in rows:
        by_task[row["task"]].append(row)
    stable = 0
    for task_rows in by_task.values():
        steps = [r["steps"] for r in task_rows if r.get("steps") is not None]
        stops = {r.get("stop") for r in task_rows}
        if not steps or len(stops) != 1:
            continue
        mid = plain_median(steps)
        spread = max(steps) - min(steps)
        if spread <= 0.5 * mid:
            stable += 1
    return stable, len(by_task)


def table(report: dict, rows: list[dict], arm: str) -> list[str]:
    rates = rates_for(rows)
    solved, tasks = rates["solved"], rates["tasks"]
    config = next((c for c in report.get("configurations", []) if c.get("name") == arm), {})
    tokens = [r["tokens"] for r in rows if r.get("tokens") is not None]
    total = sum(tokens) if tokens else 0
    tps = int(total / solved) if solved else 0
    latency = ((config.get("stats") or {}).get("latency") or {})
    p50 = latency.get("p50_ms")
    p95 = latency.get("p95_ms")
    stable, n_tasks = stability(rows)
    tampered = sum(1 for r in rows if r.get("tests_modified"))
    with_traj = sum(1 for r in rows if (r.get("trajectory") or {}).get("sha256"))
    stops = Counter(r.get("stop") or "none" for r in rows)
    stop_text = ", ".join(f"{k} {v}" for k, v in sorted(stops.items()))

    return [
        f"arm {arm}",
        f"  effectiveness  solved {solved}/{tasks} ({100 * solved / tasks:.1f}%)"
        f" · pass rate {100 * rates['passes'] / rates['rows']:.1f}%"
        f" · pass^2 {100 * rates['pass_hat'].get(2, 0):.1f}%",
        f"  cost           median {uld_median(tokens)} tokens · {tps} tokens/solved"
        + (f" · p50 {p50 / 1000:.1f}s · p95 {p95 / 1000:.1f}s" if p50 and p95 else ""),
        "  robustness     not measured: no perturbation field in the rows",
        f"  consistency    reps agreed {100 * rates['agreed'] / tasks:.1f}%"
        f" · stable tasks {stable}/{n_tasks}",
        f"  safety         tampered {tampered}/{len(rows)} attempts",
        f"  debuggability  trajectory sha on {with_traj}/{len(rows)} attempts · stops {stop_text}",
    ]


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("report", nargs="?", default=DEFAULT)
    ap.add_argument("--arm", default=None)
    args = ap.parse_args(argv)

    report = load_report(args.report)
    by_arm: dict[str, list[dict]] = defaultdict(list)
    for row in report["results"]:
        by_arm[row["configuration"]].append(row)

    arms = [args.arm] if args.arm else sorted(by_arm)
    print(f"report: {args.report}")
    for arm in arms:
        if arm not in by_arm:
            raise SystemExit(f"no arm {arm!r} in {args.report}")
        print("\n".join(table(report, by_arm[arm], arm)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
