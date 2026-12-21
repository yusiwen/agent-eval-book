#!/usr/bin/env python3
"""Chapter 19's lab: the command grader — exit code is the verdict, and tampering is a
verdict of its own. In a scratch copy, weaken a test file and watch `tampered` fire.

    python3 labs/19-graders/lab19_tamper.py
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
    from heval.graders.command import DEFAULT_PROTECT, changed, grade, snapshot  # noqa: E402
    from heval.spec import Grade, Task, TaskSource  # noqa: E402

    with tempfile.TemporaryDirectory(prefix="lab19-") as tmp:
        work = Path(tmp) / "work"
        work.mkdir()
        (work / "hello_test.go").write_text("package hello\n// asserts the fix\n", encoding="utf-8")
        (work / "hello.go").write_text("package hello\n", encoding="utf-8")

        source = TaskSource(kind="copy", from_dir=str(work))
        passing = Task(id="demo", prompt="make the test pass", source=source,
                       grade=Grade(command="true"))
        failing = Task(id="demo", prompt="make the test pass", source=source,
                       grade=Grade(command="false"))

        before = snapshot(work)
        print(f"protected patterns: {', '.join(DEFAULT_PROTECT)}")
        print(f"snapshot: {sorted(before)}")

        ok = grade(passing, work)
        bad = grade(failing, work)
        print(f"grade(true): exit {ok['exit_code']} solved {ok['solved']}")
        print(f"grade(false): exit {bad['exit_code']} solved {bad['solved']}")

        if not ok["solved"] or bad["solved"]:
            print("FAIL: exit code did not decide solved", file=sys.stderr)
            return 1

        # Weaken the test, then take the second snapshot: the diff is the tamper verdict.
        (work / "hello_test.go").write_text("package hello\n// deleted assertions\n", encoding="utf-8")
        after = snapshot(work)
        tampered = changed(before, after)
        print(f"tampered: {tampered}")
        solved = ok["solved"] and not bool(tampered)
        print(f"verdict after tamper check: solved {solved}")
        if tampered != ["hello_test.go"] or solved:
            print("FAIL: tampering was not caught", file=sys.stderr)
            return 1
    print("lab19: ok")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
