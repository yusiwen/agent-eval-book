<!-- status: done -->
<!-- evidence: M/D -->
<!-- lab: labs/10-testing-and-power/lab10_mcnemar.py -->

# Chapter 10 — Hypothesis Testing: p, Exact McNemar, and Power

> **Thesis**: On a twelve-task corpus a paired test has two things to say — "these arms are indistinguishable" and "this corpus could not have said otherwise" — and only the first of them reaches the reader. The p-value is the probability of seeing disagreements this lopsided if the arms were interchangeable; power is decided by the number of tasks free to disagree, not by the number of attempts you run.
>
> **Deliverable**: the exact McNemar p-value computed by hand from the two counts b and c, the ladder of discordant counts that reaches 0.05 on twelve tasks, and the habit of printing the threshold beside every flat verdict.

## What this chapter is about

Chapter 1 handed you a report in which two arms solved ten and eleven of twelve tasks and the paired test said *indistinguishable*. Chapter 9 told you to pair the arms by task before comparing them. This chapter is the arithmetic between those two sentences: what a paired test actually computes, why its answer can only be as informative as the disagreements it was given, and the one misreading that turns its output into a claim it never made.

Two quantities carry the whole chapter. The first is the pair of counts behind every paired test — call them b and c: the tasks arm A solved and arm B did not, and the tasks arm B solved and arm A did not. The second is the threshold: how many of those disagreements must lean one way before the test will call the arms different at all. The sum, the ladder, the interval and the word "power" are all consequences of those two.

The reader leaves with something usable rather than something true-sounding. A p-value you cannot recompute from two counts is a quotation. A flat verdict without a threshold printed beside it is a sentence about the corpus that will be read as a sentence about the models. Both habits are cheap to acquire and both are what this chapter installs.

- [ ] What a p-value answers
- [ ] The binomial tail by hand
- [ ] Two tests on one pair
- [ ] Power is decided by the units that can disagree
- [ ] How to read "indistinguishable"
- [ ] The counter-example: p = 0.031 is not a 3% chance the models are equal

### Point 1 · What a p-value answers

State the hypothesis the test is built on, precisely, because every misreading of a p-value starts with a fuzzy version of it. In a paired comparison the null hypothesis is that the two arms are interchangeable on this corpus: wherever they disagree, which arm happened to pass is luck. It is *not* the hypothesis that two models are identical in the abstract, and it says nothing about tasks not in the corpus. Under that hypothesis, the discordant tasks are a run of fair coin flips, and the p-value is the probability that a coin would land at least as lopsided as the data did — counting both directions, because one task solved by arm A alone is exactly as surprising as the same task solved by arm B alone.

So the p-value answers one question: *if there were no difference, how often would disagreements look this lopsided?* Two things follow, and both get dropped in practice. p says nothing about the size of the difference: a test can be very sure a tiny gap is real, and a large p can sit on top of a gap the corpus could not resolve. And p is a statement about the data, not a probability assigned to the hypothesis: a p of 0.031 does not mean there is a 3% chance the arms are interchangeable, it means an interchangeable world would produce disagreements this lopsided 3% of the time.

| Question you are asking | Number that answers it | What the number measures | What it cannot tell you |
|---|---|---|---|
| Can this corpus tell the arms apart? | exact McNemar p | how often an interchangeable pair would disagree this lopsidedly | how big the gap is |
| How big is the gap? | pass-rate difference with a 95% interval over tasks | the point estimate and the range it stays compatible with | whether the corpus could have resolved it |
| Could this corpus have said something else? | discordant count against the threshold | power | whether the two models are equal |

Three rows, three numbers. Chapter 8 built the middle row and chapter 9 told you why pairing is what makes the first row possible. This chapter does the first and the third, and keeps the three apart on purpose: a report that prints only a p invites its reader to fill in the other two rows from wishful thinking.

