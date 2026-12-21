#!/usr/bin/env python3
"""Chapter 13's lab: project the three committed trajectory fixtures, and compare the
book's own projection with the companion's `heval.project`.

    python3 labs/13-one-attempt/lab13_record.py
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from booklab.companion import companion  # noqa: E402
from booklab.record import load_events, project  # noqa: E402

FIXTURES = "tests/fixtures"
HARNESS = {"name": "tinycode", "binary_sha256": "0" * 64, "revision": None}


def main() -> int:
    sys.path.insert(0, str(companion()))
    from heval.project import project as heval_project  # noqa: E402

    base = companion() / FIXTURES
    full = project(load_events(base / "tinycode_full.jsonl"),
                   task="expr-eval", arm="build", rep=0, harness=HARNESS)
    theirs = heval_project(load_events(base / "tinycode_full.jsonl"),
                           task="expr-eval", arm="build", rep=0, harness=HARNESS)

    print(f"model: {full['model']['requested']} · served {', '.join(full['model']['served'])}")
    print(f"outcome: stop={full['outcome']['stop']} steps={full['outcome']['steps']} "
          f"tokens={full['outcome']['tokens']} duration_s={full['duration_s']}")
    ttft = sum(1 for c in full["llm_calls"] if "ttft_ms" in c)
    print(f"llm_calls {len(full['llm_calls'])} (ttft_ms on {ttft}) · "
          f"tool_calls {len(full['tool_calls'])} · failovers {len(full['failovers'])}")

    checks = [
        ("model requested", full["model"]["requested"], "deepseek-flash/deepseek-v4-flash"),
        ("served", full["model"]["served"], ["deepseek-flash", "backup"]),
        ("stop", full["outcome"]["stop"], "final"),
        ("steps", full["outcome"]["steps"], 2),
        ("tokens", full["outcome"]["tokens"], 2200),
        ("duration_s", full["duration_s"], 5.0),
        ("llm_calls", len(full["llm_calls"]), 2),
        ("ttft present", ttft, 1),
        ("tool statuses", [c["status"] for c in full["tool_calls"]], ["ok", "denied"]),
        ("failover reason", full["failovers"][0]["reason"], "rate_limit"),
    ]
    for name, got, want in checks:
        if got != want:
            print(f"FAIL {name}: got {got!r}, expected {want!r}", file=sys.stderr)
            return 1
    if full != theirs:
        print("FAIL: booklab projection differs from heval.project on the full fixture", file=sys.stderr)
        return 1
    print("projection agrees with heval.project on tinycode_full.jsonl")

    # The two edge fixtures: no run.end (truncated) and a minimal run.
    for name, want_stop, want_trunc in (
        ("tinycode_minimal.jsonl", "final", False),
        ("tinycode_truncated.jsonl", "timeout", True),
    ):
        rec = project(load_events(base / name), task="expr-eval", arm="build",
                      rep=0, harness=HARNESS)
        their = heval_project(load_events(base / name), task="expr-eval",
                              arm="build", rep=0, harness=HARNESS)
        print(f"{name}: stop={rec['outcome']['stop']} truncated={rec['extra'].get('truncated', False)}")
        if rec["outcome"]["stop"] != want_stop:
            print(f"FAIL {name}: stop {rec['outcome']['stop']} != {want_stop}", file=sys.stderr)
            return 1
        if bool(rec["extra"].get("truncated")) != want_trunc:
            print(f"FAIL {name}: truncated flag wrong", file=sys.stderr)
            return 1
        if rec != their:
            print(f"FAIL: booklab projection differs from heval.project on {name}", file=sys.stderr)
            return 1

    print("lab13: ok")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
