#!/usr/bin/env python3
"""Project a TinyCode trajectory (JSONL) into the harness-neutral Attempt record.

This is booklab's own reading of the mapping table in the companion's `spec/record.md`,
written without importing `heval.project`: the lab compares the two projections on the
same fixture, so agreement is evidence the table was applied the same way twice.

    python3 -m booklab.record [tests/fixtures/tinycode_full.jsonl]
"""

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any, Sequence

from .companion import companion

SPEC_VERSION = 1
DEFAULT = "tests/fixtures/tinycode_full.jsonl"


def load_events(path: Path) -> list[dict]:
    events: list[dict] = []
    for lineno, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        line = line.strip()
        if not line:
            continue
        try:
            events.append(json.loads(line))
        except json.JSONDecodeError as exc:
            raise ValueError(f"{path}:{lineno}: not JSON: {exc}") from exc
    return events


def _of_type(events: Sequence[dict], kind: str) -> list[dict]:
    return [e for e in events if e.get("type") == kind]


def _requested(start: dict) -> str | None:
    provider, model = start.get("provider"), start.get("model")
    if provider and model:
        return f"{provider}/{model}"
    return model or provider or None


def _served(calls: Sequence[dict]) -> list[str]:
    seen: list[str] = []
    for call in calls:
        route = call.get("route") or call.get("model")
        if route and route not in seen:
            seen.append(route)
    return seen


def _llm_call(event: dict) -> dict[str, Any]:
    call: dict[str, Any] = {"step": event.get("step")}
    for key in ("duration_ms", "ttft_ms", "outcome", "tokens", "route"):
        if key in event:
            call[key] = event[key]
    return call


def _tool_call(event: dict) -> dict[str, Any]:
    return {key: event.get(key) for key in
            ("step", "call", "tool", "args", "result", "duration_ms", "status")}


def project(events: Sequence[dict], *, task: str, arm: str, rep: int, harness: dict) -> dict:
    starts = _of_type(events, "run.start")
    if not starts:
        raise ValueError("trajectory has no run.start; it is not a record of a run")
    start = starts[0]
    ends = _of_type(events, "run.end")
    llm = _of_type(events, "llm.call")
    tools = _of_type(events, "tool.call")
    failovers = _of_type(events, "route.failover")

    outcome: dict[str, Any] = {"stop": None, "steps": None, "tokens": None, "cost": []}
    record: dict[str, Any] = {
        "spec": SPEC_VERSION,
        "task": task,
        "arm": arm,
        "rep": rep,
        "harness": dict(harness),
        "model": {"requested": _requested(start), "served": _served(llm)},
        "started_at": start.get("at"),
        "duration_s": None,
        "exit": {"code": None},
        "outcome": outcome,
        "llm_calls": [_llm_call(c) for c in llm],
        "tool_calls": [_tool_call(c) for c in tools],
        "failovers": [{k: e.get(k) for k in ("step", "from", "to", "reason")} for e in failovers],
        "grade": {"command": None, "exit_code": None, "solved": None, "tampered": None},
        "stdout": {"sha256": None, "chars": None},
        "trajectory": {"path": None, "sha256": None},
        "extra": {},
    }
    extra = {key: start.get(key) for key in ("session", "agent", "capture") if start.get(key)}
    if extra:
        record["extra"]["tinycode"] = extra

    if ends:
        end = ends[-1]
        outcome["stop"] = end.get("stop")
        outcome["steps"] = end.get("steps")
        outcome["tokens"] = (end.get("tokens") or {}).get("total_tokens")
        outcome["cost"] = end.get("cost") or []
        if end.get("cost_unknown_calls"):
            record["extra"]["cost_unknown_calls"] = end["cost_unknown_calls"]
        if isinstance(end.get("duration_ms"), (int, float)):
            record["duration_s"] = round(end["duration_ms"] / 1000, 3)
    else:
        outcome["stop"] = "timeout"
        steps = [(c.get("step") or 0) for c in llm]
        outcome["steps"] = (max(steps) + 1) if llm else None
        total, seen = 0, False
        for call in llm:
            value = (call.get("tokens") or {}).get("total_tokens")
            if value is not None:
                total += value
                seen = True
        outcome["tokens"] = total if seen else None
        record["extra"]["truncated"] = True
    return record


def main(argv: list[str] | None = None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    rel = argv[0] if argv else DEFAULT
    path = Path(rel) if Path(rel).is_absolute() else companion() / rel
    events = load_events(path)
    record = project(events, task="expr-eval", arm="build", rep=0, harness={"name": "tinycode"})

    counts = {kind: len(_of_type(events, kind))
              for kind in ("run.start", "llm.call", "tool.call", "route.failover", "run.end")}
    print(f"file: {rel}")
    print("events: " + ", ".join(f"{k} {v}" for k, v in counts.items()))
    print(f"model requested: {record['model']['requested']} · served: {', '.join(record['model']['served'])}")
    print(f"outcome: stop={record['outcome']['stop']} steps={record['outcome']['steps']} "
          f"tokens={record['outcome']['tokens']} duration_s={record['duration_s']}")
    ttft = sum(1 for call in record["llm_calls"] if "ttft_ms" in call)
    statuses = ", ".join(str(call["status"]) for call in record["tool_calls"])
    reasons = ", ".join(str(f.get("reason")) for f in record["failovers"]) or "-"
    print(f"llm_calls: {len(record['llm_calls'])} (ttft_ms present on {ttft}) · "
          f"tool_calls: {len(record['tool_calls'])} (status {statuses}) · "
          f"failovers: {len(record['failovers'])} ({reasons})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
