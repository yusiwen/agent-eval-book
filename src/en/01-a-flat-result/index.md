<!-- status: review -->
<!-- evidence: M -->
<!-- lab: labs/01-a-flat-result/lab1_recount.py -->

# Chapter 1 — A Real Flat Result

> **Thesis**: One matrix came back flat twice — {{num:m4_s1_solved}} per arm at {{num:m4_s1_rate}} on its first pass, then {{num:m4_s2_flash_solved}} against {{num:m4_s2_local_solved}} after a silent step-budget override was removed — and both times the flat answer was computable before the run from a baseline that already solved {{num:m4_baseline_solved}} of {{num:m4_baseline_total}}. What the {{num:m4_s1_attempts}} attempts bought was a failure cause, not a conclusion.
>
> **Deliverable**: one command that recounts the report from its own rows, and the arithmetic that tells you when twelve tasks cannot answer the question you asked.

## What this chapter is about

Someone hands you a report with two rows in it. The same harness, the same tasks, two configurations that differ in the model. One row solved a little more than the other. Your job is to say whether one of them is better.

The report below is a real one, from the companion repository `agent-harness-eval` that this book uses throughout, pinned at commit `87c4dc8`. It lives at `reports/m4-2026-11-21/report.md`. The two configuration rows are quoted from its Configuration table, with a model column added from its Models header and its Tokens-per-solved column dropped:

| Configuration | Model | Solved | Pass rate | Reps agreed | Median steps | Median tokens |
|---|---|---|---|---|---|---|
| `flash` | deepseek/deepseek-flash | {{num:m4_s2_flash_solved}} | {{num:m4_flash_pass_rate}} | {{num:m4_flash_agreed}} | {{num:m4_flash_median_steps}} | {{num:m4_flash_median_tokens}} |
| `local` | local/qwen3.8-27b | {{num:m4_s2_local_solved}} | {{num:m4_local_pass_rate}} | {{num:m4_local_agreed}} | {{num:m4_local_median_steps}} | {{num:m4_local_median_tokens}} |

This is a real matrix, and it is worth saying what the matrix is before reading the table. The corpus is the twelve module tasks from tiers 2 and 3 of the TinyCode evaluation set; each task supplies a description, a working directory and a grading command, and the task counts as solved when that command exits 0. Both arms run the same harness in the same build mode, with only the model differing: `flash` runs the hosted deepseek-flash and `local` the local qwen3.8-27b, with two repetitions per task for forty-eight attempts in all. Because everything except the model is held fixed, the question this chapter asks is whether the corpus can see the model axis at all.

The table asks to be read as a ranking, and a reader who does that will say the local model is slightly better. A reader who distrusts small differences will say the two are the same. Both readings are wrong, and this chapter is about the difference between them: the report can tell you that these arms are indistinguishable on this corpus, and it cannot tell you the two models are equal. Those are different sentences, and only one of them is supported by the numbers.

- [ ] The table, and the question it invites
- [ ] The pass that came before this report
- [ ] The answer was on the desk before the run
- [ ] Twelve tasks need a six-to-zero split
- [ ] What the run did buy
- [ ] Recompute it

### Point 1 · The table, and the question it invites

Read the table again, slowly, and notice that three different numbers are sitting under one name: a solved count, a pass rate and an agreement rate. They answer three different questions. How many tasks did this configuration solve in every repetition ({{num:m4_s2_flash_solved}} for `flash`)? How many of its attempts passed ({{num:m4_flash_pass_rate}})? How many tasks did its repetitions agree on at all ({{num:m4_flash_agreed}})? Collapsing them into "92%" is how the attempt pass rate gets quoted as the task solved rate.

The three denominators differ, and that is worth remembering. The solved count is per task: a task counts as solved only when both its repetitions pass. The pass rate is per attempt: passes out of twenty-four attempts, divided by twenty-four. Agreement returns to tasks: the share of tasks whose two repetitions reached the same verdict. Because the denominators differ, a configuration can show ten solved and a pass rate of 92% at once — not a contradiction, just two different quantities.

