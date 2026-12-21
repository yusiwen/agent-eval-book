<!-- status: done -->
<!-- evidence: M -->
<!-- lab: labs/23-the-corpus-arithmetic/lab23_power.py -->

# Chapter 23 — The Corpus Arithmetic: Why Twenty Tasks

> **Thesis**: The twenty tasks this book's precondition asks for are a division, not a taste: exact McNemar needs {{num:pow_threshold}} discordant tasks all leaning one way, a corpus of n tasks at a discordance rate q expects n · q of them, so a 30% rate needs {{num:pow_n_q30}} tasks while a 10% rate needs {{num:pow_n_q10}} — and the twelve-task corpus could expect {{num:pow_expected_12}} at the rate its own plan quotes, which is why it returned p = {{num:m4_paired_p}} and could not have returned anything else.
>
> **Deliverable**: the ladder from a discordant count to a p-value, the division that turns a discordance rate into a task count, and the ledger that says how many tasks must be written to net the headroom that count needs.

## What this chapter is about

Chapter 10 left you a sentence you can check but cannot yet use: at twelve tasks, {{num:pow_threshold}} discordant tasks all leaning one way is what the paired test needs before it will call two arms different. Chapter 6 left you a report whose p-value that sentence predicted. This chapter is the arithmetic between them — given a difference you would like to see and a corpus whose arms will disagree on some fraction of its tasks, how many tasks does the test need, and how many tasks do you have to write to get them.

The whole calculation is one multiplication and one division. Expected discordant tasks is corpus size times discordance rate, n · q; the test needs {{num:pow_threshold}} of them; so the corpus you need is that threshold divided by the rate, rounded up. Run it at the rates a corpus actually shows and the answers are {{num:pow_n_q10}}, {{num:pow_n_q20}}, {{num:pow_n_q30}} and {{num:pow_n_q50}} tasks. The precondition printed at the top of the companion's plan — a model-axis run needs at least {{num:m4_twenty_tasks}} tasks — is that division read at one of those rates. Nothing about it is a preference.

Then comes arithmetic of a harder kind, because a task you have written is not a task that can disagree. Headroom has appeared in roughly {{num:plan_headroom_rate}} of the tasks the companion has written, so netting {{num:m4_twenty_tasks}} headroom tasks means writing about {{num:pow_authored}} — and the two tasks that were written to be hard produced none of it.

- [ ] The ladder on a small corpus
- [ ] Expected discordance is a product
- [ ] What the twelve-task corpus could expect
- [ ] Headroom does not scale with authoring
- [ ] The lab: the division, printed
- [ ] The counter-example: a small corpus reporting a tie

### Point 1 · The ladder on a small corpus

When every discordant task leans the same way, exact McNemar's two-sided p-value is 2 to the power 1 − k. Chapter 10 derived that line by hand; here is what it says about a corpus the size of the one this book keeps meeting. Four rungs are enough to read the shape:

| Discordant, all one way | Exact McNemar p |
|---|---|
| 3 of 12 | {{num:mcnemar_p3}} |
| 4 of 12 | {{num:mcnemar_p4}} |
| 5 of 12 | {{num:mcnemar_p5}} |
| 6 of 12 | {{num:mcnemar_p6}} |

The threshold is a property of the test and not of the corpus: the first rung under 0.05 is k = {{num:pow_threshold}} discordant tasks — this book's table prints it as `min discordant for p < 0.05 at n=12: {{num:mcnemar_min_discordant}}` — and it is {{num:pow_threshold}} whether the corpus holds twelve tasks or twelve hundred. What the corpus size changes is the share. At twelve tasks, {{num:pow_threshold}} disagreements all one way means half the corpus solved by exactly one arm and lost by the other, with every remaining task a tie. That is not the shape of a subtle model difference; that is another product, or a corpus whose tasks were written for two different agents. The same {{num:pow_threshold}} disagreements out of {{num:pow_n_q30}} tasks is three tenths of the corpus.

So the sentence "twelve tasks need a six-to-zero split" has two halves, and the second is the one that bites. The threshold is arithmetic about the test; the share is arithmetic about your corpus; only the share is something you can move. And half the corpus flipping is not a large effect to aim at — it is an effect so large you would already know the answer without a test.

**Named failure mode — targeting the threshold as if it were an effect size.** Symptom: a plan says "we expect a gap on six of the twelve tasks" and calls that a realistic difference between competent models. The fix is to turn the threshold into a share of the corpus and to compare that share with a discordance rate you have measured or are willing to claim — which is the next point.

### Point 2 · Expected discordance is a product

Discordant tasks do not appear because a test needs them; they appear because two arms disagree, at whatever rate they disagree. Call that rate q. A corpus of n tasks is then expected to produce n · q discordant tasks; the smallest corpus that can be expected to clear the ladder is therefore the threshold divided by the rate, rounded up. Read that division at four rates and you get four answers — the ladder of point 1 read the other way round:

| Discordance rate q | Smallest corpus expected to reach the threshold | What that corpus looks like |
|---|---|---|
| 10% | {{num:pow_n_q10}} tasks | arms that mostly agree; a wide benchmark |
| 20% | {{num:pow_n_q20}} tasks | a moderate gap between two competent models |
| 30% | {{num:pow_n_q30}} tasks | the rate the companion quotes: about {{num:m4_twenty_tasks}} tasks |
| 50% | {{num:pow_n_q50}} tasks | the corpus on your desk, which only works at this rate |

{{figure:14}}

Figure 14 sets the division at four rates above the exact McNemar ladder. Start at the bottom row and work up. At a discordance rate of one half, {{num:pow_n_q50}} tasks is the threshold exactly — twelve tasks, the size of the corpus in chapter 1 — and it is the threshold only in a world where half the corpus disagrees. The arithmetic and the ladder therefore agree from opposite directions: twelve tasks is big enough precisely when the effect is big enough not to need a test. Move up one row and the same threshold needs {{num:pow_n_q30}} tasks; one more and it needs {{num:pow_n_q20}}, then {{num:pow_n_q10}}. The threshold never moves; only the corpus that can feed it does.

That third row is where the companion's precondition sits. The plan writes it in words — "a realistic difference needs about {{num:m4_twenty_tasks}} tasks" — and the word "about" is doing honest work: the number is the division read at a rate between a fifth and a half. Change the rate you are willing to claim and the precondition changes with it, which is what a precondition should do. A reader who disagrees with twenty can settle the disagreement by naming a different q, and the argument becomes checkable.

**Named failure mode — negotiating the precondition.** Symptom: "twenty is a rule of thumb, our axis is different, twelve will do." The fix is to write down the rate the claim requires. Twelve tasks can clear the threshold only if about half of them disagree; if that is what you believe about your pair, say so and check it against a run you already have. If you cannot defend that rate, you cannot defend the corpus.

### Point 3 · What the twelve-task corpus could expect

Both of the companion's paired reports can be checked against this arithmetic now. In the m4 report the two arms disagreed on three of twelve tasks — one solved by one arm alone, two by the other — and the paired test returned p = {{num:m4_paired_p}}. In the m7 report the arms disagreed on three of sixteen tasks, all three leaning the same way, and the test returned {{num:m7_p}}. Same count, different p: three disagreements split one way and two the other is the even split, which caps at the largest p a test can print, while three leaning the same way is the {{num:mcnemar_p3}} rung. Both sit under the threshold, and in both the count that decided the verdict was three.

What the arithmetic adds is that the shortfall was computable before either run. Apply the rate the companion itself quotes, 30%, to the corpus it ran: twelve tasks at that rate expect {{num:pow_expected_12}} discordant tasks. Against a threshold of {{num:pow_threshold}}, that is a little over half of what the test requires — and the expected count is the best case, because a corpus whose arms agree more than that lands further below. The realized counts of three in each report are what the expectation predicts, not a disappointment that arrived by surprise.

Chapter 6 put the same point in terms of headroom — one arm's headroom caps how many tasks can disagree at all — and this is that statement with a rate attached: headroom bounds the count from above, and n · q predicts where the count lands.

**Named failure mode — the arithmetic after the run.** Symptom: after a flat verdict, a paragraph explains that the corpus "only contained three discordant tasks", offered as the reason the result was flat. The explanation is true and late: the same count was expectable before the run from a rate already written in the plan. The fix is to compute n · q and place it beside the corpus's task count and the threshold before authoring, so the sentence written afterwards was written in advance.

### Point 4 · Headroom does not scale with authoring

The obvious remedy for a corpus that needs {{num:pow_n_q30}} tasks instead of twelve is to write eight more. The companion tried the cheapest version of that remedy: two tasks written deliberately to the shape of the corpus's one discriminating task — a complete specification, a stub, tests with punishing boundary cases — verified red on the stub and green on the reference before anything ran. Measured against the reference model, one went one of two repetitions and the other went two of two. Zero headroom. They cost about ten times the tokens and several times the steps of a tier-1 task, and bought the corpus nothing a test can use.

Then the ledger. The companion's plan records a corpus of {{num:plan_tasks_written}} tasks, of which {{num:plan_headroom_two}} had headroom — tasks the reference arm failed at least once, for a real difficulty or for an accident. The plan writes the rate itself: headroom appeared in roughly {{num:plan_headroom_rate}} of written tasks. Two rows make the consequence plain:

| Written | Headroom tasks | Share |
|---|---|---|
| {{num:plan_tasks_written}} | {{num:plan_headroom_two}} | {{num:plan_headroom_rate}} |
| {{num:pow_authored}} | about {{num:m4_twenty_tasks}} | {{num:pow_headroom_rate}} |

Read the second row as the price of the first row's rate: hold the observed rate and the authoring is a quarter's work, not an afternoon's. And "add twenty tasks" is not a plan anyone can execute until it says which twenty, because difficulty as designed and difficulty as measured are different quantities and only the second can be counted.

**Named failure mode — counting a task as headroom because it was designed to be hard.** Symptom: a plan lists new hard tasks as the remedy, the tasks are added, and the headroom count does not move. The fix is a rule of entry: a task joins the headroom column only after an arm has failed it, and a task that costs ten times a tier-1 task and is solved twice was expensive, not hard.

