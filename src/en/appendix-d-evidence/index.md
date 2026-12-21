<!-- status: done -->
<!-- evidence: R -->

# Appendix D — Literature Provenance

This page is the provenance record for every literature number the book quotes. It is a reference page, not an argument: its job is to let a reader resolve an author-year citation, see the date the record was checked, and read the scope that limits the number.

The scope warning comes first, because it governs every row below. Each magnitude the book takes from a paper is a statement about the benchmark, the task family and the pairs it was measured on, and must not be extrapolated to the reader's system or turned into a baseline for the reader's own harness. Its job is to show that the measurement discipline a chapter derives is necessary — that these quantities really do move this much on real leaderboards — and that job ends where the reader's own matrix begins. A magnitude in this book is only meaningful with its scope in the same sentence.

The source of truth is the registry under `facts/`. `facts/refs.toml` holds one record per cited source with its `citation`, `scope` and `rechecked` fields; `facts/numbers.toml` holds one record per quoted value, naming the file or the measurement it comes from. When this page and the registry disagree, the registry wins and this page is the thing to fix. The recheck date 2026-12-21 is the date the bibliographic record was checked against Crossref, the arXiv API, the Open Library catalogue or the article page itself, as each record's scope line names; it is the date of the record, not the date of the measurement, and it says nothing about whether the number still holds on a benchmark that has since changed.

Two conventions run through the chapters. First, chapters cite by author-year — McNemar (1947), Hardy et al. (2026), Synopticon Research (2026) — and the first citation of a source in a chapter carries a footnote with its full citation; this page is the provenance table that resolves every source to its identifier, scope and recheck date, and `facts/refs.toml` is the source of truth for both. Second, every magnitude is written as a number marker in both editions, its key naming a record in `facts/numbers.toml`, and a literature record without a `scope` is refused: `scripts/check-numbers.py` reports the missing field and the build stops. That is why the tables below carry a Scope column at all — it is the column the gate enforces, and the column a reader should copy along with the number.

## Empirical sources

Six sources carry measurements. Each row gives the short citation and identifier, the magnitudes the book quotes from it using the same markers the chapters use, the scope line trimmed to its claim, and the recheck date.

| Ref | Magnitudes | Scope | Rechecked |
| --- | --- | --- | --- |
| Kapoor et al. (2024), arXiv:2407.01502 | Benchmarks typically hold {{num:ev_samples}}; reported accuracy observed outside the range of {{num:ev_repro_runs}} independent reproduction runs | Cost control, holdout sets, error bars and weak baselines (chapters 6, 9) | 2026-12-21 |
| Hardy et al. (2026), arXiv:2610.00651 | Reliability for the deployed system {{num:ev_erho_system}}, for the model alone {{num:ev_erho_model}}; inter-scaffold reliability {{num:ev_inter_scaffold_low}} to {{num:ev_inter_scaffold_high}}; infinitely more tasks raise model-ranking reliability by at most {{num:ev_more_tasks_cap}}; pooling goes from {{num:ev_pooling_low}} to {{num:ev_pooling_high}} with projected cost down by up to {{num:ev_cost_drop}} | Generalizability-theory and Bayesian variance decomposition over 22 benchmarks; statements about those benchmarks, not a baseline for the reader's system (chapter 7) | 2026-12-21 |
| Buchanan et al. (2026), arXiv:2611.08417 | {{num:ev_tasks_defective}} of tasks defective on later audit; repairs moved accuracy by {{num:ev_accuracy_shift}} and leaderboard positions by up to {{num:ev_ranks_shift}} while the overall ranking stayed correlated at Spearman {{num:ev_spearman}}; relaxing the wall-clock bound closed a {{num:ev_budget_gap}} gap, and shrank a {{num:ev_budget_gap_wide}} gap to {{num:ev_budget_gap_small}} | Benchmark maintenance debt, scoped to the benchmarks audited there (chapters 6, 18) | 2026-12-21 |
| Li et al. (2026), arXiv:2610.00917 | Rank reversal of {{num:ev_rank_up}} and {{num:ev_rank_down}} on one model pair; {{num:ev_configs}} configurations and {{num:ev_trajectories}} scored trajectories; vendor counter-examples of {{num:ev_vendor_counter}} | Evidence of harness effects and rank reversals (Parts II–III) | 2026-12-21 |
| Synopticon Research (2026), https://synopticonresearch.com/articles/harness-effect/ | Median drift {{num:ev_drift_median}}, maximum {{num:ev_drift_max}} across {{num:ev_pairs}} same-model pairs; one pair at {{num:ev_extreme_low}} against {{num:ev_extreme_high}}; harness share {{num:ev_share_range}}; purpose-built scaffold ahead {{num:ev_specialist}} | 64 same-model pairs across 9 agentic benchmarks; magnitudes are statements about those leaderboards (chapter 11) | 2026-12-21 |
| Zhuge et al. (2024), arXiv:2410.10934 | LLM judge {{num:ev_judge_llm}} against Agent-as-a-Judge {{num:ev_judge_agent}} agreement with human experts; cost {{num:ev_judge_cost_agent}} against {{num:ev_judge_cost_human}}; about {{num:ev_judge_time}} of human time | Task-family specific (DevAI, 55 tasks, 365 hierarchical requirements); re-measure on your own data (chapter 19) | 2026-12-21 |

