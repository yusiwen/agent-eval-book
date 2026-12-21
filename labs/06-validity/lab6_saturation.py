#!/usr/bin/env python3
"""Chapter 6's lab: count saturation on a committed report.

    python3 labs/06-validity/lab6_saturation.py

The m7 cross-vendor run has one arm that solved everything (16/16) and one that did
not (13/16). A 100% on a corpus you cannot see the failures of says nothing about what
the corpus can discriminate; this lab counts both sides from the rows.
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from booklab.companion import load_report  # noqa: E402
from booklab.headroom import headroom_by_arm  # noqa: E402
from booklab.recount import recount  # noqa: E402

REPORT = "reports/m7-2026-11-24/merged.json"


def main() -> int:
    report = load_report(REPORT)
    rows = {r["arm"]: r for r in recount(report)}
    head = {r["arm"]: r for r in headroom_by_arm(report)}

    flash, glm = rows["flash"], rows["glm"]
    print(f"flash solved {flash['solved']}/{flash['tasks']} "
          f"({100 * flash['solved'] / flash['tasks']:.0f}%) · headroom {head['flash']['headroom']}/{flash['tasks']}")
    print(f"glm   solved {glm['solved']}/{glm['tasks']} "
          f"({100 * glm['solved'] / glm['tasks']:.0f}%) · headroom {head['glm']['headroom']}/{glm['tasks']}")

    expectations = [
        (flash["solved"], 16),
        (glm["solved"], 13),
        (head["flash"]["headroom"], 0),
        (head["glm"]["headroom"], 3),
    ]
    for got, want in expectations:
        if got != want:
            print(f"FAIL: got {got}, expected {want}", file=sys.stderr)
            return 1
    print("flash is saturated: a 100% on a corpus it saturates cannot show what the corpus separates")
    print("lab6: ok")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
