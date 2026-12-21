#!/usr/bin/env python3
"""Read the two adapters side by side, and the two harnesses' cost rows.

The contract says what an adapter must provide; the two real modules show where one
harness's assumptions had leaked into it (MODEL_IN_CONFIG, stop vocabulary, trajectory
location) and the committed m5 rows show the harness gap on the same two tasks.

    python3 -m booklab.adapters
"""

from __future__ import annotations

import json
import sys
from collections import defaultdict

from .companion import companion

CONTRACT = ("fingerprint", "prepare_workcopy", "run", "install_hidden", "attempt_from_run")


def main() -> int:
    sys.path.insert(0, str(companion()))
    from heval.adapters import ADAPTERS, opencode, tinycode  # noqa: E402

    print(f"adapters: {', '.join(sorted(ADAPTERS))} ({len(ADAPTERS)})")
    present = [name for name in CONTRACT
               if all(hasattr(mod, name) for mod in (tinycode, opencode))]
    print(f"contract functions present in both: {', '.join(present)} ({len(present)})")
    print(f"MODEL_IN_CONFIG: tinycode={tinycode.MODEL_IN_CONFIG} opencode={opencode.MODEL_IN_CONFIG}")
    mapping = ", ".join(f"{k} -> {v}" for k, v in opencode.STOP_BY_REASON.items())
    print(f"opencode STOP_BY_REASON: {mapping} ({len(opencode.STOP_BY_REASON)} mapping)")

    merged = json.loads((companion() / "reports/m5-2026-11-22/merged.json").read_text(encoding="utf-8"))
    configs = {c["name"]: c for c in merged["configurations"]}
    tc, oc = configs["tc-flash"], configs["oc-deepseek"]
    print(f"m5 tc-flash: median {tc['median_steps']} steps · {tc['median_tokens']} tokens")
    print(f"m5 oc-deepseek: median {oc['median_steps']} steps · {oc['median_tokens']} tokens")
    print(f"median steps ratio: {tc['median_steps'] / oc['median_steps']:.1f}x"
          f" · token ratio: {tc['median_tokens'] / oc['median_tokens']:.1f}x")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
