#!/usr/bin/env python3
"""The five ideas chapter 3 needs: random variable, expectation, variance, binomial,
sampling distribution — computed on one small example.

The example: four tasks, each solved independently with probability 0.6;
X = number of tasks solved. Then X-bar = the mean over 12 tasks, whose standard
error is the sampling-distribution idea.

    python3 -m booklab.prob
"""

from __future__ import annotations

from math import comb, sqrt

TASKS = 4
P = 0.6


def pmf(n: int, k: int, p: float) -> float:
    return comb(n, k) * p ** k * (1 - p) ** (n - k)


def main() -> int:
    print(f"binomial n={TASKS} p={P:.2f}")
    for k in range(TASKS + 1):
        print(f"  P(X={k}) = {pmf(TASKS, k, P):.4f}")
    values = list(range(TASKS + 1))
    probs = [pmf(TASKS, k, P) for k in values]
    e = sum(k * p for k, p in zip(values, probs))
    var = sum((k - e) ** 2 * p for k, p in zip(values, probs))
    print(f"E[X] = {e:.4f}")
    print(f"Var[X] = {var:.4f}")
    print(f"sd[X] = {sqrt(var):.4f}")
    print(f"P(X = {TASKS}) = {pmf(TASKS, TASKS, P):.4f}")
    p_ge_1 = 1 - pmf(TASKS, 0, P)
    print(f"P(X >= 1) = {p_ge_1:.4f}")
    se = sqrt(P * (1 - P) / 12)
    print(f"sd[Xbar] over 12 tasks = {se:.4f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
