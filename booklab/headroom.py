#!/usr/bin/env python3
"""Headroom, recomputed from a merged report's per-attempt rows.

Headroom = tasks an arm did not solve in every repetition. It is a statement about a
corpus relative to one arm: a saturated arm reports 0 while the same corpus still shows
tasks a weaker arm fails.

    python3 -m booklab.headroom reports/m7-2026-11-24/merged.json
"""

from __future__ import annotations

import argparse
import sys
from collections import defaultdict

from .companion import resolve
import json


def headroom_by_arm(report: dict) -> list[dict]:
    by_arm: dict[str, dict[str, list[dict]]] = defaultdict(lambda: defaultdict(list))
    for row in report["results"]:
        by_arm[row["configuration"]][row["task"]].append(row)
    out = []
    for arm, tasks in by_arm.items():
        hard = []
        for task, reps in sorted(tasks.items()):
            if not all(r["pass"] for r in reps):
                stops = ",".join(sorted({r.get("stop", "?") for r in reps if not r["pass"]}))
                hard.append((task, stops))
        out.append({"arm": arm, "tasks": len(tasks), "headroom": len(hard), "detail": hard})
    return out


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("report")
    args = ap.parse_args(argv)

    path = resolve(args.report)
    report = json.loads(path.read_text(encoding="utf-8"))
    arms = headroom_by_arm(report)
    for row in arms:
        floor = 3
        verdict = "enough" if row["headroom"] >= floor else "too saturated"
        print(f"arm {row['arm']}: headroom {row['headroom']} of {row['tasks']} ({verdict})")
        if row["detail"]:
            names = ", ".join(f"`{t}` ({s})" for t, s in row["detail"])
            print(f"  {row['arm']} headroom tasks: {names}")

    if arms:
        print("summary: " + " · ".join(f"{r['arm']} {r['headroom']}/{r['tasks']}" for r in arms))

    declared = {c["name"]: c for c in report.get("configurations", [])}
    failures = 0
    for row in arms:
        conf = declared.get(row["arm"])
        if conf is None:
            continue
        expected = conf["task_count"] - conf["solved"]
        if row["headroom"] != expected:
            print(f"MISMATCH {row['arm']}: rows say {row['headroom']}, configuration says {expected}",
                  file=sys.stderr)
            failures += 1
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
