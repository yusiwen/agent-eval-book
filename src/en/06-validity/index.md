<!-- status: done -->
<!-- evidence: R/M -->
<!-- lab: labs/06-validity/lab6_saturation.py -->

# Chapter 6 — Validity: Are You Measuring the Thing You Named?

> **Thesis**: Reliability is the floor under validity, not the certificate of it: the cross-vendor report's `flash` arm solved {{num:m7_flash_solved}} with {{num:m7_headroom_flash}} headroom left, which makes its repeat agreement perfect by construction, and the paired verdict on that same corpus is indistinguishable at {{num:m7_p}} — a number that could have been written down from the headroom before the test ran.
>
> **Deliverable**: the three validity questions to ask of any score, one command that counts headroom from a report's rows, and the arithmetic that predicts a paired verdict from a corpus's ceiling.

## What this chapter is about

Chapter 5 measured the same thing twice and asked whether the two numbers came out the same. A report can pass that test and still leave the question you care about untouched: same as *what*? Repeatability is reliability; being about the thing the sentence names is validity.

The report this chapter reads is the cross-vendor run from chapter 2, `reports/m7-2026-11-24/report.md`: sixteen tasks, one repetition, two models from two vendors behind the same harness. One arm solved every task, and that row is as stable as a measurement gets — its interval collapses onto its own point estimate. A corpus an arm has run to the end is a corpus that has stopped measuring that arm: the instrument is quiet because it is out of range.

Validity is the word for a number's right to be about something, and it is not a property a score carries on its own: the same row is valid for one sentence and invalid for the next. Most of the mistakes this book catches are sentences that borrowed a valid number for a decision it never supported. The chapter leaves you with three questions to ask of any score, two commands that print the ceiling a report is hiding, and one piece of arithmetic that predicts a paired verdict.

- [ ] Reliability is the floor, validity is the question
- [ ] Three flavours of validity
- [ ] A saturated arm on a real report
- [ ] Benchmarks decay, and agents find shortcuts
- [ ] Saturation in the companion's own baseline
- [ ] The counter-example: a perfect row that supports no decision

### Point 1 · Reliability is the floor, validity is the question

Write the agreement rate down the way the companion computes it: for each task, do its repetitions agree, and the rate is the fraction of tasks where they do. Now take an arm that solved every task in every repetition. No task can be a disagreeing task, so the rate is one — not because the instrument was tested and found stable, but because there is nothing left for it to disagree about. The solved column and the agreement column of that row are one fact written twice.

That is what a saturated corpus does to a reliability estimate: it leaves no noise to measure. Reliability answers "if I measured again, would I get the same number", and its evidence is disagreement between repetitions; when every attempt passes inside the budget, there is no failed attempt on which a second could flinch. Reliability of that kind is necessary — a score that moves when neither the model nor the harness moved cannot carry a decision — and not sufficient, because a corpus with no range left produces the same perfect agreement whichever model sits in the harness.

Validity is the second question, and it is asked of a number together with a use. A score is valid for a decision when the differences it reports are the differences that decision turns on, and the test is a sentence: does the noun after the number name what the corpus sampled, and does the verb name what the agent did? Asked of the cross-vendor report, the two rows describe the same sixteen tasks and support different sentences:

| The row you are quoting | The decision it can support | The decision it cannot support |
|---|---|---|
| `flash` solved {{num:m7_flash_solved}}, headroom {{num:m7_headroom_flash}} | this configuration finished every task in this band inside its step and time budget | that this model is stronger than an arm solving {{num:m7_glm_solved}} |
| `glm` solved {{num:m7_glm_solved}}, headroom {{num:m7_headroom_glm}} | which tasks are still unproven for this arm, and how those attempts ended | that these tasks are hard — a stop class has to be read first |

Both rows are valid for something. Validity is not a verdict stamped on a report but a check run on a sentence, and two sentences built from one table come out differently.

**Named failure mode — quoting full agreement as evidence of stability.** Symptom: a saturated arm's agreement column is set beside its solved count as a second, independent sign that the measurement is sound. The fix is to compute agreement over the tasks that had at least one failing repetition and print that count beside the rate; agreement over tasks that never failed is a restatement of the solved count.

