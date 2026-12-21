#!/usr/bin/env python3
"""Check a merged report against the batch files it names, row by row.

A merged report that is the concatenation of its attempts — never an average of its
batches — has to be recomputable from the parts it lists. This module reads `sources`,
loads each part, and matches every row; a part that is a copy of the merged report
itself is reported as a self-reference rather than counted as evidence.

    python3 -m booklab.batches [reports/.../merged.json]
"""

from __future__ import annotations

import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

from .companion import companion

DEFAULT = "reports/m7-2026-11-24/merged.json"


def _key(row: dict) -> tuple:
    return (row.get("task"), row.get("configuration"), row.get("rep"))


def _canon(row: dict) -> str:
    return json.dumps(row, sort_keys=True)


def main(argv: list[str] | None = None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    rel = argv[0] if argv else DEFAULT
    root = companion()
    merged = json.loads((root / rel).read_text(encoding="utf-8"))
    merged_rows = merged.get("results", [])
    merged_by_key = {_key(row): _canon(row) for row in merged_rows}
    sources = [s.replace("<repo>/", "") for s in merged.get("sources", [])]

    print(f"report: {rel}")
    print(f"sources named: {len(sources)}")
    surviving: list[tuple[str, list[dict]]] = []
    for src in sources:
        rows = json.loads((root / src).read_text(encoding="utf-8")).get("results", [])
        self_ref = all(merged_by_key.get(_key(r)) == _canon(r) for r in rows) and len(rows) >= len(merged_rows)
        if self_ref:
            print(f"  {src}: {len(rows)} rows — the rendered report itself (self-reference)")
        else:
            print(f"  {src}: {len(rows)} rows")
            surviving.append((src, rows))

    print(f"merged rows: {len(merged_rows)}")
    covered = set()
    for _, rows in surviving:
        for r in rows:
            if merged_by_key.get(_key(r)) == _canon(r):
                covered.add(_key(r))
    print(f"surviving batches: {len(surviving)} ({sum(len(rows) for _, rows in surviving)} rows)")
    print(f"rows matched from surviving batches: {len(covered)}/{len(merged_rows)}")
    missing_tasks = sorted({row["task"] for row in merged_rows
                            if _key(row) not in covered})
    print("tasks without a surviving batch: " + (", ".join(missing_tasks) or "none"))

    by_arm: dict[str, Counter] = defaultdict(Counter)
    for row in merged_rows:
        by_arm[row["configuration"]][row["task"]] += 1
    arms = ", ".join(f"{arm} {len(tasks)} rows" for arm, tasks in sorted(by_arm.items()))
    print(f"arms: {arms} · tasks {len({row['task'] for row in merged_rows})}")
    if missing_tasks:
        print(f"PARTIAL: {len(merged_rows) - len(covered)} row(s) have no surviving batch file")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
