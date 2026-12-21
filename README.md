# Agent Evaluation as Measurement

*评估即测量：Agent 的测量设计、判据与结论*

A bilingual (English / 中文) book about **how to measure an agent** — the theory of
measurement behind it, the object, the unit, the metrics, the experiment design, the
grading, and how to read a result — built on one real project, `agent-harness-eval`, whose
every number is recomputable offline.

**Status: pilot.** Three pages per edition exist and are marked `draft`: the preface,
chapter 1 (a real flat result) and chapter 2 (run it yourself, offline). The full outline
is 32 chapters plus five appendices; it is planned in `~/git/agent-eval-book-plan/PLAN.md`.

## Read it

```bash
bash scripts/build.sh      # both editions into book/{en,zh}, plus a landing page
bash scripts/serve.sh      # build, then http://localhost:8080/en/ and /zh/
```

Every number in the prose is a `{{num:key}}` marker expanded from `facts/numbers.toml`;
`scripts/check-numbers.py` re-derives each record from its source — the pinned companion
repository for measured numbers, `booklab/` for the book's own arithmetic.

## Verify it

```bash
bash scripts/verify.sh     # gate + numbers selftests → markers → sources → gate → labs → build
```

Where the book stands is `src/en/progress.md` / `src/zh/progress.md`: a generated table
of each page's status, evidence badge, prose length and band, rewritten by
`python3 scripts/probe.py --progress` and checked by the gate.

The companion is pinned in `facts/pins.toml` (`../agent-harness-eval` at `87c4dc8`). Put it
there, or set `AGENT_HARNESS_EVAL=/path/to/agent-harness-eval`.

## Layout

```
src/en/, src/zh/          the two editions, same slugs, NN-slug/index.md
booklab/                  book-owned arithmetic: recount, headroom, mcnemar_table
labs/NN-slug/labN_*.py    runnable labs; exit code is the verdict
facts/                    numbers.toml (pinned numbers), refs.toml, pending.toml, pins.toml
data/terms.tsv            bilingual term table
scripts/                  gate.py, probe.py, expand-numbers.py, check-numbers.py, build/serve/verify
src/*/progress.md         the generated status table (hand-written framing only)
AUTHORING.md, REVIEW.md   the writing contract and the cold-read checklist
```

## Licences

Prose: CC BY-NC-SA 4.0 (`LICENSE-BOOK.md`). Scripts and labs: MIT (`LICENSE`).
Third-party corpora measured by the companion are referenced, never redistributed.