### Point 2 · Three flavours of validity

The word splits into three questions worth keeping apart, because a corpus can pass one and fail the next.

**Content validity** asks whether the corpus samples the tasks the decision is about. The question is about the population: if the sentence says "repository-scale repair", sixteen single-file tasks from one band of one corpus are a sample of a different population, and no amount of stable arithmetic on them makes the sentence true. **Criterion validity** asks whether the score agrees with an outcome measured another way — a holdout set nobody tuned the harness on, a later task in production, a benchmark someone else built. **Construct validity** asks whether the score means the mechanism the sentence's verb names: did the agent produce the fix, or read the answer the test file already contained?

| Flavour | The question it answers | An evaluation example |
|---|---|---|
| Content | Does the corpus sample the tasks the decision is about? | A claim about repository repair scored on single-file tasks from one band |
| Criterion | Does the score agree with an outcome measured another way? | Do these solved counts predict solved counts on a holdout not used to build the harness? |
| Construct | Does the score mean the mechanism the sentence names? | Does solving mean producing the fix, or finding the answer the tests already encode? |

Kapoor et al. (2024)[^ai-agents-that-matter], *AI Agents That Matter*, argue from the criterion side: a benchmark score is a prediction about future use, and a prediction is worth something only when it was validated on data the harness was not tuned against. They also argue for cost control and for baselines strong enough to be worth beating — the same point this book made about a corpus whose baseline solves almost everything. The third flavour is the one agents break most often, because the graded artifact sits in the environment the agent reads, and the shortest path to a passing test is not always a solution.

**Named failure mode — a band named as a population.** Symptom: the sentence after the score names a domain the corpus never sampled, while every task comes from one band of one corpus. The fix is to write the population down first, sample the corpus from it, and say in one sentence which slice was left out.

### Point 3 · A saturated arm on a real report

Here is the report, recounted from its own rows:

```bash
python3 -m booklab.recount reports/m7-2026-11-24/merged.json
```

```
report: merged.json
arm flash: solved 16/16 · pass rate 100% (16/16) · agreed 100% (16/16)
arm glm: solved 13/16 · pass rate 81% (13/16) · agreed 100% (16/16)
verdict indistinguishable · p = 0.250 · difference +0.188 · interval [+0.000, +0.375] · discordant 3 (3 flash alone, 0 glm)
```

Three things in that transcript want reading slowly. Both arms' agreement reads full: with one repetition per task every task trivially agrees with itself — including `glm`'s three failed tasks — so the column cannot see repetition noise at all. The interval starts exactly at zero because a paired interval is built from the tasks the arms disagree on, and every one of those disagreements runs one way. And the difference is exactly the remaining headroom: the arms differ on the tasks `glm` did not solve and nowhere else.

Now ask the second question — what the corpus had left to give:

```bash
python3 -m booklab.headroom reports/m7-2026-11-24/merged.json
```

```
arm flash: headroom 0 of 16 (too saturated)
arm glm: headroom 3 of 16 (enough)
  glm headroom tasks: `bowling` (final), `connect` (timeout), `palindrome-products` (timeout)
summary: flash 0/16 · glm 3/16
```

| Arm | Solved in every repetition | Headroom | What the headroom tasks ended as |
|---|---|---|---|
| `flash` | {{num:m7_flash_solved}} | {{num:m7_headroom_flash}} | nothing failed, so nothing to inspect |
| `glm` | {{num:m7_glm_solved}} | {{num:m7_headroom_glm}} | {{num:m7_headroom_tasks}} |

Read the last column of the second row: {{num:m7_headroom_tasks}}. One of those ended at `final` and failed its tests — a wrong answer, the only one in the corpus. The other two ended at `timeout`: the attempt was cut off, so those rows are a statement about the time budget before they are a statement about the task. A saturated arm has no such column to read.

