# AUTHORING.md — how a chapter is written

Contract between the book and `scripts/gate.py`. If a rule here is worth enforcing, it
is a check in the gate; if the gate cannot check it, it is a line in `REVIEW.md`.
Read this whole file before writing a chapter.

## 1. What the book is

A beginner-first book that teaches **how to measure an agent** — the theory of
measurement behind it, the object, the unit, the metrics, the experiment design, the
grading, and how to read a result — using `agent-harness-eval` (`../agent-harness-eval`,
pinned at the commit in `facts/pins.toml`) as the single running example. Every measured
number comes from a committed report of that repository, or from `booklab/` in this one.

Thesis: an agent evaluation is a **measurement design** problem; a score belongs to a
configuration (`score = f(Model, Harness, Task, Environment)`).

Reader: has written a little Python, has never designed an evaluation. No statistics
beyond what chapter 3 derives by hand.

## 2. Two editions, one book

- **English leads.** `src/en/NN-slug/index.md` is written first; `src/zh/NN-slug/index.md`
  is an authored rewrite with the same claim set, the same tables, the same number
  markers and byte-identical code blocks.
- Same slug, same chapter number, same point numbering.
- Code, commands, paths, figure numbers and slugs stay in English in both editions.
- A Chinese term is the one in `data/terms.tsv`.

## 3. Page skeleton — chapters

Every chapter opens with two HTML comments, then the H1, then this order:

````markdown
<!-- status: draft -->
<!-- evidence: M -->

# Chapter N — Title

> **Thesis**: one sentence, refutable. This is what the chapter proves.
>
> **Deliverable**: the concrete thing the reader leaves with.

## What this chapter is about

A few paragraphs from the reader's starting point. No table of contents in prose.
Then the checklist: one `- [ ]` item per `### Point N` section below.

- [ ] first point
- [ ] second point

### Point 1 · same opening words as its checkbox

Prose, a table, a runnable block or an executable sequence, and at least one named
failure mode with its symptom.

### Point 2 · ...

## Self-check

2–3 questions whose answers are in the chapter.

## How this chapter connects

One forward pointer that names the concept being handed off.
````

Chinese headings, in the same order:

```markdown
# 第 N 章　标题

> **论点**：一句话，可被反驳。
>
> **本章交付**：读者带走的具体东西。

## 这一章讲什么
- [ ] 第一个要点
### 要点 1 · 与勾选项相同的开头
## 自测
## 和前后章的关系
```

Rules the gate checks (`skeleton`): thesis + deliverable blockquote lines present; the
four block headings present and in order; section numbers `1..N` contiguous; checkbox
count equals point-section count; no point section before the opening block. The
preface is exempt from the skeleton.

## 4. Front matter and evidence badge

First lines of every page:

```
<!-- status: outline | draft | review | done -->
<!-- evidence: M | D | R | M/R | M/D | R/D | M/R/D | — -->
<!-- lab: labs/NN-slug/labN_name.py | none -->
```

- `status`: only `draft` and beyond are measured against the length band.
- `evidence`: `M` measured (a committed report number), `D` demo (a runnable command),
  `R` route (literature only), `—` for a page that measures nothing (the preface).
- `lab` (required on every chapter, meaning every `NN-` page except the preface): the
  path of the chapter's lab under `labs/<slug>/`, or `none` when the chapter declares
  no program. Both editions carry the identical declaration; the gate fails on a
  mismatch, on a declared file that does not exist, and on a lab file no chapter
  declares.

## 5. Length band — prose only

Counted by `scripts/gate.py`: code blocks, tables, HTML comments and `>` meta lines are
excluded.

| Page | Chinese | English |
|---|---|---|
| chapter (`NN-`, 01–32) | 3,000–4,300 hanzi | 1,800–2,900 words |
| preface (`00-preface`) | 900–2,600 hanzi | 600–1,800 words |
| appendix (`appendix-`) | no band — reference pages, never padded | no band |

Calibrated on chapter 1 of the pilot; `scripts/probe.py` prints the band label per page
(`LOW / ok / deep / HIGH`). Measured at M1 with the gate's own counter: chapter 1 is
1,865 English words / 3,462 hanzi, chapter 2 is 2,007 / 3,037, the preface is 884 / 1,319.
The English floor is tight on chapter 1 — a rewrite should aim 1,900 and up.

## 6. Numbers, facts, quoting

- Every measured number is written `{{num:key}}` in **both** editions; the gate checks
  that each key exists in `facts/numbers.toml` and that both editions carry the same
  key set. Never type the literal value.
- The value renders at build time (`scripts/expand-numbers.py`); the key and value stay
  in the source.
- Prefer the shortest value that reads correctly inline (`10/12`, `92%`, `p = 1.000`).
  Ranges that the page quotes as a unit may be one value (`75%–100%`).
- A literature number carries a `[[ref]]` record in `facts/refs.toml` with `scope` and
  `rechecked`; an unverified source sits in `facts/pending.toml` and is **cited by name
  only** — no bibliographic detail until verified.