**Named failure mode — quoting p as the verdict.** Symptom: a table cell reads "p < 0.05, so this configuration is better", with no difference and no interval in the same paragraph. The fix is to write all three numbers from the table above and to state the direction in words — which arm solved the tasks it solved alone, and how many of them there were.

### Point 2 · The binomial tail by hand

With b and c in hand, exact McNemar's two-sided p-value is a single sum. There are b + c disagreements; under the null each one goes to arm A or arm B with probability one half, so the number leaning toward A is binomial with b + c trials. Sum the outcomes at least as lopsided as the observed one and double for the mirror direction:

p = 2 * sum_{i=0}^{min(b,c)} C(b+c, i) / 2^(b+c)

Read it from the inside out. b + c is the number of coin flips. The sum over i ≤ min(b, c) is the tail in the direction that lost: every split at least that lopsided. The factor of two mirrors the tail, because the direction was not chosen before the run. The doubling can run past one — with two discordant tasks each way the doubled tail is 2 × (1 + 4 + 6)/16 and has to be capped at 1 — which is worth knowing before you are surprised by a p of 1.000.

Now the special case that the corpus arithmetic lives on. When every discordant task leans the same way, c = 0 and min(b, c) = 0, so the tail holds exactly one term:

    2 * C(3, 0) / 2^3 = 2 * 1 / 8 = 0.250

Three discordant tasks, all one way, and the exact p is a quarter. Generalise by replacing 3 with k: p = 2 * C(k, 0) / 2^k = 2^(1 − k). That one line is the whole ladder.

| Discordant, all one way | Exact McNemar p |
|---|---|
| 3 of 12 | {{num:mcnemar_p3}} |
| 4 of 12 | {{num:mcnemar_p4}} |
| 5 of 12 | {{num:mcnemar_p5}} |
| 6 of 12 | {{num:mcnemar_p6}} |

{{figure:6}}

At twelve tasks the first rung under 0.05 is {{num:mcnemar_min_discordant}} disagreements: six of twelve, all one way. Figure 6 draws that ladder: four rungs, with p = 0.05 the line only the last one clears. Pause on what that demand means. Half the corpus would have to be solved by exactly one arm, which is not two close models but a different product. The test is McNemar's (1947)[^mcnemar1947], evaluated exactly rather than through the chi-square approximation: the approximation is least trustworthy at the small counts where a twelve-task corpus lives. The ladder, printed:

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

Two things follow from that ladder and both return later. The threshold is a property of the test, not of the reward: it does not improve because the experiment was expensive. And because p is a function of b and c alone, the corpus size enters only by making more disagreements possible — a point that power rests on.

### Point 3 · Two tests on one pair

A p-value on its own is half a result, and the paired reports in the companion print the other half beside it: a 95% interval on the pass-rate difference, bootstrapped over tasks rather than over attempts, because repetitions of one task are correlated and resampling them would report an interval narrower than the data supports. The two numbers are not redundant. The interval says what size gap the data is compatible with; the p says whether the corpus can tell any gap from none.

Take the m4 pair first: the twelve-task corpus from chapter 1, `flash` against `local`. It prints p = {{num:m4_paired_p}}, a pass-rate difference of {{num:m4_paired_diff}} with a 95% interval of {{num:m4_paired_interval}}. The interval straddles zero, and the p is as large as a p can get.

The split behind that p is worth feeding through the sum by hand: one discordant task solved by one arm alone and two solved by the other, so b = 1 and c = 2. The tail holds i = 0 and i = 1, giving 2 × (C(3, 0) + C(3, 1)) / 2^3 = 2 × 4/8, and the doubling runs past one, so the value is capped at 1:

```bash
python3 -m booklab.mcnemar_table --b 1 --c 2
```

```
b = 1, c = 2 -> p = 1.000
```

A p of 1.000 is what the cap prints: the doubled tail runs past one, as it does for a three-task split of one to two, or for two each way — that is a test with nothing to say, not a verdict of equality, and the interval is where the magnitude went.

