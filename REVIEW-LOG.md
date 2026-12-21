# REVIEW-LOG.md — the cold read (M8)

Date: 2026-12-21. Method: eight read-only reviewers (none wrote the pages they read) ran the
`REVIEW.md` single-chapter checks, the bilingual checks and the numbers/scope checks over all
38 pages × 2 editions, re-ran every quoted transcript and lab against the pinned companion
(`87c4dc8`), and returned a report per page with a mandatory `WEAK` line. The fix wave then
applied every MUST-FIX and the listed SHOULD-FIX items in both editions; all pages were moved
to `status: review` (none left `draft`); `verify.sh` is green.

Tally from the eight reports: pages reviewed 38 (76 files); MUST-FIX 39; SHOULD-FIX 113; NICE
about 40. The MUST-FIX items were: claim-set drift between editions (00, 01, 08, 12, 32), 
logic/arithmetic errors (01, 05, 06, 07, 12, 18, 27, 28), wrong statistic or denominator
(08, 09, 17, 20), transcript mismatch or stale block (02), wrong file/attribution (12, 21, 25,
29, 30), unmarked measured literals (01), mislabelled evidence badge (30 `D`→`M`), missing
author-year citations in an R chapter (31), wrong field names (04, 14, B), source-of-truth
drift (A, C), and one invalid scale classification (04).

