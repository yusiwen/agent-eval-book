#!/usr/bin/env python3
"""The gate: what a machine can check about a bilingual book.

It checks structure, not argument. A chapter can be perfectly structured and
completely wrong, which is why REVIEW.md exists; but structure is the half that can
be automated, and the half that silently rots when a slug is renamed.

    python3 scripts/gate.py            # full run, non-zero on any problem
    python3 scripts/gate.py --selftest # prove each check can fail
"""

from __future__ import annotations

import argparse
import re
import sys
import tempfile
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LANGS = ("zh", "en")
STATUSES = {"outline", "draft", "review", "done"}
EVIDENCE = {"M", "D", "R", "M/R", "M/D", "R/D", "M/R/D", "—", "-"}
SLUG_RE = re.compile(r"^(?:\d{2}|appendix)-[a-z0-9]+(?:-[a-z0-9]+)*$")
LINK_RE = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")
MARKER_RE = re.compile(r"\{\{num:([A-Za-z0-9_.\-]+)\}\}")

# Length bands by kind of page, in the gate's own units: words for English, hanzi
# for Chinese. Calibrated on chapter 1 of the pilot; only draft and beyond are
# counted, because measuring an outline teaches writers to pad it.
BANDS = {
    "chapter": {"zh": (3000, 4300), "en": (1800, 2900)},
    "preface": {"zh": (900, 2600), "en": (600, 1800)},
    "appendix": None,
}
HANZI = re.compile(r"[\u4e00-\u9fff]")
CODE_RE = re.compile(r"```.*?```", re.S)

SKELETON = {
    "en": {
        "thesis": "> **Thesis**:",
        "deliverable": "> **Deliverable**:",
        "about": "## What this chapter is about",
        "point": r"^### Point (\d+) · ",
        "selfcheck": "## Self-check",
        "connect": "## How this chapter connects",
        "checkbox": r"^\s*- \[[ x]\] ",
    },
    "zh": {
        "thesis": "> **论点**：",
        "deliverable": "> **本章交付**：",
        "about": "## 这一章讲什么",
        "point": r"^### 要点 (\d+) · ",
        "selfcheck": "## 自测",
        "connect": "## 和前后章的关系",
        "checkbox": r"^\s*- \[[ x]\] ",
    },
}


def kind_of(slug: str) -> str:
    if slug.startswith("appendix-"):
        return "appendix"
    if slug == "00-preface":
        return "preface"
    return "chapter"


def problems_structure(root: Path) -> list[str]:
    out: list[str] = []
    summaries = {}
    for lang in LANGS:
        path = root / "src" / lang / "SUMMARY.md"
        if not path.exists():
            out.append(f"missing src/{lang}/SUMMARY.md")
            continue
        targets = [t for _, t in LINK_RE.findall(path.read_text(encoding="utf-8"))]
        summaries[lang] = targets
        for target in targets:
            page = path.parent / target
            if not page.exists():
                out.append(f"{lang}: SUMMARY links a missing page {target}")
            slug = Path(target).parent.name
            if not SLUG_RE.match(slug):
                out.append(f"{lang}: bad slug {slug!r}")
    if len(summaries) == 2:
        left = {Path(t).parent.name for t in summaries["zh"]}
        right = {Path(t).parent.name for t in summaries["en"]}
        for slug in sorted(left - right):
            out.append(f"slug {slug} exists in zh but not en")
        for slug in sorted(right - left):
            out.append(f"slug {slug} exists in en but not zh")
        if len(summaries["zh"]) != len(summaries["en"]):
            out.append(f"page counts differ: zh {len(summaries['zh'])} en {len(summaries['en'])}")
        for lang in LANGS:
            seen = set()
            for target in summaries[lang]:
                slug = Path(target).parent.name
                if slug in seen:
                    out.append(f"{lang}: slug {slug} listed twice")
                seen.add(slug)
            # A page that exists but is not in SUMMARY never reaches the reader.
            for page in (root / "src" / lang).glob("*/index.md"):
                if page.parent.name not in seen:
                    out.append(f"{lang}: {page.relative_to(root)} is not listed in SUMMARY.md")
            # A link line glued under the previous line is a lazy continuation:
            # CommonMark swallows it into the entry above and mdBook drops the page.
            lines = (root / "src" / lang / "SUMMARY.md").read_text(encoding="utf-8").splitlines()
            for index, line in enumerate(lines):
                if "](" not in line or line.lstrip().startswith("- "):
                    continue
                previous = lines[index - 1].strip() if index else ""
                if previous and not previous.startswith("#") and previous != "---":
                    out.append(
                        f"{lang}: SUMMARY line {index + 1} starts a link without a list marker "
                        "right after another line — mdBook swallows it into the entry above"
                    )
    return out


