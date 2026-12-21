#!/usr/bin/env python3
"""Chapter 20's lab: fill the six-dimension table for one committed report, from its rows.

    python3 labs/20-six-dimensions/lab20_six.py
"""

from __future__ import annotations

import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from booklab.companion import load_report  # noqa: E402
from booklab.sixdim import table  # noqa: E402

REPORT = "reports/m4-2026-11-21/report.json"


def main() -> int:
    report = load_report(REPORT)
    by_arm: dict[str, list[dict]] = defaultdict(list)
    for row in report["results"]:
        by_arm[row["configuration"]].append(row)

    flash = "\n".join(table(report, by_arm["flash"], "flash"))
    local = "\n".join(table(report, by_arm["local"], "local"))
    print(flash)
    print(local)

    checks = [
        ("solved 10/12", flash),
        ("pass rate 91.7%", flash),
        ("pass^2 83.3%", flash),
        ("stable tasks 8/12", flash),
        ("tampered 0/24 attempts", flash),
        ("stops error 2, final 22", flash),
        ("p50 18.7s", flash),
        ("p95 58.5s", flash),
        ("solved 11/12", local),
        ("pass rate 95.8%", local),
        ("stable tasks 9/12", local),
        ("stops error 1, final 23", local),
        ("robustness     not measured", flash),
    ]
    for needle, text in checks:
        if needle not in text:
            print(f"FAIL: {needle!r} missing from the table", file=sys.stderr)
            return 1
    print("lab20: ok")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