### Point 5 · The lab: the division, printed

The chapter's arithmetic is a program in this book's lab module, and the program prints the ladder, the division at four rates, the headroom ledger and the last line in that order. Run it before you author rather than after you are disappointed:

```bash
python3 -m booklab.power
```

```
exact two-sided McNemar, all one way: p = 2^(1-k) < 0.05 first at k = 6
expected discordant = n * q; smallest n with n*q >= 6:
  q=0.10 -> 60 tasks
  q=0.20 -> 30 tasks
  q=0.30 -> 20 tasks
  q=0.50 -> 12 tasks
headroom at 10% of written tasks: 20 headroom tasks need 200 written
12 tasks at q=0.30 -> 3.6 discordant expected
```

Read four things. The first line sets the threshold at k = {{num:pow_threshold}} without mentioning a corpus, which is the whole of point 1. The middle four lines are the division at four rates, and the smallest of them is {{num:pow_n_q50}} — the corpus already in your hands, big enough only at a rate no pair of competent models shows. The line after the division is the one people forget to run: the same multiplication applied to headroom, where {{num:pow_authored}} written tasks net about {{num:m4_twenty_tasks}} that can disagree. The last line is the one to carry into point 6: {{num:pow_expected_12}} is what twelve tasks at a 30% rate expect, set against a threshold of {{num:pow_threshold}}.

The lab file at `labs/23-the-corpus-arithmetic/lab23_power.py` prints the same values through the same functions and exits non-zero if any of them moves, so a reader who wants to change a rate can watch the task count follow it.

**Named failure mode — reading the table as a menu.** Symptom: the cheapest row is quoted as though a corpus could choose its discordance rate, "twelve tasks is enough at q = 0.50" offered like a setting. The fix is to measure q on a run you already have and to read the row your pair actually occupies — for any pair of competent models, that row is above the one your corpus is on.

### Point 6 · The counter-example: a small corpus reporting a tie

Here is the sentence a twelve-task report invites, and the one the companion's own paired output is careful not to print: "the paired test found no significant difference between the two arms (p = {{num:m4_paired_p}}), so the two arms are equivalent on this corpus." Every clause in it is a measurement except the last, which is an inference the corpus cannot support.

Set the corpus against the ladder and the reason is visible. With twelve tasks and a threshold of {{num:pow_threshold}} all leaning one way, any p the corpus can produce on a pair of competent arms sits at or above the {{num:mcnemar_p3}} rung; reaching the threshold would require half the corpus to flip to one arm. A flat verdict was the only verdict available, whatever the two models were. Reading it as a tie is reading a property of the corpus as though it were a fact about the models.

The remedy is where the same mistake returns. "Just add tasks" is true and useless until it names which tasks. Of the companion's {{num:plan_tasks_written}} tasks, the tier-1 tasks are solved by every arm in every repetition: they contribute zero discordance, so adding more of them adds cost, authoring hours and rows to a report, and not one unit of resolution to a model axis. The tasks that can disagree are the ones with headroom, and by point 4 those arrive at roughly {{num:plan_headroom_rate}} per written task.

Two named failure modes sit next to each other here. **A small corpus reporting a tie**: symptom, one sentence says "no significant difference" and the next says "the models are equivalent", with no discordant count anywhere in the paragraph. Fix, print the discordant count and the threshold beside the verdict, and when the corpus cannot reach the threshold write "this corpus could not have said otherwise" instead. **Growing the corpus with tasks that cannot disagree**: symptom, the task count rises, the discordant count does not, and an interval narrows just enough to look like progress. Fix, count only the tasks a reference arm failed at least once, and add only tasks of the kind that failed.

What is left is a habit of three quantities: n, the tasks that can disagree; q, the rate you can defend from a run you already have; and the threshold, which never moves.

What this chapter does not prove: that twenty is a constant. The division assumes the arms disagree independently across tasks, the rate is the companion's own 30% from {{num:plan_tasks_written}} written tasks, and exact McNemar is exact only for a paired table — the number is a function of q, and q is the measurement the reader still owes.

## Self-check

1. A corpus of twenty-four tasks, two arms disagreeing at a rate of one fifth. How many discordant tasks do you expect, and can the test reach its threshold? What corpus would it need?
2. Both reports have three discordant tasks. Why does one print p = {{num:m4_paired_p}} and the other {{num:m7_p}}?
3. "We will add twenty tasks to fix this." What is missing from that sentence, and what number from the companion's ledger replaces it?

## How this chapter connects

Chapter 24 takes the half of the sentence this chapter did not touch: repetitions refine a task's verdict without adding a unit that can disagree, which is why the division here counts tasks and not attempts. Chapter 25 reads the whole milestone arc back and shows where the precondition kept a run from being ordered, and where the arithmetic was written down only after the money was spent. Chapter 6 supplied the ceiling and chapter 10 supplied the ladder; chapter 27 returns to the three things a flat table can mean now that there is a test for it.
