<!-- status: review -->
<!-- evidence: M/D -->
<!-- lab: labs/24-tasks-not-repetitions/lab24_resample.py -->

# Chapter 24 — Repetitions Do Not Buy Power

> **Thesis**: A paired test counts tasks, not attempts, so raising `reps` from two to four sharpens each task's verdict and adds no unit of evidence — twelve tasks at four repetitions are still twelve units — while the two real levers are different: more resamples compute the same interval more reliably without adding a row, and only more tasks with headroom can add a discordant pair for the test to read.
>
> **Deliverable**: one command that prints the interval's width at three resample counts and the same paired table counted in two different units, the sentence the companion's plan uses to refuse a repetition budget, and a three-way split of what raising resamples, repetitions and tasks each actually buys.

## What this chapter is about

You have just read a flat result: twelve tasks, two repetitions each, two arms, and a paired test that prints its p beside a verdict of indistinguishable. Somebody at the table offers the cheap fix — run it again with four repetitions per task. Four draws per task is more data than two, the corpus is already built, and the run costs only twice as much.

This chapter is the demonstration behind a sentence chapter 1 closed on and chapter 10 repeated: repetitions do not buy evidence. It earns a chapter because the intuition on the other side is reasonable, and because the first fix people reach for when they are told "more repetitions" is usually a second wrong unit. Repetitions, resamples and tasks are three quantities a plan names in one breath; this chapter puts a number on what each of them moves and what it leaves where it was.

Two committed corpora carry the arithmetic: the two-arm report from chapter 1 (twelve tasks, two repetitions each, `flash` against `local`) and the cross-vendor pair from chapter 10 (sixteen tasks, one repetition each, `flash` against `glm`). Both are already decided; the chapter reads them back.

- [ ] The unit of evidence is the task
- [ ] More resamples sharpen the interval, not the evidence
- [ ] What repetitions do buy
- [ ] The wrong unit, demonstrated
- [ ] One repetition was never the defect
- [ ] Buying repetitions to buy power

### Point 1 · The unit of evidence is the task

A paired comparison is a table with one row per task, each row one of four outcomes: both arms solved it, neither did, only the first did, only the second did. The test reads the last two columns and nothing else; call their counts b and c. Those are the discordant tasks, and exact McNemar runs on them.

Now count what went into a row. A task at two repetitions is solved when a strict majority of its repetitions passed, which on two draws means both — chapter 16 defines the three rates this way — so its repetitions were folded into one entry before the test saw the table. Twelve tasks at two repetitions are twenty-four attempts and twelve rows, and the test reads twelve. The agreement rate folds the same way. Only the pass rate counts attempts, and the pass rate is the rate the paired test never reads.

| The question | Unit that answers it | On the two-arm report | What `reps` = 4 changes |
|---|---|---|---|
| Can the arms be told apart? | task | 12 units, 24 attempts folded in | nothing: still 12 units |
| How often did an attempt pass? | attempt | 24 per arm | 48 per arm, a different denominator |
| Did an arm behave the same way twice? | task | 12 tasks | the fold is over four draws, not two |

The row count is fixed by the task list before a single repetition runs. No number of repetitions turns one entry into two, and the evidence is counted in entries. Repetitions change how confident a row's entry is, never how many rows there are.

Chapter 23 spent its arithmetic inside this shape: power was a count of discordant tasks, and a bigger answer meant more tasks with headroom. Nothing converts attempts into discordant tasks, because a disagreement is something two arms do about a task, and a task is one row however many times you run it.

**Named failure mode — attempts named as the sample size.** Symptom: a methods paragraph says `n = 48` for a twelve-task corpus at four repetitions, and a later reader recomputes a p-value from that number and gets something smaller than the report. Fix: write the sample as the unit the test reads, with the repetitions beside it — twelve tasks, four repetitions, forty-eight attempts — and let the number next to the p-value be the twelve.

### Point 2 · More resamples sharpen the interval, not the evidence

Chapter 8 built the percentile bootstrap and left one free number in it: how many draws. The procedure resamples tasks — twelve tasks drawn with replacement, every repetition travelling with its task — computes the pass rate on the copy, and repeats. The resample count is the only setting in that loop, so a reader is entitled to ask whether the printed interval is an artifact of it.

Here is the chapter's command, asking that question three times on the same rows with the seed fixed:

```bash
python3 -m booklab.resample
```

```
200 resamples: [83.3%, 100.0%] width 0.167
2000 resamples: [79.2%, 100.0%] width 0.208
10000 resamples: [79.2%, 100.0%] width 0.208
max width drift across resample counts: 0.042
paired by task (m4): b=1 c=2 -> exact McNemar p = 1.000
reps doubled, attempts counted as units: b=2 c=4 -> p = 0.688
```

The interval at two hundred resamples has width {{num:res_w200}}; at two thousand, {{num:res_w2000}}; at ten thousand the same. The largest distance between any two of the three is {{num:res_drift}}.

