#!/usr/bin/env python3
"""Chapter 28's lab: run `heval headroom` on two committed reports and read the kinds.

    python3 labs/28-failure-classes/lab28_kinds.py
"""

from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ENV = {k: v for k, v in os.environ.items() if k != "PYTHONPATH"}
COMPANION = Path(os.environ.get("AGENT_HARNESS_EVAL", ROOT.parent / "agent-harness-eval"))


def main() -> int:
    m6 = subprocess.run(
        [sys.executable, "-m", "heval", "headroom", "reports/m6-2026-11-21/merged.json"],
        cwd=str(COMPANION), env=ENV, capture_output=True, text=True)
    m7 = subprocess.run(
        [sys.executable, "-m", "heval", "headroom", "reports/m7-2026-11-24/merged.json"],
        cwd=str(COMPANION), env=ENV, capture_output=True, text=True)
    out6, out7 = m6.stdout + m6.stderr, m7.stdout + m7.stderr
    for line in out6.splitlines() + out7.splitlines():
        if any(k in line for k in ("| `flash` |", "| `glm` |", "answered wrongly",
                                   "defeated by a budget", "headroom tasks")):
            print("  " + line)

    # rc 1 on m7 is the verdict (an arm below the floor / too saturated), not a crash.
    if m6.returncode not in (0, 1) or m7.returncode not in (0, 1):
        print("FAIL: heval headroom exited outside {0, 1}", file=sys.stderr)
        return 1
    checks = [
        (out6, "| `flash` | 5 | 15 | enough |"),
        (out6, "**3 were answered wrongly**"),
        (out6, "2 were defeated by a budget or a harness failure alone"),
        (out7, "| `flash` | 0 | 16 | **too saturated** |"),
        (out7, "| `glm` | 3 | 16 | enough |"),
        (out7, "**1 were answered wrongly**"),
    ]
    for text, needle in checks:
        if needle not in text:
            print(f"FAIL: expected {needle!r} in headroom output", file=sys.stderr)
            return 1
    print("lab28: ok")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