def _pages(root: Path) -> list[Path]:
    return sorted((root / "src").glob("*/*/index.md"))


def front(text: str) -> dict[str, str]:
    found: dict[str, str] = {}
    for line in text.lstrip().splitlines()[:5]:
        m = re.match(r"<!--\s*([a-z]+):\s*(.*?)\s*-->", line.strip())
        if m:
            found[m.group(1)] = m.group(2)
    return found


def problems_front(root: Path) -> list[str]:
    out: list[str] = []
    for page in _pages(root):
        text = page.read_text(encoding="utf-8")
        fields = front(text)
        status = fields.get("status")
        if status is None:
            out.append(f"{page.relative_to(root)}: header needs <!-- status: ... -->")
        elif status not in STATUSES:
            out.append(f"{page.relative_to(root)}: unknown status {status!r}")
        evidence = fields.get("evidence")
        if evidence is None:
            out.append(f"{page.relative_to(root)}: header needs <!-- evidence: M | D | R | ... -->")
        elif evidence not in EVIDENCE:
            out.append(f"{page.relative_to(root)}: unknown evidence badge {evidence!r}")
    return out


def prose(text: str) -> str:
    """Everything the reader actually reads.

    Code, tables, HTML comments and blockquote meta lines are excluded, so a chapter
    cannot hit its band by pasting output or adding a table.
    """
    text = CODE_RE.sub(" ", text)
    text = re.sub(r"<!--.*?-->", " ", text, flags=re.S)
    lines = []
    for line in text.splitlines():
        stripped = line.strip()
        if stripped.startswith("|") or stripped.startswith("<!--"):
            continue
        if stripped.startswith(">"):
            continue
        lines.append(line)
    return "\n".join(lines)


def count(lang: str, text: str) -> int:
    body = prose(text)
    return len(HANZI.findall(body)) if lang == "zh" else len(body.split())


def problems_length(root: Path) -> list[str]:
    out: list[str] = []
    for page in _pages(root):
        lang = page.relative_to(root).parts[1]
        slug = page.parent.name
        band = BANDS[kind_of(slug)]
        if band is None:
            continue
        text = page.read_text(encoding="utf-8")
        if front(text).get("status") == "outline":
            continue
        low, high = band[lang]
        n = count(lang, text)
        if n < low:
            out.append(f"{page.relative_to(root)}: {n} {lang} units, below {low}")
        elif n > high:
            out.append(f"{page.relative_to(root)}: {n} {lang} units, above {high}")
    return out


def code_blocks(text: str) -> list[str]:
    return [block.strip() for block in re.findall(r"```[a-zA-Z]*\n(.*?)```", text, re.S)]


def problems_code_parity(root: Path) -> list[str]:
    out: list[str] = []
    for lang_page in sorted((root / "src" / "zh").glob("*/index.md")):
        slug = lang_page.parent.name
        en_page = root / "src" / "en" / slug / "index.md"
        if not en_page.exists():
            continue
        left = code_blocks(lang_page.read_text(encoding="utf-8"))
        right = code_blocks(en_page.read_text(encoding="utf-8"))
        if left != right:
            out.append(f"{slug}: code blocks differ between editions ({len(left)} zh, {len(right)} en)")
    return out


def problems_terms(root: Path) -> list[str]:
    out: list[str] = []
    path = root / "data" / "terms.tsv"
    if not path.exists():
        return ["missing data/terms.tsv"]
    rows = [r for r in path.read_text(encoding="utf-8").splitlines() if r.strip()]
    if rows[0].split("\t")[:2] != ["zh", "en"]:
        out.append("data/terms.tsv: header must start with zh<TAB>en")
    seen = set()
    for row in rows[1:]:
        cells = row.split("\t")
        if len(cells) < 2:
            out.append(f"data/terms.tsv: row needs at least two columns: {row!r}")
            continue
        if cells[0] in seen:
            out.append(f"data/terms.tsv: duplicate zh term {cells[0]!r}")
        seen.add(cells[0])
    for lang, column in (("zh", 0), ("en", 1)):
        page = root / "src" / lang / "appendix-a-terms" / "index.md"
        if not page.exists():
            continue
        text = page.read_text(encoding="utf-8")
        if front(text).get("status") == "outline":
            continue
        for row in rows[1:]:
            cells = row.split("\t")
            if len(cells) <= column:
                continue
            term = cells[column].strip()
            if term and term not in text:
                out.append(f"appendix-a-terms ({lang}): term {term!r} is missing from the page")
    return out