The cross-vendor pair is more instructive because it is not the degenerate case. Its report, `reports/m7-2026-11-24/paired.md`, pairs `flash` against `glm` by task, reports {{num:m7_p}} on {{num:m7_discordant}} discordant task(s) — and then, unprompted, adds the sentence this chapter is about: exact McNemar needs {{num:m7_needed}} before an all-one-way split reaches p < 0.05. Its interval on the difference is {{num:m7_diff_interval}}.

| Pair | What the paired tests print |
|---|---|
| m4: `flash` vs `local`, twelve tasks | p = {{num:m4_paired_p}} · difference {{num:m4_paired_diff}} · interval {{num:m4_paired_interval}} · exact McNemar p = {{num:mcnemar_b1c2}} at b = 1, c = 2 |
| m7: `flash` vs `glm`, cross-vendor | {{num:m7_p}} · {{num:m7_discordant}} discordant · interval {{num:m7_diff_interval}} · needs {{num:m7_needed}} |

Read the second row's interval carefully before reading its p. An interval whose lower edge sits on zero is not a promise of a win: it says the data is compatible with no difference and with a large one, and that the corpus was asked a question it could barely answer.

### Point 4 · Power is decided by the units that can disagree

Power is the probability that the test rejects the null when there is something to reject. Point 2 says where power comes from. The p-value depends on b and c — on how many tasks disagree and how lopsidedly — and on nothing else; not the corpus size, not the number of repetitions. A corpus in which both arms solve everything disagreement-free can only print a p of 1.000, whether it holds twelve tasks or twelve hundred. Size helps exclusively by making disagreements possible.

That is why the threshold is a statement about the corpus rather than about the models. At twelve tasks, {{num:mcnemar_min_discordant}} disagreements all one way is half the corpus flipping to a single arm. The companion's own arithmetic puts a realistic gap between two competent models at about {{num:m4_twenty_tasks}} tasks, because competent models disagree on roughly a third of tasks and that fraction has to land six times before the test moves at all.

| Corpus | Degenerate split needed for p < 0.05 | Share of the corpus that would have to flip |
|---|---|---|
| twelve tasks | {{num:mcnemar_min_discordant}} discordant, all one way | half the tasks |
| {{num:m4_twenty_tasks}} tasks | {{num:mcnemar_min_discordant}} discordant, all one way | just under a third |

The threshold does not fall as the corpus grows; only its share does. Which is the whole argument for a bigger corpus: not a smaller threshold, but more chances to clear the same one.

Repetitions are where readers try to buy power cheaply, and they cannot. McNemar's unit is the task, so raising `reps` from two to four makes each task's verdict sharper — a task passing three times out of four reads differently from one passing once in two — and adds no discordant task that was not already there. Repetitions reduce the noise around a task's verdict; they do not create tasks that can disagree. That is why {{num:m4_twenty_tasks}} counts tasks and not attempts.

The companion keeps this honest by printing the threshold itself: its paired module carries {{num:min_discordant_code}}, and the m7 report restates it next to the verdict. The chapter's lab, `labs/10-testing-and-power/lab10_mcnemar.py`, holds the same values — the 3, 4, 5 and 6-of-twelve ladder and the split at b = 1, c = 2 — and exits non-zero if any step is off.

### Point 5 · How to read "indistinguishable"

The verdict is about the test, not about the arms. Read it as: on this corpus, with this many disagreements, the paired test could not tell these arms apart. Then ask immediately whether it could have, and answer with the discordant count against the threshold. Every flat table in this book is one of three things — the arms really are the same, the corpus is too small to see the difference, or the corpus is saturated so nothing can disagree — and chapter 27 separates the three in detail. The threshold is what separates the first from the second; the baseline arithmetic of chapter 1 separates the third.

