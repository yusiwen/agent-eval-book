#!/usr/bin/env python3
"""Chapter 2's lab: the offline suite and the two heval commands, in one run.

    python3 labs/02-run-it-yourself/lab2_run_it_yourself.py

Runs inside the pinned companion checkout (`../agent-harness-eval`, or the path in
AGENT_HARNESS_EVAL): the 191-test suite, `heval paired` on two single-arm reports and
`heval headroom` on their merge. Each output is checked for the line the chapter
quotes. No model, no key, no network.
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


def run(args: list[str], cwd: Path, want: list[str], *, allow_refusal: bool = False) -> bool:
    proc = subprocess.run(args, cwd=str(cwd), env=ENV, capture_output=True, text=True)
    out = proc.stdout + proc.stderr
    print("$ " + " ".join(args))
    for line in out.splitlines():
        if any(w in line for w in want) or "Ran " in line or line.startswith("OK"):
            print("  " + line.strip())
    # `heval headroom` exits non-zero when an arm is below the floor; for this
    # corpus that refusal is the expected result, not a failure of the command.
    code_ok = proc.returncode == 0 or (allow_refusal and proc.returncode == 1)
    ok = code_ok and all(w in out for w in want)
    if not ok:
        print(f"FAIL: returncode {proc.returncode}; missing {[w for w in want if w not in out]}",
              file=sys.stderr)
    return ok


def main() -> int:
    repo = companion()
    ok = True
    ok &= run([sys.executable, "-m", "unittest", "discover", "-s", "tests", "-t", "."],
              repo, ["Ran 191 tests", "OK"])
    ok &= run([sys.executable, "-m", "heval", "paired",
               "reports/m7-2026-11-24/arm-flash.json",
               "reports/m7-2026-11-24/arm-glm.json"],
              repo, ["Indistinguishable", "3 task(s) disagreed", "exact McNemar needs 6", "p = 0.250"])
    ok &= run([sys.executable, "-m", "heval", "headroom", "reports/m7-2026-11-24/merged.json"],
              repo, ["too saturated", "enough"], allow_refusal=True)
    if not ok:
        return 1
    print("lab2: ok")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
