#!/usr/bin/env python3
"""Chapter 1's lab: recount a committed report from its own rows.

    python3 labs/01-a-flat-result/lab1_recount.py

Prints the per-arm solved count, pass rate and repeat agreement recomputed from
`results[]`, cross-checked against the report's own configuration block, then the
paired verdict and the exact McNemar threshold ladder. No model, no network.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from booklab.companion import resolve  # noqa: E402
from booklab.headroom import headroom_by_arm  # noqa: E402
from booklab.mcnemar_table import exact_mcnemar  # noqa: E402
from booklab.recount import recount  # noqa: E402

REPORT = "reports/m4-2026-11-21/report.json"


def main() -> int:
    path = resolve(REPORT)
    report = json.loads(path.read_text(encoding="utf-8"))

    rows = {row["arm"]: row for row in recount(report)}
    checks = [
        (rows["flash"]["solved"], 10, "flash solved"),
        (rows["local"]["solved"], 11, "local solved"),
        (round(100 * rows["flash"]["pass_rate"]), 92, "flash pass rate"),
        (round(100 * rows["local"]["pass_rate"]), 96, "local pass rate"),
        (round(100 * rows["flash"]["agreement"]), 83, "flash agreement"),
        (round(100 * rows["local"]["agreement"]), 92, "local agreement"),
    ]
    for got, want, name in checks:
        print(f"{name}: {got} (expected {want})")
        if got != want:
            print(f"FAIL {name}", file=sys.stderr)
            return 1

    paired = json.loads((path.parent / "paired.json").read_text(encoding="utf-8"))
    mc = paired["mcnemar"]
    print(f"paired: p = {mc['p']:.3f}, discordant {mc['discordant']} "
          f"({mc['b']} flash alone, {mc['c']} local)")
    if abs(exact_mcnemar(mc["b"], mc["c"]) - mc["p"]) > 5e-4:
        print("FAIL: recomputed McNemar disagrees with paired.json", file=sys.stderr)
        return 1

    print("all-one-way discordant ladder (12 tasks):")
    for k in (3, 4, 5, 6):
        print(f"  {k} of 12 -> p = {exact_mcnemar(k, 0):.3f}")
    if not exact_mcnemar(6, 0) < 0.05 <= exact_mcnemar(5, 0):
        print("FAIL: 6-to-0 is not the threshold", file=sys.stderr)
        return 1

    merged = json.loads(resolve("reports/m7-2026-11-24/merged.json").read_text(encoding="utf-8"))
    arms = {row["arm"]: row for row in headroom_by_arm(merged)}
    print("m7 headroom from rows: " + ", ".join(
        f"{name} {row['headroom']}/{row['tasks']}" for name, row in sorted(arms.items())
    ))
    print("lab1: ok")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
