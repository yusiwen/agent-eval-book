#!/usr/bin/env python3
"""Exact McNemar's test, computed from the binomial tail.

Two-sided exact McNemar on b and c discordant pairs:

    p = 2 * sum_{i=0}^{min(b,c)} C(b+c, i) / 2^(b+c)

The book's corpus arithmetic is the special case where every discordant pair leans the
same way (b = k, c = 0): p = 2^(1-k), so 12 tasks need 6-to-0 before p < 0.05.

    python3 -m booklab.mcnemar_table --n 12      # ladder 0..6 discordant of 12
    python3 -m booklab.mcnemar_table --b 1 --c 2 # one task one way, two the other
"""

from __future__ import annotations

import argparse
from math import comb


def exact_mcnemar(b: int, c: int) -> float:
    n = b + c
    if n == 0:
        return 1.0
    tail = sum(comb(n, i) for i in range(min(b, c) + 1)) / 2 ** n
    return min(1.0, 2 * tail)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--n", type=int, default=None, help="corpus size; prints the all-one-way ladder")
    ap.add_argument("--b", type=int, default=None, help="discordant tasks solved by arm A alone")
    ap.add_argument("--c", type=int, default=None, help="discordant tasks solved by arm B alone")
    args = ap.parse_args(argv)

    if args.n is not None:
        print("all-one-way split: k discordant out of n, exact two-sided McNemar")
        for k in range(1, args.n + 1):
            p = exact_mcnemar(k, 0)
            print(f"{k} of {args.n} discordant -> p = {p:.3f}")
            if p < 0.05:
                print(f"min discordant for p < 0.05 at n={args.n}: {k}")
                break
        return 0
    if args.b is not None and args.c is not None:
        print(f"b = {args.b}, c = {args.c} -> p = {exact_mcnemar(args.b, args.c):.3f}")
        return 0
    ap.print_help()
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
