#!/usr/bin/env python3
"""Chapter 17's lab: the two definitions of cost per solved task, on committed rows.

    python3 labs/17-cost-and-pareto/lab17_cost.py
"""

from __future__ import annotations

import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from booklab.companion import load_report  # noqa: E402
from booklab.cost import arm_cost  # noqa: E402


def arms_of(report: dict) -> dict[str, list[dict]]:
    out: dict[str, list[dict]] = defaultdict(list)
    for row in report["results"]:
        out[row["configuration"]].append(row)
    return out


def main() -> int:
    m5 = arms_of(load_report("reports/m5-2026-11-22/merged.json"))
    m4 = arms_of(load_report("reports/m4-2026-11-21/report.json"))

    tc, oc = arm_cost(m5["tc-flash"]), arm_cost(m5["oc-deepseek"])
    ratio = tc["median"] / oc["median"]
    print(f"m5 tc-flash median {tc['median']} tokens · oc-deepseek median {oc['median']} tokens"
          f" · ratio {ratio:.1f}x")
    print(f"m5 tokens/solved: tc-flash {tc['tokens_per_solved']} · oc-deepseek {oc['tokens_per_solved']}")

    flash = arm_cost(m4["flash"])
    tiers = {t["tier"]: t for t in flash["tiers"]}
    gap3 = 100 * (tiers[3]["tokens_per_solved"] - flash["tokens_per_solved"]) / tiers[3]["tokens_per_solved"]
    gap2 = 100 * (tiers[2]["tokens_per_solved"] - flash["tokens_per_solved"]) / tiers[2]["tokens_per_solved"]
    print(f"m4 flash tokens/solved: arm {flash['tokens_per_solved']}"
          f" · tier 3 {tiers[3]['tokens_per_solved']} (gap {gap3:.1f}%)"
          f" · tier 2 {tiers[2]['tokens_per_solved']} (gap {abs(gap2):.1f}%)")

    checks = [
        (tc["median"], 328274), (oc["median"], 5941),
        (round(ratio, 1), 55.3),
        (tc["tokens_per_solved"], 185863), (oc["tokens_per_solved"], 5709),
        (flash["tokens_per_solved"], 141174),
        (tiers[3]["tokens_per_solved"], 225386),
        (round(gap3, 1), 37.4),
    ]
    for got, want in checks:
        if abs(got - want) > 1e-6 if isinstance(got, float) else got != want:
            print(f"FAIL: got {got!r}, expected {want!r}", file=sys.stderr)
            return 1
    print("lab17: ok")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
