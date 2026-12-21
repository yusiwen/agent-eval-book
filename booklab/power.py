#!/usr/bin/env python3
"""Corpus arithmetic: how many tasks does a paired test need?

Exact two-sided McNemar rejects an all-one-way split only when k discordant tasks give
p = 2^(1-k) < 0.05 — k = 6, whatever the corpus size. The expected number of discordant
tasks is n * q, so a discordance rate q fixes the task count n = ceil(6 / q).

    python3 -m booklab.power
"""

from __future__ import annotations

from math import ceil

THRESHOLD = 0.05


def one_way_p(k: int) -> float:
    return 2.0 ** (1 - k)


def min_discordant() -> int:
    k = 1
    while one_way_p(k) >= THRESHOLD:
        k += 1
    return k


def main() -> int:
    k = min_discordant()
    print(f"exact two-sided McNemar, all one way: p = 2^(1-k) < 0.05 first at k = {k}")
    print(f"expected discordant = n * q; smallest n with n*q >= {k}:")
    for q in (0.10, 0.20, 0.30, 0.50):
        print(f"  q={q:.2f} -> {ceil(k / q)} tasks")
    net = 20
    rate = 0.10
    print(f"headroom at {rate:.0%} of written tasks: {net} headroom tasks need {int(net / rate)} written")
    print(f"12 tasks at q=0.30 -> {12 * 0.30:.1f} discordant expected")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
