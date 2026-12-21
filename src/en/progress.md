# Progress

This page is generated, not typed: the table below is rewritten by
`scripts/probe.py --progress` from the status and evidence lines on each page, and
`scripts/gate.py` fails when the block has drifted from the tree. The only human input
is the line at the top of every page (`<!-- status: ... -->`), which is why the table
is the honest place to look for where the book stands.

Bands: `LOW` below the floor · `ok` inside · `deep` above the ceiling by ≤15% ·
`HIGH` too far above — split the chapter. Units are words for English, hanzi for
Chinese; code, tables and blockquotes are not counted.

<!-- progress:start -->
| Page | Evidence | Status | Units | Band |
| --- | --- | --- | --- | --- |
| [Preface](00-preface/index.md) | — | draft | 884 | ok |
| [Chapter 1 — A Real Flat Result](01-a-flat-result/index.md) | M | draft | 1865 | ok |
| [Chapter 2 — Run It Yourself, Offline](02-run-it-yourself/index.md) | D | draft | 2007 | ok |
| [Chapter 3 — The Smallest Statistics Toolkit This Book Needs](03-the-math-you-need/index.md) | D | draft | 2849 | ok |
| [Chapter 4 — Measurement: From an Attribute to a Number](04-measurement/index.md) | M/R | draft | 2896 | ok |
| [Chapter 5 — Error and Reliability: Why One Thing Measures Differently Twice](05-error-and-reliability/index.md) | M/R | draft | 2877 | ok |
| [Chapter 6 — Validity: Are You Measuring the Thing You Named?](06-validity/index.md) | R/M | draft | 2629 | ok |
| [Chapter 7 — Variance Decomposition: Whose Fluctuation Is in the Score](07-variance-decomposition/index.md) | R | draft | 2750 | ok |
| [Chapter 8 — Sampling and Uncertainty: Where an Interval Comes From](08-sampling-and-uncertainty/index.md) | M/D | draft | 2356 | ok |
| [Chapter 9 — Design of Experiments: Controls, Pairing, Randomisation, Ablation](09-design-of-experiments/index.md) | M/R | draft | 2411 | ok |
| [Chapter 10 — Hypothesis Testing: p, Exact McNemar, and Power](10-testing-and-power/index.md) | M/D | draft | 2683 | ok |
| [Chapter 11 — An Agent Is a Model Plus a Harness](11-model-plus-harness/index.md) | R | outline | 12 | LOW |
| [Chapter 12 — A Score Belongs to a Configuration](12-a-score-belongs-to-a-configuration/index.md) | R | outline | 10 | LOW |
| [Chapter 13 — One Attempt, Recorded in a Neutral Vocabulary](13-one-attempt/index.md) | D | outline | 11 | LOW |
| [Chapter 14 — One Task, and the Corpus That Owns It](14-one-task/index.md) | D | outline | 12 | LOW |
| [Chapter 15 — Why Rankings Reverse: Evaluation Is Fit, Not Ability](15-fit-not-ability/index.md) | R | outline | 12 | LOW |
| [Chapter 16 — Three Rates, Not One: pass@k, pass^k, Agreement](16-three-rates/index.md) | M | outline | 11 | LOW |
| [Chapter 17 — Cost Is Part of the Score](17-cost-and-pareto/index.md) | M | outline | 10 | LOW |
| [Chapter 18 — The Budget Is Specification](18-budget-is-specification/index.md) | M | outline | 8 | LOW |
| [Chapter 19 — Grade by Tests First, Judges Last](19-graders/index.md) | M | outline | 10 | LOW |
| [Chapter 20 — Six Dimensions, None Optional](20-six-dimensions/index.md) | M | outline | 8 | LOW |

21 pages · status: draft 11, outline 10 · evidence: D 4, M 6, M/D 2, M/R 3, R 4, R/M 1, — 1
<!-- progress:end -->

How to read the evidence column: `M` measured (a number from a committed report in the
pinned companion), `D` demo (a runnable command), `R` route (literature only), and `—`
for a page that measures nothing.