The same report directory's paired.md carries the verdict on the question you actually asked. Paired by task, the two arms agree on most tasks and disagree on {{num:m4_discordant}}: {{num:m4_b}} task was solved by `flash` alone and {{num:m4_c}} by `local`. The paired test then reports p = {{num:m4_paired_p}}, a pass-rate difference of {{num:m4_paired_diff}} with a 95% interval of {{num:m4_paired_interval}}. The interval contains zero. The report says **indistinguishable**.

Notice that the disagreement count is tiny. Three tasks out of twelve is not a model that is three points better; it is a corpus that can barely see the difference. The rest of the chapter turns that feeling into arithmetic.

**Named failure mode — reading a solved count as a ranking.** Symptom: a one-task difference is quoted as "beats", and the sentence has no interval next to it. The fix is not to ignore small differences; it is to ask what the test on disagreements says, and whether that test could have said anything else.

### Point 2 · The pass that came before this report

The table above is the *second* pass. Before it, the same matrix of {{num:m4_s1_tasks}} tasks (two repetitions per task) ran once and came back with a flatter number still: {{num:m4_s1_solved}} per arm at {{num:m4_s1_rate}}, intervals overlapping, three failed attempts, none of them a wrong fix. That first run took {{num:m4_s1_minutes}} minutes and produced a table which looked like the end of the question.

It was not, because both arm files contained a field nobody had chosen:

```json
{"name": "flash", "max_steps": 40}
```

The reference driver that the corpus was defined against names no step budget at all. Setting one to 40 in the variant file was a different experiment wearing the same clothes. Under that budget, the one task with any headroom, `expr-eval`, saw a flash attempt hit `step_limit` at {{num:m4_burn_steps}} steps after {{num:m4_override_tokens}} tokens; with the override removed the same model finished it in {{num:m4_clean_a}} and {{num:m4_clean_b}} steps. The first pass's numbers were void, and the report you read at the top of this chapter is the re-measurement with the override gone.

The failure class survived the correction, and that is the only thing the run bought for its minutes: every failed attempt was `step_limit` or `error`, and none of them was a wrong fix. A solved count calls `expr-eval` the hardest task. The failure class says something more useful: it was the only task with headroom, and nobody finished it.

**Named failure mode — an unexamined field changes the experiment.** Symptom: the same task finishes at a different step count and a different stop class when a single field is removed from the arm file. The fix is to write down every setting that reached the agent, and to diff those settings against the reference before trusting any number.

### Point 3 · The answer was on the desk before the run

Before either pass ran, the corpus's committed baseline already recorded the reference configuration solving {{num:m4_baseline_solved}} of {{num:m4_baseline_total}} tasks in every repetition. Stop and think about what that implies for two models that are both competent. If both solve the same seventeen tasks every time, they can disagree on at most one task; if each misses a different one of the eighteen, they disagree on two, one in each direction. Either way, a twelve-task corpus cannot produce the six-way split a paired test needs.

That is not a subtle piece of statistics; it is thirty seconds of arithmetic with numbers already on disk. The run happened anyway and bought one fact that could not have been predicted from the baseline: what the failures actually looked like. That is worth having — failure classes do not appear in a baseline's solved counts — but it is not the ranking anyone was hoping for.

A caveat belongs in the same sentence, because this book will not quote an absolute rate from that baseline table beside the numbers it recomputes. The baseline comes from a different driver than the one that produced the report above; the project's own gate could not make the two drivers produce identical trajectories, so absolute rates are not comparable across them. Counting how many tasks the baseline solved is used here for one thing only: to bound how much room a twelve-task corpus has to separate anything.

**Named failure mode — designing a matrix for a saturated corpus.** Symptom: both arms solve almost every task in every repetition, and the interval is wide while the point estimates look close. The fix is to compute the corpus's resolving power first, from the baseline you already have, and to move to a harder band or a bigger corpus before spending the run.

### Point 4 · Twelve tasks need a six-to-zero split

How much evidence is twelve tasks? The paired binary test the companion uses is exact McNemar's test, and its two-sided p-value for a split where every disagreeing task leans the same way is simple enough to compute by hand: with k discordant tasks out of twelve, p is 2 to the power 1 − k.

| Discordant, all one way | Exact McNemar p |
|---|---|
| 3 of 12 | {{num:mcnemar_p3}} |
| 4 of 12 | {{num:mcnemar_p4}} |
| 5 of 12 | {{num:mcnemar_p5}} |
| 6 of 12 | {{num:mcnemar_p6}} |