The rate under this interval is the pass rate ({{num:six_flash_pass}} of attempts), clustered by task; the report's interval, {{num:m4_flash_interval}}, is the solved rate's — chapter 16's two rates again, and the wider interval is the narrower unit.

Two readings are needed. The narrower width at two hundred is not a better interval — it is the same interval seen through a noisier computation, and the drift is the size of that noise; a reader who stops at the first line and reports the narrowest range has reported noise. Second, by two thousand the printed range has stopped moving. What grew is the accuracy of the numerical answer, the thing chapter 8 insisted be reported with its resample count and seed. What did not grow is any statement about the arms: the same point, the same story, and the same twelve tasks behind the interval at all three counts.

More resamples is a legitimate way to compute the same interval more reliably, and it is not a way to buy evidence: the interval is pinned by how many tasks the corpus holds, and drawing from twelve tasks a thousand times describes twelve tasks very precisely.

**Named failure mode — resample count quoted as precision about the models.** Symptom: a revision note says the interval was "tightened by raising resamples" while the printed width ends up within hundredths of where it was, or a small count happens to print a narrow range that a rerun does not reproduce. Fix: report width, unit, seed and resample count together, and treat a request for a narrower interval as a request for more tasks.

### Point 3 · What repetitions do buy

The honest accounting has a positive half. Repetitions buy a better entry per row. A task that passed once in two is a split task, and the corpus cannot say whether the arm solves it; at four repetitions the same task can come back three of four or four of four, and its verdict is then one the row can carry with less doubt. That is what sharpening means: the fold from draws to one entry has more draws in it, so an entry near the threshold is decided by more evidence than one lucky run. Repetitions also buy a stability reading — the agreement rate, how often an arm's draws on a task land the same way — which a one-draw design cannot report at all, because a single draw agrees with itself.

None of it adds a unit. The row count stays twelve, and a row decided by four draws is still one row. The companion states the trade in one sentence, in the plan for the run that produced the two-arm report — `PLAN.md`, in the section on why the model axis cannot be measured on this corpus: "`reps=4` sharpens each task's verdict without adding a single unit of evidence." That is the PLAN sentence this chapter is named for, and its verbs are the argument: sharpens the verdict, adds no unit. The next sentence names the lever that could — more module-level tasks with genuine headroom. The plan does not say repetitions are useless; it says they are not evidence, and spends its money accordingly.

**Named failure mode — repetitions reported as a replication.** Symptom: a write-up says the result "was replicated with four repetitions" on the same twelve tasks, and presents the second table as independent confirmation of the first. Fix: call it the same task's verdict recomputed from more draws, and keep the word replication for a design that brings new tasks.

### Point 4 · The wrong unit, demonstrated

The report's paired block, computed by task, prints p = {{num:m4_paired_p}} on a difference of {{num:m4_paired_diff}} with a 95% interval of {{num:m4_paired_interval}}. The task-level line of the command from point 2 prints the same table independently and lands on p = {{num:res_p}}. Two programs, one answer, because both folded each task's two attempts into one entry first.

Now forget the fold. Suppose the proposal is carried out — four repetitions per task, twice the attempts — and the analysis counts each attempt as its own unit. Every disagreeing task then contributes two rows in the same direction, so b and c double, from one task and two tasks to two and four. The command's last line prints that table: p = {{num:res_wrong_p}}. No task changed sides; only the unit did.

| Unit the table is built in | b | c | Discordant | Exact McNemar p |
|---|---|---|---|---|
| task, two repetitions folded in (correct) | 1 | 2 | 3 | {{num:m4_paired_p}} |
| attempt, repetitions doubled | 2 | 4 | 6 | {{num:res_wrong_p}} |

Why the second table is wrong is worth more than "it is the wrong unit". Exact McNemar's null says each discordant task is a fair coin: under the hypothesis that the arms are interchangeable, which arm solved the task is luck. Six rows of (2, 4) says six coins were flipped, and six coins landing four to two is a more surprising sight than three coins landing two to one. But only three coins were flipped: two of the six rows are the same task counted twice with the same outcome, perfectly correlated, and the test has no way to know. It reads them as independent evidence because that is what a table of six rows looks like.

That is also why the error survives review: the answer looks more informative, in the direction the reader is already hoping for, on a table whose arms and task list are identical. The only visible trace is that n moved from tasks to attempts.

**Named failure mode — the unit swap that flatters the result.** Symptom: two reports on the same corpus print p = {{num:m4_paired_p}} and then p = {{num:res_wrong_p}}, with identical arms and task lists, and the later one lists n in attempts. Fix: fold every task's repetitions into one verdict before building the table, print n in tasks, and print b and c beside p so a doubled b is visible to the reader who never runs the code.

### Point 5 · One repetition was never the defect