The count in that table is not decoration: {{num:ev_drift_median}} is not a typical harness effect to be subtracted from your score, it is the middle of one pair set on nine leaderboards, and the gate would not let a chapter print it without the scope beside it. Read a row as a claim with a boundary, not as a constant.

## Theory sources

Eight sources carry a method, a definition or a design idea and no magnitude. They are cited and rechecked the same way, so they appear with the same columns minus the magnitudes.

| Ref | Scope | Rechecked |
| --- | --- | --- |
| McNemar (1947), doi:10.1007/BF02295996 | The exact test for paired binary outcomes and its two-sided binomial tail (chapters 1, 10) | 2026-12-21 |
| Stevens (1946), doi:10.1126/science.103.2684.677 | Nominal, ordinal, interval and ratio scales (chapter 4); a classification of how a number is used, not a law of nature | 2026-12-21 |
| Spearman (1904), doi:10.2307/1412159 | The true-score idea: an observed measurement carries an error beside what it aims at (chapter 5) | 2026-12-21 |
| Cronbach (1951), doi:10.1007/BF02310555 | Internal-consistency reliability; the book cites only the variance-ratio reading, not alpha itself (chapter 5) | 2026-12-21 |
| Briesch et al. (2014), doi:10.1016/j.jsp.2013.11.008 | Variance components and dependability coefficients in generalizability theory (chapter 7); a practical guide, not the source of the 22-benchmark magnitudes | 2026-12-21 |
| Efron (1979), doi:10.1214/aos/1176344552 | The bootstrap (chapter 8); the choice of resampling unit is the book's addition, not Efron's | 2026-12-21 |
| Wilson (1927), doi:10.1080/01621459.1927.10502953 | The score interval for a binomial proportion implemented in `booklab/wilson.py` (chapter 8) | 2026-12-21 |
| Fisher (1935), Oliver & Boyd, first edition | Randomisation, pairing, blocking and controls (chapter 9); the design ideas, not a page; first-publish year and publisher checked against the Open Library record | 2026-12-21 |

Both tables were checked in one pass and carry the same recheck date; when a record in `facts/refs.toml` is revised, its row here changes with it, not before or after. Where a row leaves a question open — which pair set, which model, which budget — the chapter that quotes the number answers it: chapter 11 for the drift magnitudes, chapter 7 for the reliability decomposition, chapter 12 and chapter 15 for the rank reversals, chapter 18 for the budget gaps, chapter 19 for the judge comparison. When you reuse a number from this page, take the scope with it.
