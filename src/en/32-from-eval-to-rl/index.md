<!-- status: done -->
<!-- evidence: R -->
<!-- lab: none -->

# Chapter 32 — Evaluation Is Read-Only; RL Changes the Weights

> **Thesis**: Evaluation and reinforcement learning share a kernel — a task distribution and a grader — but one reports on a configuration while the other rewrites it, and the direction between them is one-way: a good evaluation can become an RL environment, never the reverse; and an evaluation set that has also been an RL environment is no longer held out, because an agent can encode test answers into its policy.
>
> **Deliverable**: a table that keeps the two regimes apart, a holdout discipline that survives retraining, and the named failure mode to check any claim whose evidence came out of the training loop.

## What this chapter is about

Every chapter before this one used a number to describe a configuration and then stopped. The weights did not move while the measurement ran: the model was what it was, the harness was what it was, and the score belonged to the pair. This chapter is about the one place where the object under measurement is allowed to change — a training loop — and about the single piece of discipline that keeps a measurement a measurement once it does.

Evaluation and reinforcement learning (RL) share a kernel: a distribution of tasks and a grader that turns an attempt into a verdict. The shared kernel is why the arithmetic of this book applies to both, and it is also why the two get confused. An evaluation reports; an RL environment trains. One corpus can serve either, and a corpus that has served the second can no longer serve the first.

Two sources carry the chapter. Kapoor et al. (2024)[^ai-agents-that-matter], *AI Agents That Matter*, is where the holdout, the cost control, the weak baseline and the reproduction spread come from. Buchanan et al. (2026)[^benchmarks-as-software], *Benchmarks as Software*, is where the maintenance debt comes from, scoped to the benchmark they audited. Everything else here is this book's own bookkeeping.

- [ ] Evaluation is read-only; RL changes the weights
- [ ] A set that is also an RL environment must be held out
- [ ] Accuracy has no natural ceiling; cost grows unbounded
- [ ] Reproduction spread is wider than any one number
- [ ] The boundary in this book
- [ ] The counter-example: the eval set that is also the training set

### Point 1 · Evaluation is read-only; RL changes the weights

Put the two regimes side by side and ask what a reader of each report is entitled to. The table is the chapter in miniature:

| Question | Evaluation | Reinforcement learning |
|---|---|---|
| What changes while the measurement runs? | nothing — the configuration is fixed and attempts accumulate | the policy's weights, on every update |
| What is held out? | a task set nobody tuned the harness or the grader on | the tasks the reward was computed on; a separate set for generalisation |
| What does a leak look like? | expected answers or a test file inside the directory the agent reads | a policy that has learned the grader's preferences and answers the way the reward wanted |
| What is the output? | a score for one configuration | a policy, and a reward curve beside it |

The direction between the two is one-way. The companion repository's README says it in the paragraph this chapter is built on:

```
- Static model capability (MMLU / GSM8K, where the object is a bare model): `lm-evaluation-harness`,
  `EvalScope` — different object, different rules, do not mix.
- Training: eval is read-only measurement; RL changes weights. They share a kernel (task distribution +
  verifier), but the direction is one-way — a good eval can become an RL environment, never the reverse.
```

The one-way direction is easy to see once you list what an environment needs. An RL environment wants a resettable workspace, a task distribution to sample prompts from, a grader that can be called many times per task, and a budget that bounds each episode. A well-run evaluation already has all four — that is exactly what the driver and the corpus in the companion provide. Turning an evaluation into an environment is a change of loop around machinery that already exists, so a good evaluation becomes a much better environment than a fresh one does.

The reverse does not follow, and the reason is about information, not effort: a training run ends with a policy and a reward curve, and neither tells you what the model would have scored before it trained — the earlier weights are gone, and the reward was computed on the tasks the policy was fitted to. To get a score back you must run a fresh measurement on tasks the loop never touched. Training destroys the before-picture; evaluation does not produce a policy.

**Named failure mode — quoting a training run as a measurement.** Symptom: the highest reward the loop ever printed appears in a report as "solves so many of these", with no note that the reward came from the same tasks. The fix is to label anything printed inside the loop a training curve, and to report as a score only a later run on tasks the loop never saw.

### Point 2 · A set that is also an RL environment must be held out

Training-data contamination is the failure everyone names first: the model has read the test text and can recall it. For an agent that story is too gentle. An agent can encode test answers directly into its policy — a sharper failure than training-data contamination — because it does not need to recall the text: given a grader it can call and enough updates, it can learn the behaviour that produces the answer the grader accepts. A policy that reads the test file sitting in its working directory, or emits the string the grader rewards, has learned a behaviour rather than a memory, and that behaviour carries to every task that shares the grader's shape. On one evaluation that is a shortcut; inside an environment that is a policy.

