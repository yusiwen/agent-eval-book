#!/usr/bin/env python3
"""Chapter 25's lab: recompute the companion's milestone states from its PLAN.md.

    python3 labs/25-the-milestone-arc/lab25_milestones.py
"""

from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ENV = {k: v for k, v in os.environ.items() if k != "PYTHONPATH"}


def main() -> int:
    proc = subprocess.run([sys.executable, "-m", "booklab.milestones"], cwd=str(ROOT),
                          env=ENV, capture_output=True, text=True)
    out = proc.stdout + proc.stderr
    for line in out.splitlines():
        print("  " + line)
    if proc.returncode != 0:
        print("FAIL: booklab.milestones exited non-zero", file=sys.stderr)
        return 1
    for needle in (
        "status table: 9 milestones, 9 done, 0 open",
        "days summed from the table: 30 d",
        "M1 row: 0 differences over 108 attempts",
        "reports/: 9 directories, 18 JSON files",
    ):
        if needle not in out:
            print(f"FAIL: expected {needle!r}", file=sys.stderr)
            return 1
    print("lab25: ok")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
