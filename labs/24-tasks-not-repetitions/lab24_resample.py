#!/usr/bin/env python3
"""Chapter 24's lab: more resamples sharpen the interval; more repetitions add no unit.

    python3 labs/24-tasks-not-repetitions/lab24_resample.py
"""

from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ENV = {k: v for k, v in os.environ.items() if k != "PYTHONPATH"}


def main() -> int:
    proc = subprocess.run([sys.executable, "-m", "booklab.resample"], cwd=str(ROOT),
                          env=ENV, capture_output=True, text=True)
    out = proc.stdout + proc.stderr
    for line in out.splitlines():
        print("  " + line)
    if proc.returncode != 0:
        print("FAIL: booklab.resample exited non-zero", file=sys.stderr)
        return 1
    for needle in (
        "10000 resamples:",
        "max width drift across resample counts: 0.042",
        "paired by task (m4): b=1 c=2 -> exact McNemar p = 1.000",
        "reps doubled, attempts counted as units: b=2 c=4 -> p = 0.688",
    ):
        if needle not in out:
            print(f"FAIL: expected {needle!r}", file=sys.stderr)
            return 1
    print("lab24: ok")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
