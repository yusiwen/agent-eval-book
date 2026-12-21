<!-- status: done -->
<!-- evidence: M/D -->
<!-- lab: labs/08-sampling-and-uncertainty/lab8_intervals.py -->

# Chapter 8 — Sampling and Uncertainty: Where an Interval Comes From

> **Thesis**: Every score a twelve-task evaluation prints is one draw from a distribution over tasks; a point estimate hides that draw, and an interval built by resampling attempts instead of tasks reports a width the data does not support.
>
> **Deliverable**: Wilson's interval derived by hand for ten and eleven solved tasks out of twelve, a percentile bootstrap that resamples tasks, and one command that reprints every number in this chapter.

## What this chapter is about

Chapter 1 ended on two numbers that looked unfinished: `flash` solved {{num:m4_s2_flash_solved}} and its report printed a 95% interval of {{num:m4_flash_interval}}; `local` solved {{num:m4_s2_local_solved}} and printed {{num:m4_local_interval}}. The intervals are wide. This chapter is about where that width comes from and what it is made of.

Start with the discomfort. A report says an arm solved ten of twelve tasks. Written as a decimal that looks precise, but the denominator cannot carry the precision: one task swinging either way moves the answer by a twelfth of the range. The report does not print that decimal alone; it prints a range. The question of this chapter is what that range is a range of, how to compute it, and why the same rows can produce two different widths depending on a decision the score never mentions.

- [ ] What an interval is: the estimate redrawn
- [ ] Wilson's score interval, inverted by hand
- [ ] The bootstrap and its one decisive choice
- [ ] Resample tasks, not attempts
- [ ] Which interval to print
- [ ] Two failure modes and a counter-example

### Point 1 · What an interval is: the estimate redrawn

Fix the configuration — the model, the harness, the environment — and let the tasks vary. The corpus in this book is twelve tasks; imagine a larger pool of tasks of the same kind from which those twelve were drawn. Draw twelve tasks again, run the same configuration on them, and recount the solved rate. It will not be the same number. The values you would see across all those redraws have a distribution, and that distribution is what an interval summarises: the sampling distribution of the estimate.

The useful sentence is not "the true rate is this number". It is: what would I see if I drew the tasks again? A 95% interval is the middle of that range, built so that if the whole measurement were repeated — new tasks, same recipe — 95% of the intervals the recipe produces would contain the rate the pool supports. The corpus is fixed on disk; the randomness is in which tasks happened to be in it. This is a model of uncertainty, not a fact about the universe, and the book uses it in that modest sense: it tells you how much the answer depends on the particular twelve tasks. It does not tell you how the model would do on a different pool of tasks — a different pool is a different measurement, and this interval is scoped to the kind of tasks these twelve represent.

| Question | What answers it | What it does not tell you |
|---|---|---|
| How did this arm do on these twelve tasks? | the point estimate | how much another twelve would move it |
| How much would another twelve move it? | the interval | whether the gap to another arm is real |
| Is this arm different from the other? | the paired test (chapter 10) | the size of the rate on its own |

Point estimate, interval, test: three answers to three questions that share one table and are routinely collapsed into one. The first thing a point estimate hides is its own width. Reading `flash` at {{num:m4_s2_flash_solved}} as if it were a property of the model turns a draw into a property.

### Point 2 · Wilson's score interval, inverted by hand

For a proportion, the simplest honest interval starts from the normal approximation to the binomial: the distance between the observed proportion p̂ and the unknown proportion p is, with probability about 95%, at most z standard errors, where z ≈ 1.96. Written as an inequality:

|p̂ − p| ≤ z √(p(1 − p)/n).

The trouble is that the unknown p appears on the right-hand side, inside the standard error. Squaring both sides and rearranging turns the inequality into a quadratic in p, and the interval falls out of the quadratic formula. Step by step:

1. Square: (p̂ − p)² ≤ z² p(1 − p)/n.
2. Multiply by n: n(p̂ − p)² ≤ z² p(1 − p).
3. Expand: n p̂² − 2n p̂ p + n p² ≤ z² p − z² p².
4. Collect powers of p: (n + z²) p² − (2n p̂ + z²) p + n p̂² ≤ 0.
5. The discriminant of that quadratic simplifies to z²(4n p̂(1 − p̂) + z²).
6. Solve with the quadratic formula and divide through by (1 + z²/n):

p = [ p̂ + z²/(2n) ± z √(p̂(1 − p̂)/n + z²/(4n²)) ] / (1 + z²/n).

The parabola in step 4 opens upward, so it is negative between its two roots; those roots are the interval. The result is Wilson's score interval — Wilson (1927)[^wilson1927] — and the move that produced it is called inverting the test: instead of asking "how far is this estimate from a fixed p", you ask "which p's are close enough to this estimate". That is why the interval is asymmetric near 0 and 1: there is more room above a high rate than below it, and the algebra knows.

Now the hand computation. Take n = 12 and z = 1.96, so z² = 3.84 and z²/n = 0.32. With k = 10 the observed proportion is p̂ = 0.8333; the centre is (0.8333 + 3.84/24)/1.32 = 0.7525, and the half-width is 1.96√(0.8333 · 0.1667/12 + 3.84/576)/1.32 = 0.2005. So the interval is [0.5520, 0.9530], printed as [{{num:wil_flash_lo}}, {{num:wil_flash_hi}}]. Redo it with k = 11: p̂ = 0.9167, the centre moves to 0.8156, the half-width shrinks to 0.1695, and the interval is [{{num:wil_local_lo}}, {{num:wil_local_hi}}].

| Quantity | k = 10 (`flash`) | k = 11 (`local`) |
|---|---|---|
| p̂ = k/n | 0.8333 | 0.9167 |
| centre | 0.7525 | 0.8156 |
| half-width | 0.2005 | 0.1695 |
| interval | [{{num:wil_flash_lo}}, {{num:wil_flash_hi}}] | [{{num:wil_local_lo}}, {{num:wil_local_hi}}] |

Two things to notice. Even eleven solved out of twelve leaves an interval from {{num:wil_local_lo}} to {{num:wil_local_hi}} — an interval that still contains the other arm's point estimate. And a Wilson interval assumes the trials are independent; the next point is about when that assumption is the wrong place to put your attention.

### Point 3 · The bootstrap and its one decisive choice

Wilson's formula is tied to a proportion with independent trials. Most statistics in an evaluation are not proportions, and even the pass rate here is a ratio over attempts grouped by task. The bootstrap, due to Efron (1979)[^efron1979], gives an interval without a formula per statistic: treat the observed units as a stand-in for the population, draw a new sample of the same size from them with replacement, compute the statistic on the copy, repeat a few thousand times, and take the 2.5th and 97.5th percentiles of the resulting values.

The procedure has no algebra to get wrong and one decision that is easy to get wrong. That decision is the resampling unit: what counts as one observation. Everything else follows mechanically — same size, with replacement, same statistic, percentiles at 2.5 and 97.5. If the unit is right, the interval answers the question; if the unit is wrong, the code runs, prints a plausible range, and measures something nobody asked about. The bootstrap is not assumption-free. It assumes the units you resample are exchangeable draws from the population you care about.

| Step | What it means | In the M4 report |
|---|---|---|
| unit | what one observation is | a task |
| resample | draw n units with replacement | 12 tasks; all repetitions travel with the task |
| statistic | what is recomputed on each draw | the task solved rate in the report's interval (the attempt pass rate in `booklab.wilson`'s cluster lines) |
| repeat | how many copies | {{num:m4_resamples}} resamples with seed 0 |
| percentiles | where the range is cut | 2.5th and 97.5th percentiles |

**Named failure mode — an unstated resampling unit.** Symptom: two analysts get different widths from the same rows and the same statistic, and neither report says what was resampled. The fix is to put the unit in the report next to the interval — "over tasks", not "over attempts" — and to have the program take the unit as an argument rather than bury it in a loop.

