# Agent Evaluation as Measurement

*评估即测量：Agent 的测量设计、判据与结论*

A bilingual (English / 中文) book about **how to measure an agent** — the theory of
measurement behind it, the object, the unit, the metrics, the experiment design, the
grading, and how to read a result — built on one real project, `agent-harness-eval`, whose
every number is recomputable offline: no model, no key, no network.

**Read it:** <https://yusiwen.cn/agent-eval-book/> ·
[English](https://yusiwen.cn/agent-eval-book/en/) ·
[中文](https://yusiwen.cn/agent-eval-book/zh/)

**Status: published.** 38 pages per edition — the preface, 32 chapters in six parts, and
Appendices A–E — all `status: done`: written, cold-read (M8), and deployed, with **19
schematic inline-SVG figures** (one master geometry, two label editions in `figures/`) and
**27 footnotes** carrying the full citation of each of the 14 sources at the chapter where
it is first cited. The prose is about 86,000 English words and 126,000 Chinese hanzi
(counted by `scripts/probe.py`); the cold read and its per-page `WEAK` lines are in
`REVIEW-LOG.md`.

## Read it locally

```bash
bash scripts/build.sh      # both editions into book/{en,zh}, plus a landing page
bash scripts/serve.sh      # build, then http://localhost:8080/en/ and /zh/
```

Every measured number in the prose is a `{{num:key}}` marker expanded from
`facts/numbers.toml` (270 pinned records); `scripts/check-numbers.py` re-derives each record
from its source — the pinned companion repository at commit `87c4dc8` for measured numbers,
`booklab/` (17 analysis modules) for the book's own arithmetic, or a command's transcript.
Literature magnitudes enter only through `facts/refs.toml` (14 records, each with a `scope`
and a `rechecked` date) and are reproduced for reference only.

## Verify it

```bash
bash scripts/verify.sh     # gate + numbers selftests → markers → sources → gate → probe → 24 labs → both builds
```

- `scripts/gate.py` — 11 checks across all 38 pages × 2 editions: structure, front matter,
  length bands, code-block parity, glossary terms, chapter skeleton, number-marker parity,
  lab declarations, figure registry/markers, footnote labels/citations, generated progress
  blocks.
- `scripts/probe.py` — page status, evidence badge, prose length and band; `--progress`
  rewrites the generated table in `src/en/progress.md` / `src/zh/progress.md`.
- `labs/` — 24 runnable labs whose exit code is the verdict, plus three paper-only
  `NO_CODE.md` exercises (chapters 4, 21 and 30); chapters 11, 12, 15, 31 and 32 declare
  `lab: none` (literature chapters).

The companion is pinned in `facts/pins.toml` (`../agent-harness-eval` at `87c4dc8`). Put a
clone there, or set `AGENT_HARNESS_EVAL=/path/to/agent-harness-eval`.

CI runs the same `scripts/verify.sh` on every push to `main` and every pull request
(`.github/workflows/ci.yml`); `.github/workflows/pages.yml` verifies, builds and deploys
the site to GitHub Pages.

## Layout

```
src/en/, src/zh/          the two editions, same slugs: 00-preface, 01-…, 32-…, appendix-*
booklab/                  book-owned arithmetic (17 modules: recount, headroom, mcnemar_table, …)
labs/NN-slug/labN_*.py    runnable labs; exit code is the verdict
facts/                    numbers.toml (270 pinned numbers), refs.toml, pending.toml, pins.toml
figures/                  manifest.toml + 19 SVG masters (data-en/data-zh labels), expanded inline
data/terms.tsv            bilingual term table (13 rows), greppable in both editions
scripts/                  gate.py, probe.py, expand-numbers.py, check-numbers.py, build/serve/verify
theme/                    the language switcher and figure styles (lang.css, lang.js, figures.css)
src/*/progress.md         the generated status table (hand-written framing only)
AUTHORING.md, REVIEW.md   the writing contract and the cold-read checklist
REVIEW-LOG.md             the M8 cold read: per-page WEAK lines and findings applied
```

## Licences

Prose: CC BY-NC-SA 4.0 (`LICENSE-BOOK.md`). Scripts and labs: MIT (`LICENSE`).
Third-party corpora measured by the companion are referenced, never redistributed.
