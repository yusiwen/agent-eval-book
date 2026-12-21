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

3 pages · status: draft 3 · evidence: D 1, M 1, — 1
<!-- progress:end -->

How to read the evidence column: `M` measured (a number from a committed report in the
pinned companion), `D` demo (a runnable command), `R` route (literature only), and `—`
for a page that measures nothing.