The size of an agent benchmark makes the loop cheap to close. Benchmarks of this kind typically hold only `{{num:ev_samples}}`, so a few passes can touch every task, and the set stops being a bound on tuning: it becomes a fraction of the training data. Under RL the same shortcut stops being an accident of one episode and becomes the thing the policy is paid to do, which is why the set must be held out from the training distribution.

Holding a set out does not, on its own, make it trustworthy, because a held-out set is also software. Buchanan et al. (2026) audit a benchmark that had been human-reviewed and red-teamed before release and find {{num:ev_tasks_defective}} of its tasks defective on later audit; repairing them moved accuracy by {{num:ev_accuracy_shift}}. The scope matters as much as the magnitude: that is one audited benchmark and its task family, so read it as "maintenance debt is real and large", not as a defect rate for your corpus. The consequence for this chapter is direct either way. Holding a set out protects you from your own tuning and does nothing about defects that were in the set before the holdout was drawn. A held-out set has to be re-audited, versioned, and its repairs re-quoted with the corrected accuracy.

**Named failure mode — the holdout nobody re-audited.** Symptom: a set is quoted as untouched, while the corpus has been repaired since the holdout was drawn and no one can say which tasks changed. The fix is to pin the corpus version beside the holdout version; on every repair, re-audit the holdout and re-grade rather than compare across versions.

### Point 3 · Accuracy has no natural ceiling; cost grows unbounded

Accuracy has no natural ceiling under retries. If a failed attempt may be tried again, the score can be driven up to the maximum by spending, while cost grows unbounded; so any accuracy comparison must be cost-controlled. A reported number is therefore a pair — accuracy and the cost it was bought at — and a comparison is a Pareto point rather than a scalar; chapter 17 does that reading in full.

Cost control has a twin: a weak baseline, which is mandatory. The companion's own outline puts the rule in two sentences — direct prompting, single-turn tools, no retry, and then: "If the weak baseline ties your harness, the complexity bought nothing." Kapoor et al. (2024) supply the evidence: three deliberately simple baseline agents outperform many complex agent architectures on code benchmarks at far lower cost. Under RL the same rule reads as a reward question. The untrained policy, or a policy given the simple baseline's prompt, is the reward that already existed before the loop started; if training ties it, the infrastructure has improved nothing measurable and the paper has a figure instead of a finding.

**Named failure mode — accuracy reported without its cost row.** Symptom: a pass rate with retries allowed, a token budget in a footnote, and a winner declared. The fix is to print attempts and tokens beside every accuracy and to print the retry policy as a setting rather than an aside — in a trained system the retries are the reward's leverage, not a detail.

**Named failure mode — a baseline too weak to lose to.** Symptom: the comparison arm is a strawman the loop beats on its first update, and the gain is quoted as the method's contribution. The fix is the outline's baseline: direct prompting, single-turn tools, no retry, at the same budget; a method that cannot clear it has not earned its complexity.

### Point 4 · Reproduction spread is wider than any one number

Reported agent accuracy has been observed outside the range of {{num:ev_repro_runs}} independent reproduction runs, in both directions. Read the phrase "in both directions" as the load-bearing part. The published number was neither the centre of a distribution nor its upper edge: it fell above the best run in some cases and below the worst in others. That is possible because each run draws from a different seed, a different snapshot, and a different grading day; the spread of those draws can be larger than the gap the report is arguing about. A single number is then not a point estimate with a little noise around it — it is one draw presented as the location of the distribution.

For evaluation the remedy is the one chapter 8 built: an interval resampled over tasks, printed with its number of tasks. For RL the sources multiply, because training adds seeds of its own — initialisation, data order, environment nondeterminism — and each of them is a new axis to resample. So the report carries intervals and seeds, not single numbers: the range, the seeds it came from, the number of runs, and the environment snapshot. A score from a training run with no seed beside it cannot be reproduced even by the person who produced it.

**Named failure mode — the single number from one run.** Symptom: a table cell holds a decimal to two places, and the seed column, the run count and the snapshot are absent. The fix is to report the interval from the resampling unit the question uses, list the seeds, and state the number of runs; a number whose reproduction recipe is missing is a quotation of a run, not a measurement of a system.

### Point 5 · The boundary in this book

This book's own corpora sit below the size at which a paired test can register a realistic gap between two competent models. A paired test needs about {{num:m4_twenty_tasks}} tasks; the companion's m4 corpus has {{num:m4_s1_tasks}} and its m7 corpus {{num:paired_m7_tasks}}, and the paired test on the latter reports {{num:m7_p}}. That is why no chapter here claims a model ranking. The chapters claim corpus properties — how many tasks, how much headroom, what the interval says — and no more:

| Corpus | Tasks | What it can support |
|---|---|---|
| m4 | {{num:m4_s1_tasks}} | a description of this corpus, not a ranking: a one-way split at that size must be extreme |
| m7 | {{num:paired_m7_tasks}} | the same, with {{num:m7_p}} printed on its paired test |
| the size a realistic gap needs | {{num:m4_twenty_tasks}} | a sentence about one model being better than another |

The discipline RL evaluation needs is the same three rules, and the table above is why they are not negotiable at that size either. Hold the tasks out. Write the grader down before looking at a run, and register the version: a grader you tuned against becomes a reward you overfit, which is why the test file is written before the first attempt and pinned with the corpus. And add tasks where the variance actually sits — pooling heterogeneous benchmarks raises reliability to {{num:ev_pooling_high}} at a fixed budget, while when uncertainty is dominated by limited scaffold coverage, infinitely many similarly built tasks add at most {{num:ev_more_tasks_cap}} to a model ranking. More tasks is a right answer about one axis and a wrong answer about another; the number tells you which axis you are on.

A corpus audit and a milestone plan belong in the same breath: the corpus is repaired on a schedule, and a training loop that keeps evaluating on it carries that schedule into its numbers.

**Named failure mode — adding tasks along the axis that is not the bottleneck.** Symptom: a low reliability figure triggers "run more tasks", the corpus doubles in size from a single task family, and the figure barely moves. The fix is to name the axis the variance sits on before adding anything: if it is the number of tasks, pool heterogeneous ones; if it is scaffold coverage, more tasks of the same shape cannot buy the ranking.

### Point 6 · The counter-example: the eval set that is also the training set

Build the counter-example and change nothing except the loop. Take m7's {{num:paired_m7_tasks}} tasks, keep the same harness, the same budget and the same grader, and pay the grader's exit code as a reward. After enough updates the policy's solved count on those tasks rises. Now quote that row as a held-out result. It is the best number the benchmark ever printed, and it supports no sentence about a model: the tasks trained the policy, and the policy learned them. Nothing about the arithmetic is wrong. The unit, the grader, the interval are the same as in chapter 6's reading of the same report. What changed is who the corpus belongs to.

**Named failure mode — the eval set that is also the training set.** Symptom: the same tasks that trained the policy are quoted as held-out evidence — the eval set is the reward set, and the reward curve appears beside the score as if the two confirmed each other. The fix: hold out a set before training, re-audit it, and state what remains outside it. All three parts are load-bearing. The holdout is drawn before the first update, so no update can have seen it; it is re-audited, so a repair in the training half does not silently pass into the held-out half; and what remains outside it — other task families, other harnesses, other budgets — is named, so the sentence built on the score stops where the holdout stops. A holdout is a boundary in the data; stating what lies outside is a boundary on the claim.

A subtler version does not touch the tasks at all. Tune the grader, or tune the rubric the grader reads, against the same eval set, and the effect is the same: the grader you tuned against becomes a reward you overfit. The instrument stops measuring and starts agreeing. This is why the grader is registered before the first run in point 5, and why a grader edit is a version change that puts every earlier score behind it.

Appendix E is this book's own list of what was never measured — the rows it refused to print. Read it as the sentence after any score: what remains outside the holdout is where the next evaluation starts.

## Self-check

1. Evaluation and RL share a task distribution and a grader. What differs in the direction between them, and why does the direction not run both ways?
2. Why is an agent encoding test answers into its policy a sharper failure than training-data contamination, and what does it imply about a benchmark that holds only `{{num:ev_samples}}`?
3. Your held-out set had a grader repair last month. What does that change about a number you quoted from before the repair, and what does the fix require you to report?

## How this chapter connects

This is the last chapter, so the concept being handed off is the one the book ends on: the boundary of what was measured. Appendix E lists every number this book refused to claim; chapter 17 holds the polarity of cost that point 3 compressed into a paragraph; chapter 8 holds the interval machinery that point 4 only named; and chapter 31's other agent shapes are the populations any next benchmark must sample before an RL environment built from it can be honest.

[^ai-agents-that-matter]: Kapoor, S., Stroebl, B., Siegel, Z. S., et al. (2024). AI Agents That Matter. arXiv:2407.01502. <https://arxiv.org/abs/2407.01502>
[^benchmarks-as-software]: Buchanan, E. K., Zhou, C., & Linderman, S. W. (2026). Benchmarks as Software: Terminal-Bench and the Case for Continuous Benchmarks. arXiv:2611.08417. <https://arxiv.org/abs/2611.08417>
