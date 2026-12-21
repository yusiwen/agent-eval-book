<!-- status: done -->
<!-- evidence: M -->
<!-- lab: labs/17-cost-and-pareto/lab17_cost.py -->

# Chapter 17 — Cost Is Part of the Score

> **Thesis**: Two configurations that solve the same tasks can differ by {{num:cost_ratio}} in median tokens, and the companion's own cost-per-solved-task column is one of two definitions that disagree by {{num:cost_gap_t3}} on a single tier of a single arm — so a solved count without a token column beside it is a half-read result, and a price quoted without the name of its definition is a number nobody can recompute.
>
> **Deliverable**: one command that prints both definitions beside the solved count, the ratio line and the two tier gap lines, and the arithmetic for reading an arm as a point on a cost-versus-solved frontier instead of as a rank.

## What this chapter is about

For sixteen chapters the tables in this book have carried a column of tokens and the prose has read the column of solved tasks. A ranking needs a score, the solved count was the score, and the tokens were the footnote. This chapter reads the footnote.

The m5 matrix makes the cost of skipping it plain. Three configurations across two harnesses, one task list of two tier-1 tasks, one attempt each. Two of the arms solve both tasks. One of those two runs at a median of {{num:cost_m5_tc_median}} tokens and the other at {{num:cost_m5_oc_median}}. The ratio between them is {{num:cost_ratio}}. Read the solved column and you write "tie"; read across to the token column and the tie acquires a price that is not a rounding detail.

The rest of the chapter turns on a smaller trap in the same table. The companion's report prints a column headed tokens per solved task, and the companion's code computes two quantities that could both carry that name — one from the arm's total tokens, one from the tier's per-task medians — which differ by {{num:cost_gap_t2}} on `flash`'s tier 2 and by {{num:cost_gap_t3}} on its tier 3, and by {{num:cost_plan_gap}} on the build baseline's tier 3 according to the companion's own PLAN. Two prints of the same rows, no arithmetic error in either, and a quoted figure that cannot be checked until you say which one was printed.

- [ ] Cost is part of the score
- [ ] Two definitions of tokens per solved task
- [ ] Pareto, not a point
- [ ] A single number hides cost
- [ ] The lab: read the ratio line and the two tier gap lines
- [ ] Counter-example and named failure modes

### Point 1 · Cost is part of the score

The m5 matrix is the smallest comparison this book has: three configurations, two harnesses, two tier-1 tasks, one attempt per task. `tc-flash` runs on the tinycode harness; `oc-deepseek` and `oc-glm` run on opencode. Each arm is one row, and the row carries both what the arm solved and what it spent.

| Arm | Model | Harness | Solved | Median tokens | Tokens per solved task |
|---|---|---|---|---|---|
| `oc-deepseek` | `opencode/deepseek-v4.1-flash-free` | opencode | both tasks | {{num:cost_m5_oc_median}} | {{num:cost_m5_oc_tps}} |
| `oc-glm` | `opencode/glm-5.3-flash-free` | opencode | neither task, both attempts `error` | none spent | not defined |
| `tc-flash` | `deepseek-flash` | tinycode | both tasks | {{num:cost_m5_tc_median}} | {{num:cost_m5_tc_tps}} |

Read the solved column first, the way every earlier chapter did: two of the three arms solved every task and one solved none, so a scoreboard built on that column alone reports a tie between the top two. Read across to the token columns and the tie splits — {{num:cost_m5_tc_median}} tokens at the median against {{num:cost_m5_oc_median}}, a ratio of {{num:cost_ratio}}, and {{num:cost_m5_tc_tps}} against {{num:cost_m5_oc_tps}} per solved task. Same tasks, same verdict on every task, more than an order of magnitude apart on the bill.

The third row is the one to keep in mind for point 5. `oc-glm` solved neither task, and both attempts stopped with `error` before spending a token, so its tokens per solved task is a division by zero that the code prints as zero. That zero is not cheapness; it is the absence of an attempt.

A caveat travels with the ratio and is not optional. Two tasks, one attempt each: an arm's median over two attempts is the upper of the two numbers, so each arm's headline token figure is one of its two attempts. {{num:cost_ratio}} is therefore a ratio between attempts of two configurations on two tasks, not a property of tinycode and opencode as such. It is enough to show the scale of what a solved-count table hides, not evidence that one harness is cheaper than another in general: the claim is about the column, not the vendors.

**Named failure mode — reading the solved column and calling it a tie.** Symptom: two rows carry the same solved count, the chapter writes "no difference", and the arm that spent {{num:cost_ratio}} as much is kept because nothing in the table asked about it. The fix is to print the token column beside the solved column before any verdict is written, and to treat a tie on solved as a tie on solved only.

