#!/usr/bin/env python3
"""Recompute one report's headline counts from its own per-attempt rows.

This is the book's first arithmetic: everything here comes from `results[]` rows —
one row per attempt — and is checked against the report's own configuration block.
Nothing is run, no model is called; the report is the data.

    python3 -m booklab.recount reports/m4-2026-11-21/report.json
"""

from __future__ import annotations

import argparse
import json
import sys
from collections import defaultdict
from pathlib import Path

from .companion import companion, resolve


def recount(report: dict) -> list[dict]:
    rows = report["results"]
    by_arm: dict[str, list[dict]] = defaultdict(list)
    for row in rows:
        by_arm[row["configuration"]].append(row)
    out = []
    for arm, arm_rows in by_arm.items():
        tasks: dict[str, list[dict]] = defaultdict(list)
        for row in arm_rows:
            tasks[row["task"]].append(row)
        solved = sum(1 for reps in tasks.values() if all(r["pass"] for r in reps))
        agreed = sum(
            1 for reps in tasks.values()
            if len({bool(r["pass"]) for r in reps}) == 1
        )
        passes = sum(1 for r in arm_rows if r["pass"])
        runs = len(arm_rows)
        out.append({
            "arm": arm,
            "tasks": len(tasks),
            "solved": solved,
            "agreed": agreed,
            "passes": passes,
            "runs": runs,
            "pass_rate": passes / runs if runs else 0.0,
            "agreement": agreed / len(tasks) if tasks else 0.0,
        })
    return out


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("report", help="report.json (relative to cwd, repo root or companion)")
    args = ap.parse_args(argv)

    path = resolve(args.report)
    report = json.loads(path.read_text(encoding="utf-8"))
    arms = recount(report)

    failures = 0
    declared = {c["name"]: c for c in report.get("configurations", [])}
    print(f"report: {path.name}")
    for row in arms:
        arm, n_tasks = row["arm"], row["tasks"]
        pct = lambda x: round(100 * x)  # noqa: E731
        line = (
            f"arm {arm}: solved {row['solved']}/{n_tasks}"
            f" · pass rate {pct(row['pass_rate'])}% ({row['passes']}/{row['runs']})"
            f" · agreed {pct(row['agreement'])}% ({row['agreed']}/{n_tasks})"
        )
        print(line)
        conf = declared.get(arm)
        if conf is not None:
            checks = (
                (row["solved"], conf.get("solved"), "solved"),
                (row["passes"], conf.get("passes"), "passes"),
                (row["runs"], conf.get("runs"), "runs"),
            )
            for got, want, name in checks:
                if want is not None and got != want:
                    print(f"  MISMATCH {arm}.{name}: rows say {got}, configuration says {want}")
                    failures += 1
            if conf.get("agreement") is not None and abs(row["agreement"] - conf["agreement"]) > 1e-9:
                print(f"  MISMATCH {arm}.agreement: rows say {row['agreement']}, configuration says {conf['agreement']}")
                failures += 1

    paired_path = path.parent / "paired.json"
    if paired_path.exists():
        paired = json.loads(paired_path.read_text(encoding="utf-8"))
        mc, bs = paired["mcnemar"], paired["bootstrap"]
        print(
            f"verdict {paired['verdict']} · p = {mc['p']:.3f}"
            f" · difference {bs['diff']:+.3f}"
            f" · interval [{bs['low']:+.3f}, {bs['high']:+.3f}]"
            f" · discordant {mc['discordant']} ({mc['b']} {paired['arms'][0]} alone, {mc['c']} {paired['arms'][1]})"
        )
        # Independent check of the one-way split: exact McNemar is 2*sum C(b+c,i)/2^(b+c).
        from math import comb
        n = mc["b"] + mc["c"]
        exact = min(1.0, 2 * sum(comb(n, i) for i in range(min(mc["b"], mc["c"]) + 1)) / 2 ** n) if n else 1.0
        if abs(exact - mc["p"]) > 5e-4:
            print(f"  MISMATCH mcnemar: recomputed {exact:.4f}, recorded {mc['p']:.4f}")
            failures += 1

    if failures:
        print(f"recount: {failures} mismatch(es)", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