| Page | Status | Badge | EN words | ZH hanzi | WEAK |
| --- | --- | --- | --- | --- | --- |
| `00-preface` | review | — | 921 | 1319 | The two process promises (every number from one real project; every number in prose is a marker) are the weakest place — no gate checks literal numbers or literature provenance. [fixed in M8: narrowed to measured numbers quoted from reports] |
| `01-a-flat-result` | review | M | 2041 | 3530 | Point 3's 'at most one task' argument was inherited from PLAN.md's 'agree on 17 of 18'; the EN conditional hid it and the ZH stated it outright. [fixed in M8: two-way split + corpus bound] |
| `02-run-it-yourself` | review | D | 2041 | 3075 | The point-6 compare row was mis-sorted relative to Appendix C, and the booklab.headroom transcript predated the tool's summary line. [fixed in M8] |
| `03-the-math-you-need` | review | D | 2856 | 4056 | The counter-example is an invented base-rate history, disclosed and arithmetically right; a paper derivation has no companion failure to quote. |
| `04-measurement` | review | M/R | 2873 | 4257 | The interval-scale row was the one substantive factual error in the taxonomy (a step count justified by an index argument). [fixed in M8: time of day] |
| `05-error-and-reliability` | review | M/R | 2897 | 4295 | Point 5's validity contrast is a 'Suppose…' construction rather than a recorded failure; the chapter's real evidence is the M4 split and the vacuous M7 one-draw agreement. |
| `06-validity` | review | R/M | 2661 | 4105 | Point 5's arithmetic assumed any competent configuration solves at least the baseline's 17 tasks; now stated as an assumption. [fixed in M8] |
| `07-variance-decomposition` | review | R | 2701 | 3681 | The counter-example is a synthetic 2×2 table and a literature summary, not a recorded failure; the arithmetic is clean but no observed instance of buying the wrong axis. |
| `08-sampling-and-uncertainty` | review | M/D | 2283 | 3256 | The failure is demonstrated only on the synthetic table; the real M4 report prints identical task- and attempt-cluster widths, so the wrong-unit shift is never seen in the book's own data. |
| `09-design-of-experiments` | review | M/R | 2417 | 3604 | Point 6 restated Point 2's max_steps evidence almost verbatim rather than introducing a new failure. |
| `10-testing-and-power` | review | M/D | 2702 | 3696 | Power is asserted from the b+c formula and one quoted PLAN sentence; the chapter never computes a power figure for any discordance rate, so the reader can compute the threshold but not their own power. |
| `11-model-plus-harness` | review | R | 2740 | 3765 | The load-bearing numbers arrive second-hand through one literature synthesis the book cannot recheck; no single pair is opened, so the discipline of carrying scopes is described, not demonstrated. |
| `13-one-attempt` | review | D | 2885 | 4083 | The thesis's load-bearing word 'independent' carries two implementations of one mapping table by the same author on three fixtures; agreement shows one reading, not two independent readers converging. |
| `14-one-task` | review | D | 2689 | 3895 | The D evidence is a single happy-path lab plus one refusal over a synthetic demo task; every claim about what a corpus 'must' do is read from spec/task.md and the loader source rather than observed on real corpora. |
| `15-fit-not-ability` | review | R | 2826 | 4272 | Point 6's counter-example is a constructed slide (composite of the leaderboard pairs), not a documented incident. |
| `16-three-rates` | review | M | 2899 | 4190 | The limits (two-repetition collapse, d = 0 on this corpus) sit in separate point caveats and the added closing scope; a reader can still leave with pass@2 100% as a general fact. |
| `17-cost-and-pareto` | review | M | 2848 | 4168 | The 55.3x comparison was framed as two harnesses while the arms also differ in model string; the caveat now sits beside the 32.6x tokens-per-solved figure. |
| `18-budget-is-specification` | review | M | 2689 | 3859 | Point 3 repeats the tool's abbreviated stability sentence and explains unstable tasks; the verdict-agreement clause is now in the text while the transcript's printed rule stays short. |
| `19-graders` | review | M | 2889 | 4231 | Point 6's counter-example is a generic construction; the companion contains tampering cases but no recorded case of a judge overruling a passing test. |
| `20-six-dimensions` | review | M | 2635 | 3833 | Point 6's counter-example is a report nobody committed (the companion's real report.md already prints cost rows); replaced by a composite framing, the real finding (robustness unsampled) is about coverage. |
| `21-write-the-claim-first` | review | M | 2762 | 4100 | The counter-example's third link is the plan's own warning, not a recorded entry claiming equivalence; the chain is what PLAN.md predicts, and the tense/attribution now match the record. |
| `22-matrix-not-a-point` | review | M | 2620 | 3814 | Point 6's pooled-mean claim is a function of batch boundaries without a computed figure; the claimed numbers that survive are the committed merged.json's own. |
| `23-the-corpus-arithmetic` | review | M | 2595 | 3732 | The 30% rate the division rests on is quoted from the plan and never independently measured; q is still the measurement the reader owes. |
| `24-tasks-not-repetitions` | review | M/D | 2700 | 4073 | Point 4's demonstration doubles b and c to show the unit swap — a constructed re-analysis, exact but produced by the book's own arithmetic rather than a published table. |
| `25-the-milestone-arc` | review | M | 2784 | 3978 | Point 6 re-names the two failures Points 1 and 2 already name; the only measured recompute is a two-line grep and the 30 d sum is a sum of estimates the chapter itself says are not measurements. |
| `26-a-second-harness` | review | M | 2701 | 4163 | The headline numbers rest on two tasks, one attempt each, with model and harness changing together; it stays because m5 is the only committed two-harness matrix. |
| `27-three-kinds-of-flat` | review | M | 2709 | 4058 | The deliverable's field count needed a seventh, unprintable item (a pre-declared margin); now named in Point 5 and the deliverable. |
| `28-failure-classes` | review | M | 2794 | 4005 | Point 2's classification rule was wrong against heval/headroom.py's own classifier (final in stops files a task as wrong); now stated as a generous screen and only hook-timeout is a failing final. |
| `29-whose-latency` | review | M | 2379 | 3465 | The roman step-count surprise was attributed to 'the same run' while it comes from a separate log line a day earlier and roman is not in the m7 corpus; now attributed correctly. |
| `30-audit-an-evaluation` | review | M | 2548 | 3754 | The page is a checklist exercise; the worked audit (m4 Budget fail, m7 Statistic pass) and the scope paragraph were added in M8, but the full six-row verdicts remain the reader's. |
| `31-other-agent-shapes` | review | R | 2589 | 3933 | Point 6's counter-example is an imaginary report; the study quoted contains a real case (the low inter-scaffold reliability of a web benchmark) which now names Online-Mind2Web. |
| `32-from-eval-to-rl` | review | R | 2544 | 3914 | The counter-example is a thought experiment the reader is told to build; the sharpest claim (a tuned-on eval set stops being held out) rests on the construction plus one evidence-file sentence. |
| `appendix-a-terms` | review | D | 153 | 218 | The 'Where it comes from' column is single-chapter shorthand for concepts whose derivation is split across chapters; pointers fixed in M8, but the map is still a shorthand. |
| `appendix-b-spec` | review | D | 956 | 1163 | The page is a second copy by design and had drifted once (expect_solve vs the spec's expect.solve; medians compressing three named fields); fixed in M8, kept because the gate does not diff prose against spec/. |
| `appendix-c-commands` | review | D | 502 | 744 | The offline/optional split had stated a rule the book's own lab9 breaks (repro --reference runs on committed JSON); fixed in M8; the help transcript and booklab table were already right. |
| `appendix-d-evidence` | review | R | 630 | 919 | Counts and dates are exact, but a reader must still open facts/refs.toml for full titles; the page now says so and prints the Synopticon URL. |
| `appendix-e-not-measured` | review | M | 559 | 858 | Almost every claim traces to a chapter and a marker; the one loose pointer (ch 7, 24) was fixed to ch 7. |

Status distribution: review 38 pages × 2 editions, draft 0, outline 0.

Remaining known weaknesses are the `WEAK` column: constructed counter-examples in several
theory chapters, second-hand literature magnitudes in 11, 12 and 31 (quoted with scope), and
the deliberate small corpora (12 and 16 tasks). None is silent: each is stated on the page or
in Appendix E.


---

## Post-publication revision — figures and footnotes (2026-12-21)

Two gaps found in a post-publication audit were closed without rewriting argument:

1. **Figures.** All 19 figures planned in PLAN §10 are now inline SVG, expanded from one
   master per figure in `figures/` (`figures/manifest.toml` registry; every `<text>` carries
   `data-en`/`data-zh`; `scripts/expand-numbers.py` writes one geometry with two label
   editions and a generated `<figcaption>`). Each chapter names its figure in prose
   (`Figure N` / `图 N`) and the gate checks marker parity, chapter ownership and the prose
   naming. Numerals inside a master were verified against the chapter's own text (no
   marker expansion inside SVG); they are schematic, not new measurements.
2. **Footnotes.** The first author-year citation of each source on a page now carries a
   footnote `[^ref-id]` with the full citation from `facts/refs.toml` (URLs in angle
   brackets), defined at the foot of the page — 27 definitions across 15 chapters in each
   edition, covering all 14 sources. The gate compares each definition against its
   `refs.toml` record, requires refs and definitions to pair up on the page, requires the
   same label set in both editions, and requires every ref to be footnoted in at least one
   chapter. Appendix D stays the provenance table (identifier, scope, recheck date); scope
   is still stated in the chapter prose, not moved into the footnotes.

`WEAK`: the figures are schematic by design (no data plots); a reader who wants error bars
on the bars in figures 3, 14, 15 and 19 must recompute them with the labs — the figures
show the arithmetic the chapters already state, not independent evidence. Footnote scope is
deliberately one line shorter than Appendix D's scope column.