### Point 2 · Two definitions of tokens per solved task

Every report in the companion prints a column headed tokens per solved task. The companion's cost module computes that quantity twice, from the same rows, with different numerators and different denominators, and prints both with the gap between them.

| Definition | Numerator | Denominator | On `flash`, m4 |
|---|---|---|---|
| arm-level | every attempt's tokens, failures included | the arm's solved tasks | {{num:cost_m4_flash_tps}} |
| tier-level, tier 2 | sum of per-task median tokens × repetitions | the tier's solved tasks | {{num:cost_m4_flash_t2}} (gap {{num:cost_gap_t2}}) |
| tier-level, tier 3 | sum of per-task median tokens × repetitions | the tier's solved tasks | {{num:cost_m4_flash_t3}} (gap {{num:cost_gap_t3}}) |

{{figure:12}}

The arm-level definition is the obvious one: add up what every attempt cost, divide by the number of tasks solved, and truncate the quotient to a whole number. A failed attempt's tokens stay in the numerator — the money was spent whether or not it passed. The tier-level definition builds from per-task medians instead: for each task take the median tokens of its attempts, add those medians up inside the tier, multiply by the repetition count, divide by the tier's solved count. Figure 12 draws the two definitions on `flash`'s tier 3: same rows, two denominators, one gap. Two consequences follow. The definitions divide by different denominators — the tier's solved count, not the arm's. And a single runaway attempt moves the arm total while leaving its task's median where it was; the companion's PLAN puts the same point in one clause: one expensive outlier moves the first and not the second.

Run both definitions on `flash`'s m4 rows. The arm prints {{num:cost_m4_flash_tps}}. The tier block prints {{num:cost_m4_flash_t2}} for tier 2 and {{num:cost_m4_flash_t3}} for tier 3, and the gap lines say the arm's value sits {{num:cost_gap_t2}} away from tier 2's and {{num:cost_gap_t3}} away from tier 3's — in opposite directions. So the headline number is neither an upper nor a lower bound on a tier: quote it for a tier-3 claim and you are off by {{num:cost_gap_t3}}, quote it for a tier-2 claim and you are off, on the other side, by {{num:cost_gap_t2}}.

Which definition is the one printed? The report's headline table prints the arm-level number, one figure per arm, and no tier column at all. The tier-level numbers appear only in the tier block, the `tier 2:` and `tier 3:` lines of point 5's output. The companion's PLAN records {{num:cost_plan_gap}} on the build baseline's tier 3, and that number is the gap between the two definitions — the tier-level definition applied to a different arm. It is not a cost and it does not contradict the report; the report printed the other definition, and the PLAN is quoting the size of the disagreement.

Both numbers are right and they answer different questions. The arm-level figure answers "what did this arm spend, all attempts counted, per task it solved". The tier-level figure answers "what does a solved task in this tier cost at its typical usage". Neither is the cost per solved task; each is one.

The slice decides which arm comes out cheaper. In the transcript of point 5, `flash` is the cheaper of the two m4 arms on tier 2 and `local` is the cheaper on tier 3; the ordering flips with the tier. That is not a paradox. It is what happens when a summary over an arm is quoted for a slice it was never computed for.

**Named failure mode — the unlabelled cost column.** Symptom: two people quote different numbers for the same arm from the same report, each able to show their arithmetic, and a reviewer trying to reproduce either cannot tell which denominator it used. The fix is to print the label with the number — `arm` or `tier 3` — plus the definition and the solved count beside it.

### Point 3 · Pareto, not a point

A configuration is a pair, not a number: tasks solved on one axis, tokens on the other. On that plane one configuration dominates another when it solves at least as many tasks and spends no more, strictly better on one of the two. The set of configurations nothing else dominates is the frontier, and the payoff of thinking in pairs is the sentence the companion's own report puts above its Pareto table: a configuration that keeps its solved count while spending twice as much is a regression, and it is invisible in a single number.

The m7 report is the cleanest case in the corpus. `flash` solved {{num:m7_flash_solved}} at {{num:cost_m7_flash_tps}} tokens per solved task, with a median of {{num:cost_m7_flash_median}} tokens; `glm` solved {{num:m7_glm_solved}} and costs {{num:cost_m7_glm_tps}} per solved task.

**m7 frontier (out of 16)**