- A number that exists in prose but not in the facts file is a defect; a fact that no
  page uses is allowed (it may be quoted later).
- Pin the companion: numbers come from the commit in `facts/pins.toml`.

## 7. Code blocks and labs

- Code blocks are byte-identical across editions (gate `code`).
- An output block is a transcript of a real run — paste what the command printed,
  never an edited version.
- A lab lives at `labs/NN-slug/labN_*.py`, runs with no arguments (or the one declared
  in the chapter), prints the numbers its chapter claims, and exits non-zero on
  mismatch. The exit code is the only verdict.
- A paper exercise carries `labs/NN-slug/NO_CODE.md` instead of a script, and the
  chapter's header line points at that file:
  `<!-- lab: labs/NN-slug/NO_CODE.md -->`. A literature-only chapter (`R`) with no
  exercise at all carries `<!-- lab: none -->` and no directory under `labs/`; the
  gate treats `none` as a declaration of absence, not as a missing lab.
- The chapter header declares the lab (`<!-- lab: labs/<slug>/labN_name.py -->`);
  gate check `labs` enforces declared == existing in both editions.
- `scripts/verify.sh` runs every `labs/*/lab*.py`.

## 8. Figures

Every figure is a schematic **inline SVG** expanded from one master — never an
external SVG or raster through `<img>`.

- `figures/manifest.toml` is the registry: one `[[figure]]` record per figure with
  `num` (sequential 1..N), `slug` (the chapter directory it lives in, one figure
  per chapter), `file` (the master), `title_en` and `title_zh`.
- `figures/NN-slug.svg` is the master: one geometry, two label editions. Every
  `<text>` element carries `data-en="..."` and `data-zh="..."` (inner text is the
  English fallback); the root carries `aria-label="{{figure-title}}"`. No
  `<image>`, no external `href`, no `<tspan>`, no `<style>`. Shapes use the
  classes in `theme/figures.css` (`fig-box`, `fig-box-em`, `fig-box-fill`,
  `fig-line`, `fig-dash`, `fig-label`, `fig-small`, `fig-title`, `fig-mono`), so
  colour comes from the page's CSS variables and the figure works in both themes.
- A chapter refers to its figure with one marker on its own line —
  `{{figure:N}}` — and a prose sentence that names it (`Figure N` in English,
  `图 N` in Chinese). `scripts/expand-numbers.py` swaps the marker for
  `<figure id="fig-NN">` + inline SVG + `<figcaption>` in the staging tree;
  figure numbers stay in English in both editions.
- Numerals inside a master are literal and must match the chapter's own text
  (resolve a `{{num:key}}` marker against `facts/numbers.toml` before writing it
  into an SVG); the gate does not expand number markers inside figure masters.

## 8b. Footnotes

References land on the chapter page as footnotes, not only in Appendix D.

- A footnote label is the source's id in `facts/refs.toml` (`mcnemar1947`,
  `stevens1946`, `ai-agents-that-matter`, …). The first author-year mention of a
  source on a page carries `[^id]`; later mentions on the same page stay plain
  author-year.
- The definition sits at the end of the page, one line per footnote:
  `[^id]: <citation>` where `<citation>` is the record's `citation` string
  verbatim, with URLs wrapped in angle brackets (`<https://doi.org/…>`) so they
  render as links. `scripts/gate.py` compares the text against
  `facts/refs.toml`. Scope and recheck dates stay on Appendix D.
- Both editions carry the same footnote label set on each page, and every ref is
  footnoted in at least one chapter in both editions. Footnote definitions and
  `[^id]` markers are excluded from the prose word count.

## 9. What a writer may touch

- **Only** the two files `src/en/<slug>/index.md` and `src/zh/<slug>/index.md` of the
  assigned chapter, plus `labs/<slug>/` when the brief says so.
- **Never**: `SUMMARY.md`, `facts/*`, `data/terms.tsv`, `scripts/`, `booklab/`,
  other chapters, `AUTHORING.md`, `REVIEW.md`.
- A chapter that needs a fact edited reports it; it does not edit `facts/`.

## 9b. The progress pages

`src/en/progress.md` and `src/zh/progress.md` carry hand-written framing prose and one
generated block between `<!-- progress:start -->` and `<!-- progress:end -->` — a table
of every page's title, evidence, status, prose units and band label, plus a one-line
tally. Never edit the block by hand:

```bash
env -u PYTHONPATH python3 scripts/probe.py --progress
```

Run it **after the last chapter edit of a commit** (any edit to a page's status, title
or length changes the block). Gate check `progress` compares the block with what the
tree says now and fails with the command to re-run.

## 10. Acceptance

```bash
bash scripts/verify.sh          # gate + numbers selftests → markers → sources → gate → labs → build
env -u PYTHONPATH python3 scripts/probe.py             # per-page counts and band labels
env -u PYTHONPATH python3 scripts/probe.py --progress  # regenerate both progress pages
```

Green is the definition of done. On red, read the class: `structure`, `front`,
`length`, `code`, `terms`, `skeleton`, `numbers`, `number markers`, `number sources`,
`build`.
