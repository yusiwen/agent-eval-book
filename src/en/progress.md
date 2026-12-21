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
| [Preface](00-preface/index.md) | — | review | 921 | ok |
| [Chapter 1 — A Real Flat Result](01-a-flat-result/index.md) | M | review | 2041 | ok |
| [Chapter 2 — Run It Yourself, Offline](02-run-it-yourself/index.md) | D | review | 2041 | ok |
| [Chapter 3 — The Smallest Statistics Toolkit This Book Needs](03-the-math-you-need/index.md) | D | review | 2856 | ok |
| [Chapter 4 — Measurement: From an Attribute to a Number](04-measurement/index.md) | M/R | review | 2873 | ok |
| [Chapter 5 — Error and Reliability: Why One Thing Measures Differently Twice](05-error-and-reliability/index.md) | M/R | review | 2897 | ok |
| [Chapter 6 — Validity: Are You Measuring the Thing You Named?](06-validity/index.md) | R/M | review | 2661 | ok |
| [Chapter 7 — Variance Decomposition: Whose Fluctuation Is in the Score](07-variance-decomposition/index.md) | R | review | 2701 | ok |
| [Chapter 8 — Sampling and Uncertainty: Where an Interval Comes From](08-sampling-and-uncertainty/index.md) | M/D | review | 2283 | ok |
| [Chapter 9 — Design of Experiments: Controls, Pairing, Randomisation, Ablation](09-design-of-experiments/index.md) | M/R | review | 2417 | ok |
| [Chapter 10 — Hypothesis Testing: p, Exact McNemar, and Power](10-testing-and-power/index.md) | M/D | review | 2702 | ok |
| [Chapter 11 — An Agent Is a Model Plus a Harness](11-model-plus-harness/index.md) | R | review | 2740 | ok |
| [Chapter 12 — A Score Belongs to a Configuration](12-a-score-belongs-to-a-configuration/index.md) | R | review | 2614 | ok |
| [Chapter 13 — One Attempt, Recorded in a Neutral Vocabulary](13-one-attempt/index.md) | D | review | 2885 | ok |
| [Chapter 14 — One Task, and the Corpus That Owns It](14-one-task/index.md) | D | review | 2689 | ok |
| [Chapter 15 — Why Rankings Reverse: Evaluation Is Fit, Not Ability](15-fit-not-ability/index.md) | R | review | 2826 | ok |
| [Chapter 16 — Three Rates, Not One: pass@k, pass^k, Agreement](16-three-rates/index.md) | M | review | 2899 | ok |
| [Chapter 17 — Cost Is Part of the Score](17-cost-and-pareto/index.md) | M | review | 2848 | ok |
| [Chapter 18 — The Budget Is Specification](18-budget-is-specification/index.md) | M | review | 2689 | ok |
| [Chapter 19 — Grade by Tests First, Judges Last](19-graders/index.md) | M | review | 2889 | ok |
| [Chapter 20 — Six Dimensions, None Optional](20-six-dimensions/index.md) | M | review | 2635 | ok |
| [Chapter 21 — Write the Claim Before the Run](21-write-the-claim-first/index.md) | M | review | 2762 | ok |
| [Chapter 22 — A Matrix, Not a Point](22-matrix-not-a-point/index.md) | M | review | 2620 | ok |
| [Chapter 23 — The Corpus Arithmetic: Why Twenty Tasks](23-the-corpus-arithmetic/index.md) | M | review | 2595 | ok |
| [Chapter 24 — Repetitions Do Not Buy Power](24-tasks-not-repetitions/index.md) | M/D | review | 2700 | ok |
| [Chapter 25 — One Project, Nine Milestones: The Whole Run Read Back](25-the-milestone-arc/index.md) | M | review | 2784 | ok |
| [Chapter 26 — A Second Harness Catches Three Assumptions](26-a-second-harness/index.md) | M | review | 2701 | ok |
| [Chapter 27 — Flat Has Three Meanings](27-three-kinds-of-flat/index.md) | M | review | 2709 | ok |
| [Chapter 28 — A Solved Count Cannot Tell You Why: Failure Classes](28-failure-classes/index.md) | M | review | 2794 | ok |
| [Chapter 29 — Whose Latency Is It?](29-whose-latency/index.md) | M | review | 2379 | ok |
| [Chapter 30 — Audit an Evaluation, and Refuse Three Sentences](30-audit-an-evaluation/index.md) | M | review | 2548 | ok |
| [Chapter 31 — When the Agent Is Not a Coding Agent](31-other-agent-shapes/index.md) | R | review | 2589 | ok |
| [Chapter 32 — Evaluation Is Read-Only; RL Changes the Weights](32-from-eval-to-rl/index.md) | R | review | 2544 | ok |
| [Appendix A — Glossary](appendix-a-terms/index.md) | D | review | 153 | n/a |
| [Appendix B — The Three Contracts](appendix-b-spec/index.md) | D | review | 956 | n/a |
| [Appendix C — Command Reference](appendix-c-commands/index.md) | D | review | 502 | n/a |
| [Appendix D — Literature Provenance](appendix-d-evidence/index.md) | R | review | 630 | n/a |
| [Appendix E — What This Book Does Not Measure](appendix-e-not-measured/index.md) | M | review | 559 | n/a |

38 pages · status: review 38 · evidence: D 7, M 16, M/D 3, M/R 3, R 7, R/M 1, — 1
<!-- progress:end -->

How to read the evidence column: `M` measured (a number from a committed report in the
pinned companion), `D` demo (a runnable command), `R` route (literature only), and `—`
for a page that measures nothing.