### Point 4 · Resample tasks, not attempts

Repetitions of one task are correlated. A task that is easy for this configuration tends to pass both times; a task that is too hard tends to fail both times. When you resample attempts, you take one attempt at a time, so the two attempts of a hard task can land in different samples, and you treat twenty-four attempts as if they were twenty-four independent tasks. That is a fiction: there are only twelve tasks, and the attempt count is not the amount of information about the task population.

The synthetic table makes the difference visible. Twelve tasks, two repetitions each, and every task's two repetitions agree: ten tasks pass twice and two tasks fail twice. Resampling tasks keeps each pair together; resampling attempts splits pairs apart. The same statistic, the same rows, two widths:

| Resampling unit | What one draw is | Width on 12 tasks × 2 identical reps |
|---|---|---|
| task | one of the 12 tasks, repetitions included | {{num:wil_synth_task_width}} |
| attempt | one of the 24 attempts, chosen alone | {{num:wil_synth_attempt_width}} |

The attempt-cluster width is about 1/√2 of the task-cluster width, which is what the arithmetic predicts: resampling attempts pretends the effective sample is 24 when the data has 12 independent units. The extra units are pure duplication. Figure 4 sets the two units side by side with the widths they produce.

{{figure:4}}

On the real report the two widths print equal for each arm — look at the command output below, where both cluster lines carry the same interval. That is not a contradiction and not a rounding accident worth hiding: on this corpus, ten of `flash`'s twelve tasks pass both repetitions and two tasks split one for two (and `local` has one split task), so the within-task correlation is mild and the two resampling distributions nearly coincide. The synthetic line is where the correlation is maximal and the unit bites. A reader who only looks at the real report will conclude the choice of unit does not matter; the synthetic table shows the cost the moment repetitions agree.

The interval the report commits to was made by resampling tasks: the seed is 0 with {{num:m4_resamples}} resamples, and the printed range is {{num:m4_flash_interval}} for `flash` and {{num:m4_local_interval}} for `local`, against solved counts {{num:m4_s2_flash_solved}} and {{num:m4_s2_local_solved}}. An interval that wide is not the tool shrugging. It is the corpus speaking: twelve tasks can carry a point near ten solved and still leave the rate for the next twelve somewhere between a narrow majority and every task.

### Point 5 · Which interval to print

An interval is part of the number, and a number is only part of a result once a reader can reproduce it. The rule this book uses is six fields: point estimate, interval, n, method, cluster, seed (and the number of resamples). Miss one of them and the interval becomes a claim you cannot check.

| Field | Why it is required | In the M4 report |
|---|---|---|
| point estimate | the number the reader asked for | {{num:m4_s2_flash_solved}}, {{num:m4_s2_local_solved}} |
| interval | the width the data supports | {{num:m4_flash_interval}}, {{num:m4_local_interval}} |
| n and unit | denominator and what is counted | 12 tasks, 2 repetitions each |
| method | Wilson or percentile bootstrap | percentile bootstrap over tasks |
| cluster | what was resampled | tasks |
| seed and resamples | rerun lands on the same bounds | seed 0, {{num:m4_resamples}} resamples |

One command reprints every number in this chapter: Wilson on the solved counts, the two bootstrap variants on the pass rate, and the synthetic comparison.

```bash
python3 -m booklab.wilson reports/m4-2026-11-21/report.json
```

```
arm flash: solved 10/12 = 83.3% · Wilson [55.2%, 95.3%]
  pass rate 22/24 = 91.7% · task-cluster [79.2%, 100.0%] width 0.208 · attempt-cluster [79.2%, 100.0%] width 0.208
arm local: solved 11/12 = 91.7% · Wilson [64.6%, 98.5%]
  pass rate 23/24 = 95.8% · task-cluster [87.5%, 100.0%] width 0.125 · attempt-cluster [87.5%, 100.0%] width 0.125
synthetic 12 tasks x 2 identical reps (pass rate 20/24): task-cluster width 0.417 · attempt-cluster width 0.292
```

