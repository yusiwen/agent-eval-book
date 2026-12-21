#!/usr/bin/env python3
"""Copy figures/assets/ into both language trees, which is where mdBook can see them.

Only raster/asset files meant to be referenced as files belong there. Schematic
figures are NOT files: they live in figures/manifest.toml + figures/NN-slug.svg
and are expanded inline into the chapters by scripts/expand-numbers.py, so a
single geometry serves both label editions and nothing is referenced through an
external <img>.

mdBook only copies files that live under a book's `src` directory, so shared
assets are fanned out from figures/assets/ rather than kept by hand. `--check`
reports drift without writing.
"""

from __future__ import annotations

import argparse
import hashlib
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LANGS = ("zh", "en")


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    src = ROOT / "figures" / "assets"
    if not src.is_dir():
        return 0

    drift = 0
    for f in sorted(src.iterdir()):
        if f.is_dir() or f.name.startswith("."):
            continue
        for lang in LANGS:
            dst_dir = ROOT / "src" / lang / "figures"
            dst = dst_dir / f.name
            same = dst.is_file() and sha(dst) == sha(f)
            if same:
                continue
            drift += 1
            if args.check:
                print(f"drift: src/{lang}/figures/{f.name}")
            else:
                dst_dir.mkdir(parents=True, exist_ok=True)
                shutil.copy2(f, dst)
                print(f"synced: src/{lang}/figures/{f.name}")

    if args.check and drift:
        return 1
    if not args.check:
        print(f"sync-assets: {drift} file(s) updated")
    return 0


if __name__ == "__main__":
    sys.exit(main())
