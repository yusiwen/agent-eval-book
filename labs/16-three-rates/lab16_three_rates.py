#!/usr/bin/env python3
"""Chapter 16's lab: recompute the three rates from a report's own rows.

    python3 labs/16-three-rates/lab16_three_rates.py
"""

from __future__ import annotations

import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from booklab.companion import load_report  # noqa: E402
from booklab.rates import rates_for  # noqa: E402

REPORT = "reports/m4-2026-11-21/report.json"


def main() -> int:
    report = load_report(REPORT)
    by_arm: dict[str, list[dict]] = defaultdict(list)
    for row in report["results"]:
        by_arm[row["configuration"]].append(row)

    flash = rates_for(by_arm["flash"])
    local = rates_for(by_arm["local"])
    for name, r in (("flash", flash), ("local", local)):
        print(f"{name}: solved {r['solved']}/{r['tasks']} · passes {r['passes']}/{r['rows']}"
              f" · agreed {r['agreed']}/{r['tasks']} · pass@1 {100 * r['pass_at'][1]:.1f}%"
              f" · pass@2 {100 * r['pass_at'][2]:.1f}% · pass^2 {100 * r['pass_hat'][2]:.1f}%")

    checks = [
        (flash["solved"], 10), (flash["passes"], 22), (flash["agreed"], 10),
        (round(100 * flash["pass_at"][1], 1), 91.7),
        (round(100 * flash["pass_at"][2], 1), 100.0),
        (round(100 * flash["pass_hat"][2], 1), 83.3),
        (local["solved"], 11), (local["passes"], 23), (local["agreed"], 11),
        (round(100 * local["pass_hat"][2], 1), 91.7),
    ]
    for got, want in checks:
        if abs(got - want) > 1e-9 if isinstance(got, float) else got != want:
            print(f"FAIL: got {got!r}, expected {want!r}", file=sys.stderr)
            return 1
    # The three rates are three numbers for the same arm and must not collapse:
    # flash solved 83.3%, pass rate 91.7%, agreed 83.3% — close here, different claims.
    if flash["solved"] / flash["tasks"] == flash["passes"] / flash["rows"]:
        print("FAIL: solved and pass rate collapsed on this report", file=sys.stderr)
        return 1
    print("lab16: ok")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
