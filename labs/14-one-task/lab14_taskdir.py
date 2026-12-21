#!/usr/bin/env python3
"""Chapter 14's lab: write a one-task directory in a scratch dir and load it with the
companion's corpus loader (which reads; it never writes).

    python3 labs/14-one-task/lab14_taskdir.py
"""

from __future__ import annotations

import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from booklab.companion import companion  # noqa: E402


def main() -> int:
    sys.path.insert(0, str(companion()))
    from heval.corpus.tinycode import CorpusError, load_corpus, load_module_task  # noqa: E402

    with tempfile.TemporaryDirectory(prefix="lab14-task-") as tmp:
        corpus = Path(tmp)
        task_dir = corpus / "tasks" / "demo"
        task_dir.mkdir(parents=True)
        (task_dir / "PROMPT").write_text("Make the failing test pass.\n", encoding="utf-8")
        (task_dir / "TIER").write_text("1\n", encoding="utf-8")
        (task_dir / "main.go").write_text("package demo\n", encoding="utf-8")

        task = load_module_task(corpus, "demo")
        tasks = load_corpus(corpus)
        print(f"loaded id={task.id} tier={task.tier} grade={task.grade.command!r}")
        print(f"source kind={task.source.kind} exclude={','.join(task.source.exclude)}")
        print(f"corpus tasks: {len(tasks)} ({tasks[0].id})")

        if task.id != "demo" or task.tier != 1:
            print("FAIL: id/tier wrong", file=sys.stderr)
            return 1
        if task.grade.command != "go test ./...":
            print(f"FAIL: grade command {task.grade.command!r}", file=sys.stderr)
            return 1
        if task.source.exclude != ("PROMPT", "TIER"):
            print(f"FAIL: exclude {task.source.exclude!r}", file=sys.stderr)
            return 1
        if len(tasks) != 1:
            print(f"FAIL: corpus returned {len(tasks)} tasks", file=sys.stderr)
            return 1

        # A task without a prompt is refused, not silently accepted.
        (task_dir / "PROMPT").unlink()
        try:
            load_module_task(corpus, "demo")
        except CorpusError:
            print("missing PROMPT -> CorpusError")
        else:
            print("FAIL: a task with no prompt loaded", file=sys.stderr)
            return 1

    print("lab14: ok")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