def problems_skeleton(root: Path) -> list[str]:
    """The chapter skeleton, in order, in both editions.

    The checkbox list is the chapter's table of contents: one box per `### Point N`
    section, numbered 1..N, with the heading carrying the marker `Point N ·`. Counts
    must match, because a drifted checklist is a reader's map to sections that do not
    exist. The preface is exempt: it is a road map, not a chapter.
    """
    out: list[str] = []
    for page in _pages(root):
        lang = page.relative_to(root).parts[1]
        slug = page.parent.name
        if kind_of(slug) != "chapter":
            continue
        text = page.read_text(encoding="utf-8")
        if front(text).get("status") == "outline":
            continue
        rules = SKELETON[lang]
        where = page.relative_to(root)
        for field in ("thesis", "deliverable", "about", "selfcheck", "connect"):
            if rules[field] not in text:
                out.append(f"{where}: missing {field} block ({rules[field]!r})")
        points = [int(n) for n in re.findall(rules["point"], text, re.M)]
        boxes = re.findall(rules["checkbox"], text, re.M)
        if not points:
            out.append(f"{where}: no '### Point N · ...' section")
        elif points != sorted(points) or points != list(range(1, len(points) + 1)):
            out.append(f"{where}: point sections are numbered {points}, expected 1..{len(points)}")
        if len(boxes) != len(points):
            out.append(f"{where}: {len(boxes)} checkbox item(s) but {len(points)} point section(s)")
        order = [text.find(rules[field]) for field in ("about", "selfcheck", "connect")]
        if all(i >= 0 for i in order) and order != sorted(order):
            out.append(f"{where}: block headings are out of order (about, self-check, connection)")
        if points and order[0] >= 0:
            first_point = re.search(rules["point"], text, re.M)
            if first_point and first_point.start() < order[0]:
                out.append(f"{where}: a point section appears before the chapter's opening block")
    return out


def load_facts(root: Path) -> tuple[set[str], list[str]]:
    path = root / "facts" / "numbers.toml"
    if not path.exists():
        return set(), ["missing facts/numbers.toml"]
    data = tomllib.loads(path.read_text(encoding="utf-8"))
    keys: set[str] = set()
    errors: list[str] = []
    for rec in data.get("number", []):
        key = rec.get("key")
        if not key:
            errors.append("facts/numbers.toml: a record is missing key")
            continue
        if key in keys:
            errors.append(f"facts/numbers.toml: duplicate key {key}")
        keys.add(key)
    return keys, errors


def problems_numbers(root: Path) -> list[str]:
    """Every {{num:key}} resolves, and both editions carry the same markers.

    The second half is the one that matters: a number that exists in the English
    chapter and not in the Chinese one is a claim that did not survive the rewrite.
    """
    out: list[str] = []
    keys, errors = load_facts(root)
    out.extend(errors)
    for lang in LANGS:
        for page in sorted((root / "src" / lang).glob("*/index.md")):
            text = page.read_text(encoding="utf-8")
            for key in MARKER_RE.findall(text):
                if key not in keys:
                    out.append(f"{page.relative_to(root)}: unknown number key {key!r}")
    for page in sorted((root / "src" / "en").glob("*/index.md")):
        slug = page.parent.name
        other = root / "src" / "zh" / slug / "index.md"
        if not other.exists():
            continue
        left = sorted(set(MARKER_RE.findall(page.read_text(encoding="utf-8"))))
        right = sorted(set(MARKER_RE.findall(other.read_text(encoding="utf-8"))))
        if left != right:
            out.append(f"{slug}: number markers differ between editions: en {left} zh {right}")
    return out


CHECKS = {
    "structure": problems_structure,
    "front": problems_front,
    "length": problems_length,
    "code": problems_code_parity,
    "terms": problems_terms,
    "skeleton": problems_skeleton,
    "numbers": problems_numbers,
}


def run(root: Path = ROOT) -> dict[str, list[str]]:
    return {name: fn(root) for name, fn in CHECKS.items()}


# --- selftest --------------------------------------------------------------

