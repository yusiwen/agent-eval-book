#!/usr/bin/env python3
"""Check every facts/numbers.toml record against the source it names.

  kind = companion  -> file under ../agent-harness-eval/<source> must contain <value>;
                       when sha256 is recorded the file must still hash to it
  kind = command    -> run the command (cwd = book root, or the companion when
                       cwd = companion) and require <value> in its stdout
  kind = booklab    -> run `python3 -m <source>` from the book root and require
                       <value> in its stdout
  kind = literature -> nothing to run: require scope and rechecked fields, so a
                       literature claim cannot be pinned without naming its scope

Standard library only.
"""

from __future__ import annotations

import argparse
import hashlib
import os
import shlex
import subprocess
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PIN_FILE = ROOT / "facts/pins.toml"


def pins() -> tuple[Path, str]:
    if not PIN_FILE.exists():
        return ROOT.parent / "agent-harness-eval", ""
    data = tomllib.loads(PIN_FILE.read_text(encoding="utf-8"))
    companion = data.get("companion", {})
    path = (ROOT / companion.get("path", "../agent-harness-eval")).resolve()
    return path, str(companion.get("commit", ""))


def run(cmd: str, cwd: Path) -> tuple[int, str]:
    env = {k: v for k, v in os.environ.items() if k != "PYTHONPATH"}
    proc = subprocess.run(shlex.split(cmd), cwd=str(cwd), env=env,
                          capture_output=True, text=True, timeout=300)
    return proc.returncode, proc.stdout + proc.stderr


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--allow-missing-sibling", action="store_true",
                    help="skip companion checks when the companion is not checked out")
    ap.add_argument("--quiet", action="store_true")
    ap.add_argument("--check-pin", action="store_true", default=True)
    args = ap.parse_args()

    companion, pinned = pins()
    have_sibling = companion.is_dir()
    if not have_sibling and not args.allow_missing_sibling:
        print(f"[FAIL] companion {companion} is not checked out; pass --allow-missing-sibling",
              file=sys.stderr)
        return 1

    errors: list[str] = []
    if have_sibling and pinned:
        code, out = run("git rev-parse --short HEAD", companion)
        head = out.strip().splitlines()[-1] if out.strip() else ""
        if code != 0:
            errors.append(f"pin: git rev-parse failed in {companion}")
        elif not head.startswith(pinned):
            errors.append(f"pin: companion HEAD {head} does not start with pinned {pinned}")

    path = ROOT / "facts/numbers.toml"
    if not path.exists():
        print("[FAIL] facts/numbers.toml is missing", file=sys.stderr)
        return 1
    records = tomllib.loads(path.read_text(encoding="utf-8")).get("number", [])

    checked = skipped = 0
    for rec in records:
        key, value, kind = rec.get("key"), rec.get("value"), rec.get("kind")
        if not key or value is None or kind not in ("companion", "command", "booklab", "literature"):
            errors.append(f"numbers.toml: record {key!r} needs key, value and a valid kind")
            continue
        value = str(value)
        if kind == "literature":
            if not rec.get("scope") or not rec.get("rechecked"):
                errors.append(f"{key}: literature record needs scope and rechecked")
            skipped += 1
            continue
        if kind in ("companion", "command") and not have_sibling:
            skipped += 1
            continue
        if kind == "companion":
            source = rec.get("source")
            if not source:
                errors.append(f"{key}: companion record needs a source")
                continue
            target = companion / source
            if not target.exists():
                errors.append(f"{key}: source {source} does not exist in the companion")
                continue
            body = target.read_text(encoding="utf-8", errors="replace")
            digest = hashlib.sha256(target.read_bytes()).hexdigest()
            if rec.get("sha256") and rec["sha256"] != digest:
                errors.append(f"{key}: sha256 mismatch for {source} (recorded {rec['sha256']}, now {digest})")
            if value not in body:
                errors.append(f"{key}: value {value!r} not found in {source}")
            checked += 1
        elif kind == "command":
            source = rec.get("source")
            if not source:
                errors.append(f"{key}: command record needs a source")
                continue
            cwd = companion if rec.get("cwd") == "companion" else ROOT
            code, out = run(source, cwd)
            if code != 0:
                errors.append(f"{key}: command failed ({code}): {source}")
            elif value not in out:
                errors.append(f"{key}: value {value!r} not in the output of {source}")
            checked += 1
        elif kind == "booklab":
            source = rec.get("source") or f"booklab.{key}"
            command = f"python3 -m {source}"
            code, out = run(command, ROOT)
            if code != 0:
                errors.append(f"{key}: booklab command failed ({code}): {command}")
            elif value not in out:
                errors.append(f"{key}: value {value!r} not in the output of {command}")
            checked += 1

    if errors:
        for e in errors:
            print(f"[FAIL] {e}", file=sys.stderr)
        return 1
    if not args.quiet:
        print(f"number sources: {checked} checked, {skipped} skipped, 0 failed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
