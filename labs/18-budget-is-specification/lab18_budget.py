#!/usr/bin/env python3
"""Chapter 18's lab: run `heval repro` on one committed report with no reference, and
read the per-arm step spread.

    python3 labs/18-budget-is-specification/lab18_budget.py
"""

from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from booklab.companion import companion  # noqa: E402

ENV = {k: v for k, v in os.environ.items() if k != "PYTHONPATH"}


def main() -> int:
    cmd = [sys.executable, "-m", "heval", "repro", "reports/m4-2026-11-21/report.json"]
    proc = subprocess.run(cmd, cwd=str(companion()), env=ENV, capture_output=True, text=True)
    out = proc.stdout + proc.stderr
    for line in out.splitlines():
        if "unstable arm" in line or "No setting differs" in line or "duration-spec" in line:
            print("  " + line)

    if proc.returncode != 1:
        print(f"FAIL: expected exit 1 (unstable arms), got {proc.returncode}", file=sys.stderr)
        return 1
    for needle in (
        "unstable arm(s): `flash` 8/12, `local` 9/12",
        "No setting differs from the reference.",
        "`flash` | `duration-spec` | 2/2 | [12, 21] | 9 | final | **no**",
        "`local` | `t2-ledger` |",
    ):
        if needle not in out:
            print(f"FAIL: expected {needle!r} in the repro output", file=sys.stderr)
            return 1
    print("lab18: ok")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
