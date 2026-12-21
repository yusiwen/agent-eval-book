#!/usr/bin/env python3
"""Chapter 26's lab: read the two adapters side by side and the two harnesses' cost rows.

    python3 labs/26-a-second-harness/lab26_adapters.py
"""

from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ENV = {k: v for k, v in os.environ.items() if k != "PYTHONPATH"}


def main() -> int:
    proc = subprocess.run([sys.executable, "-m", "booklab.adapters"], cwd=str(ROOT),
                          env=ENV, capture_output=True, text=True)
    out = proc.stdout + proc.stderr
    for line in out.splitlines():
        print("  " + line)
    if proc.returncode != 0:
        print("FAIL: booklab.adapters exited non-zero", file=sys.stderr)
        return 1
    for needle in (
        "adapters: opencode, tinycode (2)",
        "MODEL_IN_CONFIG: tinycode=True opencode=False",
        "opencode STOP_BY_REASON: stop -> final (1 mapping)",
        "m5 tc-flash: median 28 steps · 328274 tokens",
        "m5 oc-deepseek: median 5 steps · 5941 tokens",
        "median steps ratio: 5.6x · token ratio: 55.3x",
    ):
        if needle not in out:
            print(f"FAIL: expected {needle!r}", file=sys.stderr)
            return 1
    print("lab26: ok")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