Six tasks out of twelve is half the corpus disagreeing in one direction — not a subtle model difference, a different product. A realistic gap between two competent models needs about {{num:m4_twenty_tasks}} tasks before a paired test can register it. So a flat axis on twelve tasks is a statement about the corpus, not about the models.

You can check the ladder yourself, and the program prints it:

```bash
python3 -m booklab.mcnemar_table --n 12
```

```
all-one-way split: k discordant out of n, exact two-sided McNemar
1 of 12 discordant -> p = 1.000
2 of 12 discordant -> p = 0.500
3 of 12 discordant -> p = 0.250
4 of 12 discordant -> p = 0.125
5 of 12 discordant -> p = 0.062
6 of 12 discordant -> p = 0.031
min discordant for p < 0.05 at n=12: 6
```

Two consequences follow, and both return later. Repetitions do not buy evidence: McNemar's unit is the task, so raising repetitions from two to four sharpens each task's verdict and adds not one unit of evidence. And a corpus with sixteen tasks is still too small: the cross-vendor pair in chapter 2 has three discordant tasks, below the {{num:mcnemar_min_discordant}} an all-one-way split needs.

**Named failure mode — repetitions mistaken for power.** Symptom: someone raises `reps` from 2 to 4 and expects a flat result to become decisive, and it stays exactly as flat. The fix is to count tasks, not attempts, when you are asking whether the corpus can answer the question.

### Point 5 · What the run did buy

Go back to the failed attempts and look at how they ended instead of at whether they passed. Every non-pass in the report is `step_limit` or `error`; the earlier pass recorded all three failures as budget or harness failures and none of them as a wrong answer. When the only failure class you ever see is "ran out", you have measured the size of the budget, not the difficulty of the task — a budget stop scored as a failure reports the success rate of a starved agent.

This is where the next chapter goes looking for more data: a second corpus, a second vendor, and a run where some failures are genuine wrong answers. One of those failures will be worth more than a dozen clean rows, because a corpus on which the agent is never wrong can measure endurance but not understanding.

**Named failure mode — scoring a budget stop as a failure of the agent.** Symptom: the report's hardest tasks are all `step_limit` or `timeout`, and no task ever reaches `final` with a failing suite. The fix is to print both columns — how the attempt stopped and whether it passed — and to read them apart.

### Point 6 · Recompute it

Here is the chapter's one command. It reads the committed report and recounts every headline from its per-attempt rows, then checks itself against the report's own configuration block and against the paired result:

```bash
python3 -m booklab.recount reports/m4-2026-11-21/report.json
```

```
report: report.json
arm flash: solved 10/12 · pass rate 92% (22/24) · agreed 83% (10/12)
arm local: solved 11/12 · pass rate 96% (23/24) · agreed 92% (11/12)
verdict indistinguishable · p = 1.000 · difference -0.042 · interval [-0.167, +0.083] · discordant 3 (1 flash alone, 2 local)
```

Nothing in that output called a model. If the counts had disagreed with the report's configuration block, the command would have printed a mismatch and exited non-zero. That is the shape every number in this book takes: a printed value, a command that re-derives it from rows, and a non-zero exit when they stop agreeing.

One more thing to notice: the report's own interval column says {{num:m4_flash_interval}} for `flash` and {{num:m4_local_interval}} for `local`. A 95% interval that spans almost the whole range from the worst to the best possible rate is not a defect in the tool; it is the corpus saying out loud how little it knows.

## Self-check

1. The report shows ten solved against eleven solved. Why is "the local model is better" still wrong?
2. Which number in the report distinguishes "this arm is reliable" from "this arm passed often", and where would you look to recompute it?
3. Sixteen tasks, three discordant, all one way. What does an exact paired test say, and what does the corpus say about itself?

## How this chapter connects

Chapter 2 puts the machinery in your hands: the pinned checkout, the offline suite and the two commands this chapter quoted, each with the line it prints. The arithmetic that turned a gut feeling about three discordant tasks into a threshold is derived from first principles in chapter 10, and the three meanings of a flat table are separated in chapter 27.
