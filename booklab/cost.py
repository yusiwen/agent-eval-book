#!/usr/bin/env python3
"""Cost per solved task, recomputed from rows — and the two definitions that differ.

Arm-level: total tokens divided by solved tasks (truncating). Tier-level: the tier block
works from per-task median tokens, so one expensive outlier moves the arm number and not
the tier number. Both are printed, with the gap between them in percent.

    python3 -m booklab.cost reports/m5-2026-11-22/merged.json [more reports…]
"""

from __future__ import annotations

import argparse
from collections import defaultdict
from pathlib import Path

from .companion import companion, load_report


def upper_median(values: list[float]) -> float | None:
    if not values:
        return None
    ordered = sorted(values)
    return ordered[len(ordered) // 2]


def arm_cost(rows: list[dict]) -> dict:
    by_task: dict[str, list[dict]] = defaultdict(list)
    for row in rows:
        by_task[row["task"]].append(row)
    solved = sum(
        1 for t in by_task.values()
        if sum(1 for r in t if r.get("pass")) * 2 > len(t)
    )
    tokens = [r["tokens"] for r in rows if r.get("tokens") is not None]
    total = sum(tokens)
    reps = max((len(t) for t in by_task.values()), default=0)
    return {
        "solved": solved,
        "tasks": len(by_task),
        "median": upper_median(tokens),
        "total": total,
        "tokens_per_solved": int(total / solved) if solved else 0,
        "tiers": tier_cost(by_task, reps),
    }


def tier_cost(by_task: dict[str, list[dict]], reps: int) -> list[dict]:
    tiers: dict[int, list[dict]] = defaultdict(list)
    for rows in by_task.values():
        tier = rows[0].get("tier")
        if tier is None:
            continue
        tiers[tier].append(rows)
    out = []
    for tier, members in sorted(tiers.items()):
        solved = sum(1 for t in members if sum(1 for r in t if r.get("pass")) * 2 > len(t))
        medians = [upper_median([r["tokens"] for r in t if r.get("tokens") is not None])
                   for t in members]
        medians = [m for m in medians if m is not None]
        out.append({
            "tier": tier,
            "tasks": len(members),
            "solved": solved,
            "tokens_per_solved": int(sum(medians) * reps / solved) if solved else 0,
        })
    return out


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("reports", nargs="*", default=["reports/m5-2026-11-22/merged.json"])
    args = ap.parse_args(argv)

    first_medians: list[int] = []
    for rel in args.reports:
        report = load_report(rel)
        print(f"# {rel}")
        by_arm: dict[str, list[dict]] = defaultdict(list)
        for row in report["results"]:
            by_arm[row["configuration"]].append(row)
        medians: dict[str, int] = {}
        for arm, rows in sorted(by_arm.items()):
            r = arm_cost(rows)
            medians[arm] = r["median"] or 0
            print(f"{arm}: median {r['median']} tokens · tokens/solved {r['tokens_per_solved']}"
                  f" · solved {r['solved']}/{r['tasks']}")
            for tier in r["tiers"]:
                gap = (abs(tier["tokens_per_solved"] - r["tokens_per_solved"]) / tier["tokens_per_solved"]
                       if tier["tokens_per_solved"] else 0.0)
                print(f"  tier {tier['tier']}: tokens/solved {tier['tokens_per_solved']}"
                      f" (arm {r['tokens_per_solved']}, gap {100 * gap:.1f}%)")
        positive = {arm: m for arm, m in medians.items() if m > 0}
        if len(positive) >= 2:
            hi = max(positive, key=lambda a: positive[a])
            lo = min(positive, key=lambda a: positive[a])
            print(f"ratio {hi}/{lo} median tokens: {positive[hi] / positive[lo]:.1f}x")
        tps = {arm: r["tokens_per_solved"] for arm, r in
               ((a, arm_cost(rows)) for a, rows in sorted(by_arm.items())) if r["tokens_per_solved"] > 0}
        if len(tps) >= 2:
            hi_t = max(tps, key=lambda a: tps[a])
            lo_t = min(tps, key=lambda a: tps[a])
            print(f"ratio {hi_t}/{lo_t} tokens/solved: {tps[hi_t] / tps[lo_t]:.1f}x")
        first_medians.extend(medians.values())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
