#!/usr/bin/env python3
"""Variance components on a small balanced table: how much of a score's spread belongs
to the model, to the harness, to the task, and to their interaction.

The table is synthetic and generated here, deterministically: three harnesses x two
models x four tasks, one score per cell. The teaching point is the expected-mean-square
decomposition of a two-way design with tasks as blocks — the arithmetic the empirical
literature in chapter 7 runs on 22 benchmarks.

    python3 -m booklab.variance
"""

from __future__ import annotations

import random

BASE = 20.0
MODEL = {"M1": 0.0, "M2": 2.0}          # a two-point model gap
HARNESS = {"H1": 35.0, "H2": 55.0, "H3": 65.0}   # the harness moves the score much more
TASK = {"T1": 0.0, "T2": 15.0, "T3": 25.0, "T4": 5.0}
INTERACTION = {("H1", "M2"): 4.0, ("H2", "M2"): -4.0, ("H3", "M2"): 6.0}


def table() -> dict[tuple[str, str, str], float]:
    rng = random.Random(7)
    out: dict[tuple[str, str, str], float] = {}
    for h in HARNESS:
        for m in MODEL:
            for t in TASK:
                out[(h, m, t)] = round(
                    BASE + HARNESS[h] + MODEL[m] + TASK[t]
                    + INTERACTION.get((h, m), 0.0) + rng.randint(-4, 4), 1
                )
    return out


def two_way_anova(cells: dict[tuple[str, str, str], float]) -> dict:
    """Two-way (model x harness) with task as a blocking factor, one obs per cell."""
    hs = sorted({k[0] for k in cells})
    ms = sorted({k[1] for k in cells})
    ts = sorted({k[2] for k in cells})
    nh, nm, nt = len(hs), len(ms), len(ts)
    grand = sum(cells.values()) / len(cells)

    def mean(pred) -> float:
        vals = [v for k, v in cells.items() if pred(k)]
        return sum(vals) / len(vals)

    ss_h = nm * nt * sum((mean(lambda k, h=h: k[0] == h) - grand) ** 2 for h in hs)
    ss_m = nh * nt * sum((mean(lambda k, m=m: k[1] == m) - grand) ** 2 for m in ms)
    ss_t = nh * nm * sum((mean(lambda k, t=t: k[2] == t) - grand) ** 2 for t in ts)
    ss_hm = nt * sum(
        (mean(lambda k, h=h, m=m: k[0] == h and k[1] == m) - grand) ** 2
        for h in hs for m in ms
    )
    # Interaction SS from the two-way weighted marginal terms:
    ss_hm = ss_hm - ss_h - ss_m
    ss_total = sum((v - grand) ** 2 for v in cells.values())
    ss_err = ss_total - ss_h - ss_m - ss_t - ss_hm
    ms_h = ss_h / (nh - 1)
    ms_m = ss_m / (nm - 1)
    ms_t = ss_t / (nt - 1)
    ms_hm = ss_hm / ((nh - 1) * (nm - 1))
    df_err = (nh * nm - 1) * (nt - 1)
    ms_err = ss_err / df_err

    var_err = ms_err
    var_hm = max(0.0, (ms_hm - ms_err) / nt)
    var_h = max(0.0, (ms_h - ms_hm) / (nm * nt))
    var_m = max(0.0, (ms_m - ms_hm) / (nh * nt))
    var_t = max(0.0, (ms_t - ms_err) / (nh * nm))
    total = var_h + var_m + var_t + var_hm + var_err
    return {
        "harness": var_h, "model": var_m, "task": var_t,
        "interaction": var_hm, "residual": var_err, "total": total,
        "means": {
            "H": {h: round(mean(lambda k, h=h: k[0] == h), 1) for h in hs},
            "M": {m: round(mean(lambda k, m=m: k[1] == m), 1) for m in ms},
        },
    }


def main() -> int:
    res = two_way_anova(table())
    total = res["total"]
    print("synthetic table: 3 harnesses x 2 models x 4 tasks, one score per cell")
    for name in ("model", "harness", "interaction", "task", "residual"):
        print(f"component {name:<12} {res[name]:8.2f}  share {100 * res[name] / total:5.1f}%")
    print("harness means:", " ".join(f"{k}={v}" for k, v in res["means"]["H"].items()))
    print("model means:", " ".join(f"{k}={v}" for k, v in res["means"]["M"].items()))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
