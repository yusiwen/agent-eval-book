#!/usr/bin/env python3
"""Print where the book stands, and regenerate the progress pages.

Counts are derived from the tree — never typed. Bands are printed with their legend
on every run so the rule is readable from the output rather than from this source:

    LOW   below the band's floor
    ok    inside the band
    deep  above the band's ceiling but not yet split-worthy
    HIGH  far above — the chapter should split, not absorb

    python3 scripts/probe.py            # table + totals
    python3 scripts/probe.py --quiet    # totals only
    python3 scripts/probe.py --progress # rewrite src/{en,zh}/progress.md between markers
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from gate import (  # noqa: E402
    BANDS, LANGS, PROGRESS_END, PROGRESS_START, PROGRESS_LABELS, ROOT,
    band_label, count, front, kind_of, render_progress,
)


def write_progress() -> int:
    """Rewrite the generated block of both progress pages; hand-written prose stays."""
    for lang in LANGS:
        path = ROOT / "src" / lang / "progress.md"
        block = render_progress(ROOT, lang)
        if path.exists():
            text = path.read_text(encoding="utf-8")
        else:
            text = PROGRESS_LABELS[lang]["heading"] + "\n\n" + PROGRESS_START + "\n" + PROGRESS_END + "\n"
        if PROGRESS_START not in text or PROGRESS_END not in text:
            print(f"probe: {path.relative_to(ROOT)} has no progress markers", file=sys.stderr)
            return 1
        before, rest = text.split(PROGRESS_START, 1)
        _, after = rest.split(PROGRESS_END, 1)
        path.write_text(before + PROGRESS_START + "\n" + block + "\n" + PROGRESS_END + after,
                        encoding="utf-8")
        print(f"wrote {path.relative_to(ROOT)}")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quiet", action="store_true")
    ap.add_argument("--progress", action="store_true")
    args = ap.parse_args()

    if args.progress:
        return write_progress()

    rows = []
    counts = {"pages": 0, "status": {}, "evidence": {}}
    for lang in LANGS:
        for page in sorted((ROOT / "src" / lang).glob("*/index.md")):
            slug = page.parent.name
            text = page.read_text(encoding="utf-8")
            fields = front(text)
            status = fields.get("status", "?")
            evidence = fields.get("evidence", "?")
            band = BANDS[kind_of(slug)]
            n = count(lang, text)
            label = "n/a" if band is None else band_label(n, band[lang])
            rows.append((lang, slug, status, evidence, n, label))
            counts["pages"] += 1
            counts["status"][status] = counts["status"].get(status, 0) + 1
            counts["evidence"][evidence] = counts["evidence"].get(evidence, 0) + 1

    if not args.quiet:
        print("legend: LOW below floor · ok in band · deep above ceiling ≤15% · HIGH >15%")
        header = "{:<5}{:<32}{:<9}{:<6}{:>7}  band".format("lang", "slug", "status", "evid", "units")
        print(header)
        for lang, slug, status, evidence, n, label in rows:
            print(f"{lang:<5}{slug:<32}{status:<9}{evidence:<6}{n:>7}  {label}")
        print()
    print(f"pages: {counts['pages']}")
    for key in sorted(counts["status"]):
        print(f"status {key}: {counts['status'][key]}")
    for key in sorted(counts["evidence"]):
        print(f"evidence {key}: {counts['evidence'][key]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