Read the output honestly. For each arm, the task-cluster and attempt-cluster lines print the same interval — the real-report side — while the synthetic line separates them: {{num:wil_synth_task_width}} against {{num:wil_synth_attempt_width}}. The Wilson lines are computed from the solved counts ({{num:m4_s2_flash_solved}} and {{num:m4_s2_local_solved}}); the cluster lines are computed from the pass rate, which counts attempts; the committed interval in the report is the task-cluster bootstrap of the task solved rate. Three different statistics can share a table and even share a proportion, which is exactly why the field that says which one was computed belongs next to the number.

An interval nobody can reproduce is an opinion. The seed and the resample count are not housekeeping; they are part of what makes the printed range a result of this corpus rather than a range drawn by this afternoon's analyst.

### Point 6 · Two failure modes and a counter-example

Start with the counter-example, because it is the whole chapter in one table. Twelve tasks, two repetitions, identical pair answers: ten tasks pass both, two fail both. Resampling attempts gives width {{num:wil_synth_attempt_width}}; resampling tasks gives {{num:wil_synth_task_width}}. Same statistic, same rows, same code, same seed; the only difference is what one observation is. The narrower interval looks more confident and is the wrong one, because the 24 attempts are not 24 independent observations — they are 12 tasks wearing two hats each.

**Named failure mode — resampling attempts instead of tasks.** Symptom: an interval narrower than the data supports, {{num:wil_synth_attempt_width}} where the task-cluster interval says {{num:wil_synth_task_width}} on a table with maximally correlated repetitions; on the real report the mistake can hide because the two print equal. The fix is to resample tasks and carry all their attempts with them, and to print the cluster next to the interval so the choice is visible.

**Named failure mode — reporting a point estimate with no interval.** Symptom: a score quoted as "{{num:m4_s2_flash_solved}}" or as one percentage against another with no width, no denominator and no method; the reader cannot tell a twelve-task draw from a twelve-hundred-task one, and a one-task difference gets read as a ranking. The fix is the six fields of point 5. The report's own interval, {{num:m4_flash_interval}} for `flash`, is wide and uncomfortable — and it is the honest half of the result. Deleting it does not make the estimate more precise; it removes the evidence that the corpus is not precise.

Three pointers leave this chapter. Chapter 10 uses the width of an estimate to compute what a difference would have to be before a paired test can see it. Chapter 16 keeps the three rates apart — solved rate, pass rate, and the at-least-one and every-attempt forms — so that an interval attached to one is not quoted for another. Chapter 27 returns to the flat table and explains why an interval that spans the leaderboard is a third meaning of "no difference", distinct from "same model" and "not enough run".

## Self-check

1. Why is "{{num:m4_s2_flash_solved}}" not a complete result? What does the Wilson interval add, and what does it not add?
2. In the derivation, why is the interval the region between the two roots rather than outside them?
3. Same rows, same seed, same statistic: task-cluster width {{num:wil_synth_task_width}}, attempt-cluster width {{num:wil_synth_attempt_width}}. Which do you print, and what in the data makes the other one wrong?

## How this chapter connects

Chapter 9 takes the resampling unit and makes it a design decision: controls, pairing, randomisation, ablation — the things that decide which units are comparable before any interval is computed. Chapter 10 turns the width into the paired test and the power question. The concept handed off is the width: this chapter says where it comes from; the ones that follow say what to compare and what to test.

[^wilson1927]: Wilson, E. B. (1927). Probable inference, the law of succession, and statistical inference. Journal of the American Statistical Association, 22(158), 209-212. <https://doi.org/10.1080/01621459.1927.10502953>
[^efron1979]: Efron, B. (1979). Bootstrap methods: another look at the jackknife. The Annals of Statistics, 7(1), 1-26. <https://doi.org/10.1214/aos/1176344552>
