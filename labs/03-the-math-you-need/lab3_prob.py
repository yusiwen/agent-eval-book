#!/usr/bin/env python3
"""Chapter 3's lab: hand-compute the binomial example in the chapter.

    python3 labs/03-the-math-you-need/lab3_prob.py

Asserts the five numbers the chapter prints: E[X], Var[X], P(X=4), P(X>=1) and the
standard error of X-bar over 12 tasks.
"""

from __future__ import annotations

import sys
from math import comb, sqrt
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from booklab.prob import P, TASKS, pmf  # noqa: E402


def main() -> int:
    values = list(range(TASKS + 1))
    probs = [pmf(TASKS, k, P) for k in values]
    e = sum(k * p for k, p in zip(values, probs))
    var = sum((k - e) ** 2 * p for k, p in zip(values, probs))
    checks = [
        ("E[X]", round(e, 4), 2.4),
        ("Var[X]", round(var, 4), 0.96),
        ("P(X=4)", round(pmf(TASKS, TASKS, P), 4), 0.1296),
        ("P(X>=1)", round(1 - pmf(TASKS, 0, P), 4), 0.9744),
        ("sd[Xbar] over 12 tasks", round(sqrt(P * (1 - P) / 12), 4), 0.1414),
    ]
    for name, got, want in checks:
        print(f"{name} = {got} (expected {want})")
        if abs(got - want) > 1e-9:
            print(f"FAIL {name}", file=sys.stderr)
            return 1
    # The pmf sums to one, and P(X>=1) = 1 - P(X=0); the two identities a hand
    # computation can check without a calculator.
    total = sum(comb(TASKS, k) * P ** k * (1 - P) ** (TASKS - k) for k in values)
    if abs(total - 1.0) > 1e-12:
        print("FAIL: pmf does not sum to 1", file=sys.stderr)
        return 1
    print("lab3: ok")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
