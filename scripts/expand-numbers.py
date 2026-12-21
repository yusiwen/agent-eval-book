#!/usr/bin/env python3
"""Expand {{num:key}} and {{figure:N}} markers into a staging copy of each tree.

The sources keep the markers (so the two editions carry the identical marker set
and a number can never differ between them); mdBook sees the expanded copy.
`--check` resolves every marker without writing anything, which is what
verify.sh runs before the build.

Numbers come from facts/numbers.toml; figures from figures/manifest.toml plus the
SVG master it names. A master is one geometry with two label editions: every
<text> element carries `data-en` and `data-zh`, and the root carries
`{{figure-title}}`; this script writes the edition's labels in and wraps the
result in <figure> + <figcaption>. Standard library only.
"""

from __future__ import annotations

import argparse
import html
import re
import shutil
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MARKER_RE = re.compile(r"\{\{num:([A-Za-z0-9_.\-]+)\}\}")
FIGURE_RE = re.compile(r"\{\{figure:(\d+)\}\}")
TEXT_RE = re.compile(r"<text\b([^>]*)>(.*?)</text>", re.S)
FIGURE_TITLE = "{{figure-title}}"


def load_values() -> tuple[dict[str, str], list[str]]:
    values: dict[str, str] = {}
    errors: list[str] = []
    path = ROOT / "facts/numbers.toml"
    if not path.exists():
        return values, ["facts/numbers.toml is missing"]
    data = tomllib.loads(path.read_text(encoding="utf-8"))
    for record in data.get("number", []):
        key = record.get("key")
        value = record.get("value")
        if not key or value is None:
            errors.append("facts/numbers.toml: a number record is missing key or value")
            continue
        if key in values and values[key] != str(value):
            errors.append(f"facts/numbers.toml: key {key} defined twice with different values")
        values[key] = str(value)
    return values, errors


def load_figures() -> tuple[dict[int, dict], list[str]]:
    figures: dict[int, dict] = {}
    errors: list[str] = []
    path = ROOT / "figures/manifest.toml"
    if not path.exists():
        return figures, []
    data = tomllib.loads(path.read_text(encoding="utf-8"))
    for rec in data.get("figure", []):
        num = rec.get("num")
        if not isinstance(num, int):
            errors.append("figures/manifest.toml: a figure record needs an integer num")
            continue
        if num in figures:
            errors.append(f"figures/manifest.toml: figure {num} defined twice")
            continue
        for field in ("slug", "file", "title_en", "title_zh"):
            if not rec.get(field):
                errors.append(f"figures/manifest.toml: figure {num} is missing {field}")
        figures[num] = rec
    return figures, errors


def render_figure(rec: dict, lang: str) -> str:
    """One figure expanded for one edition: inline SVG + caption."""
    svg_path = ROOT / rec["file"]
    master = svg_path.read_text(encoding="utf-8")
    title = rec[f"title_{lang}"]
    if FIGURE_TITLE not in master:
        raise ValueError(f"{rec['file']}: missing {FIGURE_TITLE} placeholder")

    def label(match: re.Match[str]) -> str:
        attrs, inner = match.group(1), match.group(2)
        en = re.search(r'data-en="([^"]*)"', attrs)
        zh = re.search(r'data-zh="([^"]*)"', attrs)
        if not en or not zh:
            raise ValueError(f"{rec['file']}: a <text> element lacks data-en/data-zh")
        text = html.unescape(zh.group(1) if lang == "zh" else en.group(1))
        if not text.strip():
            raise ValueError(f"{rec['file']}: an empty {lang} label")
        return f"<text{attrs}>{html.escape(text, quote=False)}</text>"

    body = TEXT_RE.sub(label, master)
    body = re.sub(r'\s+data-(?:en|zh)="[^"]*"', "", body)
    body = body.replace(FIGURE_TITLE, html.escape(title, quote=True)).strip()
    # mdBook runs chapter markdown through pulldown-cmark: raw HTML is only passed
    # through untouched when it forms one HTML block (a block tag at the start of a
    # line, no blank line inside). A multi-line <svg> gets its lines turned into
    # paragraphs and the shapes are lost, so the whole figure is emitted on one line.
    body = " ".join(body.split())
    caption = f"Figure {rec['num']} — {title}" if lang == "en" else f"图 {rec['num']}　{title}"
    return (
        f'<figure id="fig-{rec["num"]:02d}" class="book-figure">'
        f"{body}"
        f"<figcaption>{html.escape(caption, quote=False)}</figcaption>"
        "</figure>"
    )


def validate_master(rec: dict, errors: list[str]) -> None:
    path = ROOT / rec["file"]
    if not path.is_file():
        errors.append(f"figures/manifest.toml: figure {rec['num']} master {rec['file']} is missing")
        return
    master = path.read_text(encoding="utf-8")
    if "<svg" not in master or "</svg>" not in master:
        errors.append(f"{rec['file']}: no <svg> element")
    if FIGURE_TITLE not in master:
        errors.append(f"{rec['file']}: missing {FIGURE_TITLE} placeholder")
    for bad in ("<image", "href=\"http", "xlink:href"):
        if bad in master:
            errors.append(f"{rec['file']}: forbidden external reference {bad!r}")
    for match in re.finditer(r"<text\b([^>]*)>", master):
        attrs = match.group(1)
        if 'data-en="' not in attrs or 'data-zh="' not in attrs:
            errors.append(f"{rec['file']}: a <text> element lacks data-en/data-zh")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--quiet", action="store_true")
    args = ap.parse_args()

    values, errors = load_values()
    figures, fig_errors = load_figures()
    errors.extend(fig_errors)
    for rec in figures.values():
        validate_master(rec, errors)

    used = 0
    figs_used = 0
    if not args.check:
        shutil.rmtree(ROOT / "tmp/src-en", ignore_errors=True)
        shutil.rmtree(ROOT / "tmp/src-zh", ignore_errors=True)

    for lang in ("en", "zh"):
        src = ROOT / "src" / lang
        if not src.is_dir():
            continue
        for path in sorted(src.rglob("*.md")):
            text = path.read_text(encoding="utf-8")
            keys = MARKER_RE.findall(text)
            for key in keys:
                if key not in values:
                    errors.append(f"{path.relative_to(ROOT)}: unknown number key {key!r}")
            used += len(keys)

            def sub(match: re.Match[str]) -> str:
                return values.get(match.group(1), match.group(0))

            expanded = MARKER_RE.sub(sub, text)

            for num_str in FIGURE_RE.findall(text):
                num = int(num_str)
                if num not in figures:
                    errors.append(f"{path.relative_to(ROOT)}: unknown figure {num}")
            figs_used += len(FIGURE_RE.findall(text))

            def sub_fig(match: re.Match[str]) -> str:
                num = int(match.group(1))
                rec = figures.get(num)
                if rec is None:
                    return match.group(0)
                try:
                    return render_figure(rec, lang)
                except ValueError as exc:
                    errors.append(str(exc))
                    return match.group(0)

            expanded = FIGURE_RE.sub(sub_fig, expanded)
            if not args.check:
                dest = ROOT / "tmp" / f"src-{lang}" / path.relative_to(src)
                dest.parent.mkdir(parents=True, exist_ok=True)
                dest.write_text(expanded, encoding="utf-8")

    if errors:
        for e in errors:
            print(f"[FAIL] {e}", file=sys.stderr)
        return 1
    if not args.quiet:
        print(
            f"numbers: {used} marker(s) resolved against {len(values)} facts; "
            f"figures: {figs_used} marker(s) resolved against {len(figures)} masters"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
