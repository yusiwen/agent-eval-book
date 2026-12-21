#!/usr/bin/env python3
"""Chapter 27's lab: run `paired` on two arms and read the verdict paragraph; run
`compare` on two reports with no configuration in common and read the refusal.

    python3 labs/27-three-kinds-of-flat/lab27_flat.py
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
    paired = subprocess.run(
        [sys.executable, "-m", "heval", "paired",
         "reports/m7-2026-11-24/arm-flash.json", "reports/m7-2026-11-24/arm-glm.json"],
        cwd=str(companion()), env=ENV, capture_output=True, text=True)
    pout = paired.stdout + paired.stderr
    for line in pout.splitlines():
        if any(k in line for k in ("tasks in common", "Indistinguishable", "could not have said",
                                   "McNemar (exact)", "Pass-rate difference")):
            print("  " + line)

    if paired.returncode != 0:
        print("FAIL: heval paired exited non-zero", file=sys.stderr)
        return 1
    for needle in ("tasks in common: **16**", "**Indistinguishable.**",
                   "it could not have said otherwise", "exact McNemar needs 6",
                   "p = 0.250", "[+0.000, +0.375]"):
        if needle not in pout:
            print(f"FAIL: expected {needle!r} in paired output", file=sys.stderr)
            return 1

    compare = subprocess.run(
        [sys.executable, "-m", "heval", "compare",
         "reports/m4-2026-11-21/report.json", "reports/m5-2026-11-22/merged.json"],
        cwd=str(companion()), env=ENV, capture_output=True, text=True)
    cout = compare.stdout + compare.stderr
    for line in cout.splitlines():
        if "Not comparable" in line:
            print("  " + line)
    if compare.returncode != 0 or "**Not comparable**: the two reports share no configuration." not in cout:
        print("FAIL: compare did not refuse two reports with no shared configuration", file=sys.stderr)
        return 1
    print("lab27: ok")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
