#!/usr/bin/env python3
"""Chapter 7's lab: variance components on the synthetic balanced table.

    python3 labs/07-variance-decomposition/lab7_variance.py
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from booklab.variance import table, two_way_anova  # noqa: E402


def main() -> int:
    res = two_way_anova(table())
    total = res["total"]
    shares = {k: 100 * res[k] / total for k in ("model", "harness", "interaction", "task", "residual")}
    for name, share in shares.items():
        print(f"{name:<12} {res[name]:8.2f}  share {share:5.1f}%")
    print("harness means:", " ".join(f"{k}={v}" for k, v in res["means"]["H"].items()))
    print("model means:", " ".join(f"{k}={v}" for k, v in res["means"]["M"].items()))

    # The designed structure: harness dominates, the model gap is a rounding error,
    # and the task block is the second component. If that ever stops holding, the
    # chapter's arithmetic has drifted from the table it is computed on.
    if not (shares["harness"] > 50 and shares["model"] < 2 and shares["task"] > 30):
        print("FAIL: shares no longer match the designed structure", file=sys.stderr)
        return 1
    if not (res["means"]["H"]["H3"] > res["means"]["H"]["H1"] > res["means"]["H"]["H2"] - 30):
        print("FAIL: harness means changed", file=sys.stderr)
        return 1
    print("lab7: ok")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
