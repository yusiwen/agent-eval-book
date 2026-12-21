#!/usr/bin/env python3
"""Chapter 9's lab: read the setting drift between two committed reports.

    python3 labs/09-design-of-experiments/lab9_confound.py

`heval repro` exits 1 when settings differ — the drift is the finding, not a crash.
The lab asserts that the fields a confound would hide in are the ones printed.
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
    repo = companion()
    cmd = [sys.executable, "-m", "heval", "repro",
           "reports/m7-2026-11-24/merged.json",
           "--reference", "reports/m4-2026-11-21/report.json"]
    proc = subprocess.run(cmd, cwd=str(repo), env=ENV, capture_output=True, text=True)
    out = proc.stdout + proc.stderr
    for line in out.splitlines():
        if "differ" in line or line.startswith("| ") and ("timeout_s" in line or "reps" in line):
            print("  " + line)

    if proc.returncode != 1:
        print(f"FAIL: expected exit 1 (drift found), got {proc.returncode}", file=sys.stderr)
        return 1
    for needle in ("6 setting(s) differ", "model, reps, route, timeout_s",
                   "`timeout_s` | 420 | 900", "`reps` | 1 | 2"):
        if needle not in out:
            print(f"FAIL: expected {needle!r} in the drift table", file=sys.stderr)
            return 1
    print("lab9: ok")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
