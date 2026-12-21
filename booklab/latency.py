#!/usr/bin/env python3
"""Aggregate an arm's model calls by outcome class — whose latency is it?

A call's `outcome` is `tool_calls`, `final` or `empty` in the record. Summing
duration by class shows whether an arm's wall-clock is spent working or retrying
empty responses; the share is what a report should print beside any latency claim.

    python3 -m booklab.latency [reports/.../merged.json]
"""

from __future__ import annotations

import json
import sys
from collections import defaultdict


def main(argv: list[str] | None = None) -> int:
    sys.path.insert(0, ".")
    from booklab.companion import companion

    argv = list(sys.argv[1:] if argv is None else argv)
    rel = argv[0] if argv else "reports/m7-2026-11-24/merged.json"
    report = json.loads((companion() / rel).read_text(encoding="utf-8"))

    by_arm: dict[str, list[dict]] = defaultdict(list)
    for row in report["results"]:
        by_arm[row["configuration"]].append(row)

    for arm in sorted(by_arm):
        calls = [call for row in by_arm[arm] for call in (row.get("llm_calls") or [])]
        if not calls:
            continue
        total_ms = sum((call.get("duration_ms") or 0) for call in calls)
        classes: dict[str, list[float]] = defaultdict(lambda: [0, 0.0])
        for call in calls:
            oc = call.get("outcome") or "none"
            classes[oc][0] += 1
            classes[oc][1] += (call.get("duration_ms") or 0)
        parts = " · ".join(
            f"{name} {count} ({ms / 1000:.1f}s)" for name, (count, ms) in sorted(classes.items())
        )
        empty = classes.get("empty", [0, 0.0])
        share = 100 * empty[1] / total_ms if total_ms else 0.0
        print(f"arm {arm}: {len(calls)} calls · {parts}")
        print(f"  total {total_ms / 1000:.1f}s · empty share {share:.1f}%")
        comp = sorted((v for v in ((call.get("tokens") or {}).get("completion_tokens")
                                   for call in calls if call.get("outcome") == "empty")
                       if v is not None))
        if comp:
            print(f"  empty completion_tokens: {comp[0]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