def body_for(lang: str, filler: str = "word") -> str:
    if lang == "en":
        return ("> **Thesis**: a claim.\n>\n> **Deliverable**: a thing.\n\n"
                "## What this chapter is about\n\n" + (filler + " ") * 1850 +
                "\n\n- [ ] first point\n- [ ] second point\n\n"
                "### Point 1 · first point\n\nsome prose.\n\n"
                "### Point 2 · second point\n\nmore prose.\n\n"
                "## Self-check\n\none question.\n\n"
                "## How this chapter connects\n\nthe next chapter.\n")
    return ("> **论点**：一个论点。\n>\n> **本章交付**：一个交付物。\n\n"
            "## 这一章讲什么\n\n" + ("字" * 3050) +
            "\n\n- [ ] 第一个要点\n- [ ] 第二个要点\n\n"
            "### 要点 1 · 第一个要点\n\n一些正文。\n\n"
            "### 要点 2 · 第二个要点\n\n更多正文。\n\n"
            "## 自测\n\n一个问题。\n\n"
            "## 和前后章的关系\n\n下一章。\n")


def _write_tree(root: Path, *, status="draft", body=None, en=True, code=None,
                evidence="M", markers=("t",), drop_point=False, bad_key=False) -> None:
    for lang in LANGS:
        summary = root / "src" / lang / "SUMMARY.md"
        summary.parent.mkdir(parents=True, exist_ok=True)
        if en or lang == "zh":
            summary.write_text("# Summary\n- [x](01-a-thing/index.md)\n", encoding="utf-8")
        else:
            summary.write_text("# Summary\n", encoding="utf-8")
        page = root / "src" / lang / "01-a-thing" / "index.md"
        page.parent.mkdir(parents=True, exist_ok=True)
        text = f"<!-- status: {status} -->\n<!-- evidence: {evidence} -->\n\n# Chapter 1 — X\n\n"
        text += body if body is not None else body_for(lang)
        if drop_point and lang == "en":
            text = text.replace("### Point 2 · second point", "### Second point")
        if code:
            text += f"\n```bash\n{code[0] if lang == 'zh' else code[1]}\n```\n"
        if bad_key and lang == "en":
            text += "\nA number {{num:missing}} here.\n"
        elif markers and lang == "en":
            text += "\nA number {{num:" + markers[0] + "}} here.\n"
        elif markers and lang == "zh":
            text += "\n一个数字 {{num:" + (markers[-1] if not bad_key else markers[0]) + "}}。\n"
        page.write_text(text, encoding="utf-8")
    if not en:
        (root / "src" / "en" / "01-a-thing" / "index.md").unlink()
    terms = root / "data" / "terms.tsv"
    terms.parent.mkdir(parents=True, exist_ok=True)
    terms.write_text("zh\ten\n测试\tTest\n", encoding="utf-8")
    facts = root / "facts" / "numbers.toml"
    facts.parent.mkdir(parents=True, exist_ok=True)
    facts.write_text('[[number]]\nkey = "t"\nvalue = "1"\nkind = "literature"\n', encoding="utf-8")


def selftest() -> int:
    failures = 0

    def expect(label: str, check: str, needle: str = "", **kwargs) -> None:
        nonlocal failures
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _write_tree(root, **kwargs)
            found = CHECKS[check](root)
            if found and (not needle or any(needle in line for line in found)):
                print(f"ok   {label}")
            else:
                print(f"FAIL {label}: check reported {found}")
                failures += 1

    expect("missing en page is reported", "structure", "exists in zh but not en", en=False)
    expect("unknown status is reported", "front", "unknown status", status="draftt")
    expect("unknown evidence badge is reported", "front", "unknown evidence", evidence="Q")
    expect("short draft is reported", "length", "below", body="word " * 5)
    expect("code drift between editions is reported", "code", "code blocks differ",
           code=("echo a", "echo b"))
    expect("a drifted point heading is reported", "skeleton", "checkbox", drop_point=True)
    expect("an unknown number key is reported", "numbers", "unknown number key", bad_key=True)
    expect("marker parity between editions is reported", "numbers", "markers differ",
           markers=("t", "other"))

    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        _write_tree(root)
        dirty = {name: found for name, found in run(root).items() if found}
        if dirty:
            print(f"FAIL clean tree reports {dirty}")
            failures += 1
        else:
            print("ok   clean tree passes every check")
    return 1 if failures else 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--quiet", action="store_true")
    parser.add_argument("--selftest", action="store_true")
    args = parser.parse_args(argv)

    if args.selftest:
        return selftest()

    result = run(ROOT)
    total = 0
    for name, found in result.items():
        if found:
            total += len(found)
            print(f"[{name}]")
            for line in found:
                print("  " + line)
        elif not args.quiet:
            print(f"[{name}] ok")
    if total:
        print(f"\ngate: {total} problem(s)")
        return 1
    if not args.quiet:
        pages = len(list((ROOT / "src" / "en").glob("*/index.md")))
        print(f"\ngate: clean ({pages} pages x 2 languages)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
