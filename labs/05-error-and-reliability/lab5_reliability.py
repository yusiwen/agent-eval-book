#!/usr/bin/env python3
"""Chapter 5's lab: split the pass/fail variance of one report into between-task and
within-task parts, and check the repeat agreement the report prints.

    python3 labs/05-error-and-reliability/lab5_reliability.py
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from booklab.companion import load_report  # noqa: E402
from booklab.reliability import variance_parts  # noqa: E402

REPORT = "reports/m4-2026-11-21/report.json"


def main() -> int:
    report = load_report(REPORT)
    arms: dict[str, list[dict]] = {}
    for row in report["results"]:
        arms.setdefault(row["configuration"], []).append(row)

    flash = variance_parts(arms["flash"])
    local = variance_parts(arms["local"])
    print(f"flash: pass {flash['p']:.3f} total {flash['total']:.4f} "
          f"between {flash['between']:.4f} within {flash['within']:.4f} "
          f"agreement {100 * flash['agreement']:.0f}%")
    print(f"local: pass {local['p']:.3f} total {local['total']:.4f} "
          f"between {local['between']:.4f} within {local['within']:.4f} "
          f"agreement {100 * local['agreement']:.0f}%")

    checks = [
        (round(100 * flash["agreement"]), 83),
        (round(100 * local["agreement"]), 92),
        (round(flash["total"], 4), 0.0764),
        (round(flash["within"], 4), 0.0417),
        (round(local["total"], 4), 0.0399),
        (round(local["within"], 4), 0.0208),
    ]
    for got, want in checks:
        if got != want:
            print(f"FAIL: got {got}, expected {want}", file=sys.stderr)
            return 1
    # The two parts must add up to the total: that identity is what makes "within-task
    # noise share" a meaningful number at all.
    for name, parts in (("flash", flash), ("local", local)):
        if abs(parts["between"] + parts["within"] - parts["total"]) > 1e-9:
            print(f"FAIL: {name} variance parts do not sum to the total", file=sys.stderr)
            return 1
    print("lab5: ok")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
