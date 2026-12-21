#!/usr/bin/env python3
"""Chapter 23's lab: the corpus arithmetic — task count from discordance rate.

    python3 labs/23-the-corpus-arithmetic/lab23_power.py
"""

from __future__ import annotations

import sys
from math import ceil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from booklab.power import min_discordant, one_way_p  # noqa: E402


def main() -> int:
    k = min_discordant()
    print(f"all-one-way McNemar: p < 0.05 first at k = {k} (p(5) = {one_way_p(5):.3f}, p(6) = {one_way_p(6):.3f})")
    rows = [(q, ceil(k / q)) for q in (0.10, 0.20, 0.30, 0.50)]
    for q, n in rows:
        print(f"q={q:.2f} -> n={n} tasks")
    print(f"headroom 10%: {int(20 / 0.10)} written tasks net {20}")
    print(f"12 tasks at q=0.30 -> {12 * 0.30:.1f} discordant expected")

    checks = [
        (k, 6),
        (round(one_way_p(6), 3), 0.031),
        (ceil(6 / 0.30), 20),
        (ceil(6 / 0.10), 60),
        (ceil(6 / 0.50), 12),
        (int(20 / 0.10), 200),
        (round(12 * 0.30, 1), 3.6),
    ]
    for got, want in checks:
        if abs(got - want) > 1e-9 if isinstance(got, float) else got != want:
            print(f"FAIL: got {got!r}, expected {want!r}", file=sys.stderr)
            return 1
    print("lab23: ok")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