The arithmetic that predicts the verdict takes three lines. In the exact paired test the companion uses, if k discordant tasks all lean the same way, the two-sided p is 2 × (1/2)^k — the chance that k fair coins all land one way, doubled for the two directions. Here k cannot exceed the headroom of the arm that failed something: `flash` headroom is {{num:m7_headroom_flash}}, so nothing can lean its way, and discordances can come only out of `glm`'s {{num:m7_headroom_glm}}. With everything this corpus can produce, k = 3, the formula gives 2 × (1/8) = 0.25, which is exactly the printed {{num:m7_p}}. Run it backwards: p drops under 0.05 at k = 6, and six discordant tasks is more than this corpus can generate. Whatever the two models were, the corpus held no verdict of "different". The test did not fail to find a difference; the corpus could not produce one.

The chapter's lab is the same reading from the rows, with an exit code on it:

```bash
python3 labs/06-validity/lab6_saturation.py
```

```
flash solved 16/16 (100%) · headroom 0/16
glm   solved 13/16 (81%) · headroom 3/16
flash is saturated: a 100% on a corpus it saturates cannot show what the corpus separates
lab6: ok
```

**Named failure mode — recording a headroom task as a hard task.** Symptom: the report lists three hard tasks and two of them stopped at a wall-clock limit. The fix is to print the stop class beside every headroom task and to reserve "hard" for an attempt that reached `final` and failed the suite; a `timeout` reports the budget until it finishes and fails.

### Point 4 · Benchmarks decay, and agents find shortcuts

A corpus is not a constant. Buchanan et al. (2026)[^benchmarks-as-software], in *Benchmarks as Software*, audit a benchmark that had been human-reviewed and red-teamed before release and find {{num:ev_tasks_defective}} of its tasks defective on later audit; repairing them moved accuracy by {{num:ev_accuracy_shift}}, shifted leaderboard positions by up to {{num:ev_ranks_shift}}, while the overall ranking stayed highly correlated (Spearman {{num:ev_spearman}}). Those magnitudes are statements about the benchmark they audited, not a defect rate or a rank shift to expect on another benchmark.

Both halves of that finding have to be quoted together. The high correlation is the comforting half: the leaderboard, read whole, still orders the arms roughly as it did. The other half settles it: a leaderboard is used at the margin — this model against that one, one place apart — and a repair that moves a position by {{num:ev_ranks_shift}} has moved exactly the decision the benchmark exists to inform. A benchmark with {{num:ev_tasks_defective}} defective tasks and a correlation of {{num:ev_spearman}} is not a broken benchmark; it is a benchmark: software with versions, bugs and repair commits, whose scores are dated.

At the task level the decay is a content-validity failure: a test that encodes the wrong expected answer, or a task whose specification admits two readings, changes every arm's verdict at once. At the leaderboard level it is a criterion failure: the score stops predicting the outcome it is used to predict. The remedy is not more arithmetic on the old number; it is to pin the benchmark version and the budget beside every score, and to remember that across versions you re-grade rather than compare.

The shorter path is the sharper failure. Kapoor et al. (2024) document evaluations in which the agent reaches the answer without doing the task — expected outputs sitting in files it can read, or a test suite that reveals what it checks — so the score reports the shortcut rather than the capability the sentence names. A shortcut is the cleanest construct-validity failure there is, because every other column stays healthy: the agent takes the same path every time, so its repetitions agree, its interval is narrow, and its score is stable forever. It is also the failure a saturated row is most likely to hide: nothing fails, so nothing invites a look at how the successes were produced.

**Named failure mode — comparing scores across benchmark versions.** Symptom: two numbers from two versions of the same benchmark, or two budgets, appear in one sentence and their difference is explained as progress. The fix is to pin the benchmark version and the budget beside every score; across versions you re-grade, you never compare.

### Point 5 · Saturation in the companion's own baseline

The companion's own baseline table records the build configuration solving {{num:m4_baseline_solved}} of {{num:m4_baseline_total}} tasks in every repetition. Do the subtraction this chapter has now done twice: the tasks left to separate two competent configurations are the complement of that solved set — one task. If both configurations solve at least the seventeen the baseline solves, they can disagree only on the remaining task, so one discordant task gives p = 2 × (1/2)^1 = 1.0. The paired test is guaranteed to say indistinguishable before the first attempt is made.

