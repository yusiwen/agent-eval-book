#!/usr/bin/env python3
"""Chapter 10's lab: exact McNemar from the binomial tail, and the threshold it implies.

    python3 labs/10-testing-and-power/lab10_mcnemar.py
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from booklab.mcnemar_table import exact_mcnemar  # noqa: E402


def main() -> int:
    checks = [
        ("3 of 12 one way", exact_mcnemar(3, 0), 0.25),
        ("4 of 12 one way", exact_mcnemar(4, 0), 0.125),
        ("5 of 12 one way", exact_mcnemar(5, 0), 0.0625),
        ("6 of 12 one way", exact_mcnemar(6, 0), 0.03125),
        ("b=1, c=2", exact_mcnemar(1, 2), 1.0),
    ]
    for name, got, want in checks:
        print(f"{name}: p = {got:.4f}")
        if abs(got - want) > 1e-12:
            print(f"FAIL {name}", file=sys.stderr)
            return 1
    if not (exact_mcnemar(5, 0) > 0.05 > exact_mcnemar(6, 0)):
        print("FAIL: six is not the first all-one-way split under 0.05", file=sys.stderr)
        return 1
    # Symmetry: swapping the two arms cannot change the two-sided p.
    if exact_mcnemar(2, 5) != exact_mcnemar(5, 2):
        print("FAIL: exact McNemar is not symmetric", file=sys.stderr)
        return 1
    print("lab10: ok")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