| Arm | Tasks solved | Tokens per solved task | Reading |
|---|---|---|---|
| `flash`, m7 | {{num:m7_flash_solved}} | {{num:cost_m7_flash_tps}} | not dominated |
| `glm`, m7 | {{num:m7_glm_solved}} | {{num:cost_m7_glm_tps}} | dominated on both axes |

**m5 frontier (out of 2)**

| Arm | Tasks solved | Tokens per solved task | Reading |
|---|---|---|---|
| `oc-deepseek`, m5 | both | {{num:cost_m5_oc_tps}} | not dominated |
| `tc-flash`, m5 | both | {{num:cost_m5_tc_tps}} | dominated on the pair |

`glm` solved {{num:m7_glm_solved}} tasks and spends more per solved task: worse on both coordinates, with no place on the frontier to stand. In m5 the same shape appears between two arms that tie on the solved column: `tc-flash` and `oc-deepseek` each solved both tasks, and one of them spends {{num:cost_tps_ratio}} as many tokens per solved task as the other. A table with one axis ranks those two equal. A table of pairs ranks one of them strictly worse.

An honesty note belongs in the same breath. Dominance is a statement about the printed pair, not about the models; chapter 1's paired test showed this twelve-task corpus cannot distinguish two arms whose solved counts differ, so the ordering of point estimates is not a significance claim. But the opposite mistake is the one this point exists for: two arms with the same solved count are not equal if one spends more, and a single-number score cannot say so because it has one axis to say it on.

**Named failure mode — ranking a dominated configuration as tied.** Symptom: an arm reports the same solved count as the previous release while its spend doubles; the accuracy table shows no movement, nothing is flagged, and the change ships as a neutral refactor. The fix is to compare pairs and to treat "same solved, more tokens" as a regression.

### Point 4 · A single number hides cost

Two observations separate an accuracy figure from a cost-controlled one.

The first is that accuracy alone cannot see price. A system can be a hundred times more expensive than another and a percentage point more accurate, and a table printing only the accuracy column contains everything needed to choose the expensive one. Nothing in a solved rate records what it cost to reach, so a comparison on solved rates alone is a comparison with an unused variable: it can be won by buying it.

The second is that retrying is the cheapest way to raise a solved count. A retry takes an attempt that failed, runs it again, and can turn a task from unsolved into solved, at the price of a second attempt's tokens. Nothing in the solved-count metric bounds how many retries are spent, so accuracy at any cost is a quantity an agent can always increase, and a comparison between two arms with different retry budgets compares the budgets, not the arms' ability. This is the argument Kapoor et al. (2024)[^ai-agents-that-matter] make in *AI Agents That Matter* when they ask for cost control in benchmark reporting: a gain that arrives by spending more is a gain in the allowance, and a benchmark that neither fixes nor reports the allowance cannot tell the two apart. The scope of their claim is benchmark practice in the literature; this chapter applies the argument to two committed reports and quotes none of the paper's own measurements.

The remedy is a fixed budget or a pair. Chapter 18 makes the budget itself the specification; for this chapter the pair is enough — the solved count with the token column beside it, the definition named, or two arms compared at the same spend. Cost here means tokens and only tokens: the reports record steps, tokens and wall-clock, and no currency. Tokens are the priced input and the one figure a reader can check against the rows.

**Named failure mode — retries read as ability.** Symptom: the arm with the higher solved count is also the arm that was given more attempts or a larger token budget, and the ranking reverses on a second matrix with the budgets matched. The fix is to write the budget next to the score and to compare at matched cost, or to read the frontier.

### Point 5 · The lab: read the ratio line and the two tier gap lines

One command recomputes every number in this chapter from the committed rows it reads: per arm the median tokens, the tokens per solved task and the solved count, then the tier block, then the ratio between the most and least expensive medians (the zero-median arm is excluded).

```bash
python3 -m booklab.cost reports/m5-2026-11-22/merged.json reports/m4-2026-11-21/report.json
```

```
# reports/m5-2026-11-22/merged.json
oc-deepseek: median 5941 tokens · tokens/solved 5709 · solved 2/2
  tier 1: tokens/solved 5709 (arm 5709, gap 0.0%)
oc-glm: median 0 tokens · tokens/solved 0 · solved 0/2
  tier 1: tokens/solved 0 (arm 0, gap 0.0%)
tc-flash: median 328274 tokens · tokens/solved 185863 · solved 2/2
  tier 1: tokens/solved 185863 (arm 185863, gap 0.0%)
ratio tc-flash/oc-deepseek median tokens: 55.3x
ratio tc-flash/oc-deepseek tokens/solved: 32.6x
# reports/m4-2026-11-21/report.json
flash: median 37889 tokens · tokens/solved 141174 · solved 10/12
  tier 2: tokens/solved 75652 (arm 141174, gap 86.6%)
  tier 3: tokens/solved 225386 (arm 141174, gap 37.4%)
local: median 50764 tokens · tokens/solved 122598 · solved 11/12
  tier 2: tokens/solved 153882 (arm 122598, gap 20.3%)
  tier 3: tokens/solved 151629 (arm 122598, gap 19.1%)
ratio local/flash median tokens: 1.3x
ratio flash/local tokens/solved: 1.2x
```