The difference from point 3 is only where the ceiling comes from. There it belonged to an arm — `flash`, at {{num:m7_headroom_flash}} headroom — and produced a report that could not rank the two arms. Here it belongs to the corpus's reference configuration, which makes the ceiling a property of the task set and not of any arm: a corpus its own baseline fills cannot rank competent configurations, and it will not rank them better with more repetitions, more tokens, or a cleverer model. Chapter 23 turns this into arithmetic you can run on a candidate corpus before spending anything: given the gap you care about and the baseline's solved set, how many tasks does a paired test need? The answer is usually larger than the corpus.

One caveat travels with the count, for the reason chapter 1 gave: the baseline comes from a different driver than the reports this book recomputes, so absolute rates are not comparable across drivers. The count is used for one thing: to bound how much room a corpus has left.

**Named failure mode — budgeting a comparison on a corpus the baseline already fills.** Symptom: a two-arm matrix is planned without anyone asking what the reference configuration solves, and the flat result is reported as a finding. The fix is one subtraction before the run: take the baseline's solved set out of the candidate tasks; if what remains cannot reach the discordant count a paired test needs at the planned corpus size, move to a harder band first.

### Point 6 · The counter-example: a perfect row that supports no decision

Construct the counter-example the honest reader has been waiting for. Keep the row {{num:m7_flash_solved}} exactly as it prints and change only the mechanism behind it: the test file sits in the working directory, the configuration reads it and emits the expected output. It solves every task in every repetition — headroom {{num:m7_headroom_flash}}, agreement perfect, interval collapsed onto the point estimate. Nothing in the row changed, and the sentence it supports flipped from "this model solves these tasks" to "this model can find the answers".

A second counter-example is not constructed at all, it is recorded: the corpus's own baseline fills {{num:m4_baseline_solved}} of {{num:m4_baseline_total}}, so a band lying beneath every competent configuration is the companion's ordinary state of affairs. Put the two together and the row supports a smaller sentence than the one usually written after it: this configuration finished this band's tasks inside this budget on this day. That sentence is worth having — it is a statement about a configuration and a corpus, which is what a score is. It is not a statement about a model's capability, which is what the row's neighbours usually say.

**Named failure mode — reading a saturated row as evidence of capability.** Symptom: a row prints {{num:m7_flash_solved}} and no headroom line is printed beside it, so the reader cannot see that the corpus had nothing left that could fail. The fix is to print headroom and the failure kinds beside every solved count — `headroom {{num:m7_headroom_flash}} (too saturated)` is the line that turns a score into a claim about the corpus — and to move to a harder band before the row is quoted as a capability.

## Self-check

1. An arm solves every task in every repetition. What is its repeat agreement, and why is that number not evidence about the instrument?
2. Name the three validity questions and say what each would ask of the cross-vendor report.
3. `flash` headroom is {{num:m7_headroom_flash}} and `glm` headroom is {{num:m7_headroom_glm}}. Why could no paired test on this corpus have returned a verdict of "different", whatever the two models were?

## How this chapter connects

Chapter 7 takes the headroom count computed here and asks whose fluctuation is in the score: if a score belongs to a configuration, its variance decomposes over model, harness, task and repetition, and a saturated corpus is the case where the task component disappears. The corpus arithmetic that predicts a paired verdict from a baseline is chapter 23; the three kinds of flat table — a corpus that cannot see, models that agree, a run that was not an experiment — are separated in chapter 27; and what validity asks of an agent that is not a coding harness is the subject of chapter 31.

[^ai-agents-that-matter]: Kapoor, S., Stroebl, B., Siegel, Z. S., et al. (2024). AI Agents That Matter. arXiv:2407.01502. <https://arxiv.org/abs/2407.01502>
[^benchmarks-as-software]: Buchanan, E. K., Zhou, C., & Linderman, S. W. (2026). Benchmarks as Software: Terminal-Bench and the Case for Continuous Benchmarks. arXiv:2611.08417. <https://arxiv.org/abs/2611.08417>
