"""Where the pinned companion lives, and how to load one of its reports.

The book never copies `heval/` or `reports/`: it points at the pinned checkout and
reads its committed files. `AGENT_HARNESS_EVAL` overrides the default sibling path
(`../agent-harness-eval` next to this repository).
"""

from __future__ import annotations

import json
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def companion() -> Path:
    override = os.environ.get("AGENT_HARNESS_EVAL")
    path = Path(override).expanduser().resolve() if override else (ROOT.parent / "agent-harness-eval")
    if not path.is_dir():
        raise SystemExit(
            f"booklab: companion not found at {path}. "
            "Clone agent-harness-eval beside this repo, or set AGENT_HARNESS_EVAL."
        )
    return path


def resolve(arg: str) -> Path:
    """A path given relative to the reader's cwd, the repo root, or the companion."""
    candidate = Path(arg)
    for base in (Path.cwd(), ROOT, companion()):
        path = (base / arg) if not candidate.is_absolute() else candidate
        if path.exists():
            return path
    raise SystemExit(f"booklab: {arg} not found (cwd, repo root, companion)")


def load_report(arg: str) -> dict:
    return json.loads(resolve(arg).read_text(encoding="utf-8"))