Three lines in that output are the chapter. The median-token ratio line — `ratio tc-flash/oc-deepseek median tokens: {{num:cost_ratio}}` — is point 1 compressed into one line: two arms that solved the same two tasks, that far apart on the median. The two tier gap lines are point 2: on `flash`, tier 2 prints {{num:cost_m4_flash_t2}} and tier 3 prints {{num:cost_m4_flash_t3}} against the arm's {{num:cost_m4_flash_tps}}, with gaps of {{num:cost_gap_t2}} and {{num:cost_gap_t3}} in opposite directions. The `oc-glm` line is the row that reads like a bargain: a zero median, zero tokens per solved task, nothing solved.

The chapter's lab is the program that checks those claims rather than printing them: `labs/17-cost-and-pareto/lab17_cost.py` re-derives the ratio and both tier gaps and exits non-zero if a recomputed value disagrees with the report. Its exit code is the verdict.

**Named failure mode — reading a zero cost as a cheap arm.** Symptom: an arm prints a zero token median and a zero tokens per solved task because every attempt stopped in error before the first call, and a reader sorting the cost column puts it first. The fix is to print the solved count and the stop class beside the cost; a zero denominator is not a price.

### Point 6 · Counter-example and named failure modes

Start with the counter-example, the chapter in one row: `flash`'s row in the m4 report. The headline column says {{num:cost_m4_flash_tps}} tokens per solved task. The tier block of the same report, computed from the same rows, says {{num:cost_m4_flash_t3}} for tier 3 — a gap of {{num:cost_gap_t3}} — and {{num:cost_m4_flash_t2}} for tier 2, on the other side of the headline by {{num:cost_gap_t2}}. Three prints of one arm's cost per solved task, no arithmetic error in any of them, and a reader quoting the headline for tier 3 is off by that gap without having mistyped anything. The defect is not in the numbers. It is in the sentence that quotes one of them without its name.

**Named failure mode — comparing two systems by accuracy alone.** Symptom: a table with a solved column and a token column, and a verdict written from the first column; two arms tie and the expensive one is kept, or an arm that retried its way to one more solve is called an improvement, and both decisions look supported because the second column was never read. The fix is to print both definitions of cost per solved task and the solved count beside the cost, and to compare the pair (solved, tokens) rather than one coordinate of it.

**Named failure mode — quoting cost per solved without naming the definition.** Symptom: a cost on a slide, in an issue or in a plan with the denominator left out; the same figure quoted differently two hours later; a recomputation that reproduces neither. The fix is the same sentence: print both definitions and the solved count beside each. A cost per solved task that cannot be recomputed from the rows is a claim, not a measurement.

What this chapter does not prove is as specific as what it does. It does not prove that tokens are money — they are the priced input and the price list is not in the report. It does not claim that a ratio measured on a two-task matrix transfers to other tasks or other models. And it does not say that one of the two definitions is the right one; only that the definition printed has to be the definition named.

## Self-check

1. Two arms solve every task in the m5 matrix and a report ranks them equal. Which column has to be printed beside the solved count before that ranking means anything, and what does `oc-glm`'s zero in that column mean?
2. `flash`'s headline column says {{num:cost_m4_flash_tps}}. A tier-3 claim quotes the same figure. How far off is the claim, on which side, and by which definition was the headline computed?
3. A configuration raises its solved count by allowing more retries. What has to be fixed before the rise can be attributed to the configuration rather than to the retries?

## How this chapter connects

Chapter 18 turns the budget into a specification, because a cost column measured under an unstated budget is measuring the budget. Chapter 20 places cost among the six dimensions a report has to declare, none optional. Chapter 26 runs the same two definitions through a second harness. The concept handed off is the price of a score: this chapter says where the cost column comes from and why it has two denominators; the chapters ahead say how to fix the budget that produces it and how to report it beside everything else.

[^ai-agents-that-matter]: Kapoor, S., Stroebl, B., Siegel, Z. S., et al. (2024). AI Agents That Matter. arXiv:2407.01502. <https://arxiv.org/abs/2407.01502>
