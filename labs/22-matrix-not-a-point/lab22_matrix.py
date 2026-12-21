#!/usr/bin/env python3
"""Chapter 22's lab: read a merged report against the batch files it names.

    python3 labs/22-matrix-not-a-point/lab22_matrix.py
"""

from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ENV = {k: v for k, v in os.environ.items() if k != "PYTHONPATH"}


def main() -> int:
    proc = subprocess.run([sys.executable, "-m", "booklab.batches"], cwd=str(ROOT),
                          env=ENV, capture_output=True, text=True)
    out = proc.stdout + proc.stderr
    for line in out.splitlines():
        print("  " + line)
    if proc.returncode != 0:
        print("FAIL: booklab.batches exited non-zero", file=sys.stderr)
        return 1
    for needle in (
        "sources named: 4",
        "the rendered report itself (self-reference)",
        "surviving batches: 3 (28 rows)",
        "rows matched from surviving batches: 28/32",
        "tasks without a surviving batch: book-store, bowling",
    ):
        if needle not in out:
            print(f"FAIL: expected {needle!r} in the merged-report check", file=sys.stderr)
            return 1
    print("lab22: ok")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