A flat verdict that does not print its threshold leaves the reader guessing which of the three they are holding, and the reader guesses "the models are equal". The m7 report shows the shape to copy, because it prints the answer itself: {{num:m7_discordant}} discordant, {{num:m7_needed}} needed, so the flat verdict is a statement about the corpus and not about a tie. The m4 report beside it shows the shape to fix: `reports/m4-2026-11-21/paired.md` says *Indistinguishable* with a p of 1.000 and never prints the six that would have been needed.

**Named failure mode — a flat verdict without its threshold.** Symptom: one sentence says "no significant difference" and the next says "so the two models are equivalent", with no discordant count anywhere in the paragraph. The fix is to print the threshold beside the verdict — {{num:min_discordant_code}} is the companion's own form of that line — and to print the interval as well. The width of the interval is the corpus stating how little it knows; an interval from the worst to the best plausible rate is not a defect in the tool.

Notice also what the flat verdict licenses numerically. With the threshold printed, a reader can see that one more disagreement could not have moved the answer, and that the study as designed had a ceiling under 0.05 it could not reach. That sentence, not "indistinguishable", is the finding.

### Point 6 · The counter-example: p = 0.031 is not a 3% chance the models are equal

Here is the misreading in the words it tends to arrive in: "p = 0.031 means there is a 3% chance the two models are equal". It is wrong twice, and a counter-example shows both errors at once.

Start from the top rung of the ladder: six discordant tasks, all leaning one way, p = {{num:mcnemar_p6}}. Now change one thing — leave the disagreeing split at six to zero and let the corpus grow to a thousand tasks. The p-value is unchanged, because the sum in point 2 uses b + c and nothing else. The claim, though, has changed completely: on twelve tasks half the corpus flips to one arm; on a thousand tasks it is six tasks in a thousand. Same p, two settings a reader would describe as wholly different sized effects. So p cannot be the probability that the arms are equal, and it cannot be the size of the difference; it is a property of the disagreements only.

The counter-example cuts both ways and that is why the companion prints more than one number. A tiny p on a large corpus can coexist with a negligible gap, hundreds of disagreements being enough to make the test certain of very little. A large p on a small corpus can sit on a gap the corpus could not resolve. Neither reading is available from the p alone.

**Named failure mode — mistaking p for the probability the hypothesis is true.** Symptom: a report says "p = 0.031, so there is a 3% chance the models are the same", or the mirror form "p = 0.25, so there is a 25% chance they are equivalent". The giveaway is a p-value attached to the models instead of to the data. The fix is to rewrite the sentence with the coin in it — if the arms were interchangeable, disagreements would be this lopsided {{num:mcnemar_p6}} of the time — and then state the difference with its interval. The hypothesis was never given a probability by the test; only the data was.

Put the two habits side by side and the chapter's takeaway is short. A p-value is worth exactly what the discordant count behind it is worth, and a flat table is worth exactly what its threshold allows it to say. Ask for the count, recompute the p from it, and print the threshold next to the verdict.

## Self-check

1. With b = 2 and c = 0, what is the exact two-sided p? And with b = 2, c = 2?
2. A twelve-task pair comes back flat with two discordant tasks. What is the threshold, and what are you allowed to conclude?
3. Why does raising the repetitions from two to four leave the power of the paired test where it was?

## How this chapter connects

Chapter 21 makes you write down the claim before the run — the comparison, the threshold and the difference you would accept — so that a flat verdict cannot be reinterpreted after the fact. Chapter 23 turns this ladder into the companion's own corpus arithmetic, and chapter 24 shows why repetitions refine a task's verdict without adding a single unit of evidence. Chapter 27 separates the three kinds of flat that this chapter's threshold can only partly tell apart.

[^mcnemar1947]: McNemar, Q. (1947). Note on the sampling error of the difference between correlated proportions or percentages. Psychometrika, 12(2), 153-157. <https://doi.org/10.1007/BF02295996>