The tempting reading of the cross-vendor result is that it was flat because it was under-repeated: sixteen tasks, one draw each. The report refutes that in its own text. It pairs `flash` against `glm` by task, prints {{num:m7_p}} on {{num:m7_discordant}} discordant tasks and an interval of {{num:m7_diff_interval}} on the difference, then adds, unprompted, that exact McNemar needs {{num:m7_needed}} before an all-one-way split reaches p below 0.05. That paragraph came from a run with one draw per task, and it is a paragraph about the corpus.

The threshold is printed twice over. The companion's paired module holds it as a constant, `{{num:min_discordant_code}}`, and the report repeats it in words beside the verdict. It is the same rung as the {{num:mcnemar_min_discordant}}-of-twelve threshold from chapter 10, and the reason is worth stating: for an all-one-way split the exact two-sided p is 2 to the power 1 − k with k the discordant count, and the corpus size does not appear in that formula. {{num:mcnemar_min_discordant}} discordant tasks reach p below 0.05 whether the corpus holds twelve tasks or sixteen or a hundred. A larger corpus buys more chances of seeing that many, not a lower threshold.

Put those two numbers on the sixteen-task corpus and the shortage is legible: {{num:m7_discordant}} discordant against a threshold of {{num:m7_needed}}, a deficit measured in discordant tasks. The ceiling of this corpus is sixteen rows; four draws would decide an entry more sharply — a task both arms passed twice might split at four tries — but a sharper entry is not a seventeenth row, and six of sixteen is a demand for rows. The problem was sixteen tasks, not one repetition, and the plan says so in the sentence that follows the one quoted in point 3.

**Named failure mode — repetitions blamed for a corpus that is too small.** Symptom: a flat report is followed by a plan that raises `reps` from one to four, and no line in the plan computes how many discordant tasks the corpus could hold. Fix: compute the discordant count against the threshold before scheduling anything — chapter 23 has the arithmetic — and if the shortage is a number of tasks, the next run needs tasks with headroom rather than repetitions.

### Point 6 · Buying repetitions to buy power

The counter-example is the proposal the companion's plan refuses by name: raise reps to four and run again, so the result can reach significance. The plan's sentence — `reps=4` sharpens each task's verdict without adding a single unit of evidence — is the refusal, and Point 4 shows the p-value a unit swap would print instead. It is the appeal of a plan that has understood the table is too flat and has assumed repetitions add to the table rather than to the entries in it. Points 1 and 4 are the proof that it cannot work: twelve rows stay twelve rows, and doubling the reps and counting attempts to make the table look bigger builds the (2, 4) table that prints {{num:res_wrong_p}} instead of {{num:m4_paired_p}} — a p-value produced by the unit, not by the models.

The companion's plan is a counter-example on both sides of the line. It contains the sentence about `reps=4` sharpening verdicts without adding a unit, and it also contains the paragraph that refuses the repetition budget: what would change the answer is more module-level tasks with genuine headroom, not more repetitions. Four repetitions cost double the attempts and bought nothing the test reads, so the plan's next step was a corpus item — M6, corpus headroom — and not a repetition budget.

| What you want | What to raise | What it leaves where it was |
|---|---|---|
| An interval whose printed width you can trust | the resample count, with the seed fixed | the width the 12 tasks can support |
| A verdict that can move at all | tasks with headroom | the existing corpus and its arm pair |
| A sharper verdict for one task | repetitions | the unit count: still 12 |

The table is the tool for reading a proposal: ask which row it buys. A plan that raises reps is buying the third row and defending it in the language of the second, at the price of a second arm run; the same money buys tasks with headroom, the only line that moves the p-value.

**Named failure mode — more repetitions as more evidence.** Symptom: a plan says raise reps to four to reach significance; the re-run comes back with the same task list, the same verdict and a wider bill, and the plan calls the re-run a second result. Fix: raise resamples when the numerical interval is what bothers you, and add tasks with headroom when the verdict is what bothers you — the test reads tasks, and that is the currency it is paid in.

What this chapter does not prove: that repetitions are useless. They sharpen a row's verdict and they are the only source of an agreement rate; what they cannot do is add a unit, which is why the shortage in Point 5 is counted in tasks. Nor does it prove any rate of disagreement — that is chapter 23's q.

## Self-check

1. A colleague proposes four repetitions per task on the twelve-task corpus to make the paired test decisive. Which number stays fixed, which could change, and why does neither make the test decisive?
2. The interval printed at two hundred resamples is narrower than the one at two thousand. Why is the narrower one not the better result, and what would change it for the better?
3. On the sixteen-task cross-vendor report there are {{num:m7_discordant}} discordant tasks and the threshold printed beside the verdict is {{num:m7_needed}}. State the shortage in the unit a fix would have to be bought in, and name the report sentence that shows why repetitions will not pay for it.

## How this chapter connects

Chapter 25 reads a whole project back from its own milestone plan, one claim at a time, and the sentence that proposed buying power with repetitions is one of the claims it hands you to audit. What this chapter hands off is the unit check: before a claim about a run is accepted, ask what one unit of its evidence was, how many there were, and whether the number on the page is that count or a larger one.