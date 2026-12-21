#!/usr/bin/env python3
"""Chapter 29's lab: aggregate an arm's model calls by outcome class.

    python3 labs/29-whose-latency/lab29_latency.py
"""

from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ENV = {k: v for k, v in os.environ.items() if k != "PYTHONPATH"}


def main() -> int:
    proc = subprocess.run([sys.executable, "-m", "booklab.latency"], cwd=str(ROOT),
                          env=ENV, capture_output=True, text=True)
    out = proc.stdout + proc.stderr
    for line in out.splitlines():
        print("  " + line)
    if proc.returncode != 0:
        print("FAIL: booklab.latency exited non-zero", file=sys.stderr)
        return 1
    for needle in (
        "arm glm: 189 calls",
        "empty 48 (1533.9s)",
        "total 2453.6s · empty share 62.5%",
        "empty completion_tokens: 4096",
        "arm flash: 179 calls",
        "empty share 3.5%",
    ):
        if needle not in out:
            print(f"FAIL: expected {needle!r}", file=sys.stderr)
            return 1
    print("lab29: ok")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
