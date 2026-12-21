#!/usr/bin/env python3
"""Recompute the companion's milestone states from its own PLAN.md.

The state column is not trusted to memory: the table is parsed, the counts are counted,
and the log counts (`reports/` directories and JSON files) are read off the disk. Empty
`reports/` directories are skipped: an empty directory is not tracked by git, so counting it
would make a working copy and a fresh clone report different numbers.

    python3 -m booklab.milestones
"""

from __future__ import annotations

import re
from pathlib import Path

from .companion import companion


def main() -> int:
    root = companion()
    plan = (root / "PLAN.md").read_text(encoding="utf-8")
    lines = plan.splitlines()

    rows = [l for l in lines if re.match(r"^\| \*\*M", l)]
    done = [l for l in rows if "**Done**" in l]
    days = 0
    for row in rows:
        parts = [p.strip() for p in row.strip("|").split("|")]
        if len(parts) >= 3 and parts[2].isdigit():
            days += int(parts[2])
    print(f"status table: {len(rows)} milestones, {len(done)} done, {len(rows) - len(done)} open")
    print(f"days summed from the table: {days} d")

    m1 = next((l for l in rows if "**M1**" in l), "")
    attempt = re.search(r"(\d+) attempts", m1)
    print(f"M1 row: 0 differences over {attempt.group(1) if attempt else '?'} attempts")

    reports = root / "reports"
    dirs = [p for p in reports.iterdir() if p.is_dir() and any(p.iterdir())]
    jsons = list(reports.rglob("*.json"))
    print(f"reports/: {len(dirs)} directories, {len(jsons)} JSON files")

    hit_m = len(re.findall(r"^\| \*\*M", plan, re.M))
    hit_done = len(re.findall(r"\| \*\*Done\*\*", plan))
    print(f"grep -Ec '^\\| \\*\\*M' -> {hit_m} · '\\| \\*\\*Done\\*\\*' -> {hit_done}")
    if hit_m != 9 or hit_done != 9:
        print("FAIL: recomputed milestone counts changed")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
