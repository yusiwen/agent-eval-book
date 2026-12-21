<!-- status: review -->
<!-- evidence: D -->
<!-- lab: labs/03-the-math-you-need/lab3_prob.py -->

# Chapter 3 — The Smallest Statistics Toolkit This Book Needs

> **Thesis**: Four independent tasks, each solved with probability 0.60, produce one list of outcomes and weights, and everything this book quotes about a score — its mean, its spread, a tail, a standard error — is computed from that list by weighted sums (the spread takes a square root of one), so a number with no list behind it is a quotation rather than a measurement.
>
> **Deliverable**: the weight list of a four-task corpus derived on paper, one hand computation you can redo on an envelope, and one command that prints the whole chain.

## What this chapter is about

Chapter 1 left you with a table: ten tasks solved against eleven, on a corpus of twelve, and an instruction not to read one task's difference as a ranking. Nothing in that table said what a fresh corpus of twelve tasks would have shown. Until that sentence exists as arithmetic, "indistinguishable" is a word, not a result.

So this chapter runs the smallest experiment there is, on paper: a configuration that solves each task with probability 0.60 — a rate chapter 4 will earn — handed four tasks it solves independently, and a count of how many it solved. Call that count X.

A random variable is not a number you have not found yet. It is the whole list of values the count can take, each carrying the probability of taking it. Everything quoted later — a mean, a standard deviation, a standard error, a tail — is a function of one such list. Building the list and doing arithmetic on it is this chapter's entire content.

- [ ] A random variable is a list of outcomes with weights
- [ ] Expectation is a weighted average
- [ ] Variance is the weight of the spread
- [ ] The binomial coefficient counts the ways
- [ ] A sampling distribution is the distribution of an estimate
- [ ] A small tail is not a probability that the hypothesis is true

### Point 1 · A random variable is a list of outcomes with weights

The outcomes are the five possible counts: nothing solved, one, two, three, four. Give each one its probability and you have a distribution. Read the table as five different sentences rather than one score: a run that solves two of four and a run that solves three of four are equally likely, and both are more likely than a run that solves exactly one.

| Tasks solved, k | What the run looked like | P(X = k) |
|---|---|---|
| 0 | all four failed | {{num:prob_p0}} |
| 1 | one of the four was solved | {{num:prob_p1}} |
| 2 | two of the four were solved | {{num:prob_p2}} |
| 3 | three of the four were solved | {{num:prob_p3}} |
| 4 | all four were solved | {{num:prob_p4}} |

Where those weights come from is point 4; take them on trust through points 2 and 3 and then check them. The shape matters now: the weights are unequal, and the count a report would print has no single most likely value — the mode is a tie between two and three.

A four-task corpus is deliberately smaller than any this book would run: four is small enough that the list fits on one line, and every formula below scales to any corpus, with only the table getting longer.

**Named failure mode — a score with no list behind it.** Symptom: a report gives an arm its score, and the only answer to "what would the next identical run produce?" is "run it again"; no sentence says which other outcomes were possible. The fix is to write the outcome list and its weights before the score, so the printed number is one entry in a list you can check.

### Point 2 · Expectation is a weighted average

The expectation of X multiplies each value by its probability and adds over the whole list:

E[X] = sum over k of k · P(X = k).

| k | P(X = k) | term k · P(X = k) |
|---|---|---|
| 0 | {{num:prob_p0}} | 0 |
| 1 | {{num:prob_p1}} | 1 × {{num:prob_p1}} |
| 2 | {{num:prob_p2}} | 2 × {{num:prob_p2}} |
| 3 | {{num:prob_p3}} | 3 × {{num:prob_p3}} |
| 4 | {{num:prob_p4}} | 4 × {{num:prob_p4}} |
| | total | {{num:prob_e}} |

Add the column and the expectation is {{num:prob_e}}. Notice the row that contributes nothing: the row where nothing is solved. A zero contribution to the mean is right; dropping the row is not, because zero still owns the largest squared distance from the balance point, which is what point 3 weighs.

The expectation need not be an outcome. No configuration solves 2.4 tasks of four. It is the balance point: hang a weight of size P(X = k) at position k on a ruler and the ruler lies flat at {{num:prob_e}}, and nothing requires a balance point to sit where a weight sits. Divide it by the task count and it becomes the rate a report prints: {{num:prob_e}} of four is 0.60 per task.

The mean was available before the table existed. Write the count as a sum of four indicators, one per task, each 1 when that task is solved. One indicator has expectation p, and expectations of sums add term by term with no assumption of independence, so the count has expectation four times p: 4 × 0.60 = {{num:prob_e}}. That is why the mean needed no table; the spread does, and there independence starts to matter.

**Named failure mode — quoting an expectation as a guarantee.** Symptom: "the arm solves {{num:prob_e}} of its four tasks" on a slide with no spread beside it, and the first run scoring none of four is called a broken table. The fix is to keep the units honest — a rate of 0.60 per task, where a run of four is a draw from the list and not a rounding of its mean — and to quote the spread in the same sentence.

### Point 3 · Variance is the weight of the spread

Two configurations can share an expectation and differ in every run you will ever see. The second weighted average separates them: the variance, the average squared distance from the balance point, using the mean's own weights.

Var[X] = sum over k of (k − E[X])² · P(X = k).

| k | distance from the mean, k − E[X] | squared distance | squared distance × P(X = k) |
|---|---|---|---|
| 0 | 0 − {{num:prob_e}} | 5.76 | 5.76 × {{num:prob_p0}} |
| 1 | 1 − {{num:prob_e}} | 1.96 | 1.96 × {{num:prob_p1}} |
| 2 | 2 − {{num:prob_e}} | 0.16 | 0.16 × {{num:prob_p2}} |
| 3 | 3 − {{num:prob_e}} | 0.36 | 0.36 × {{num:prob_p3}} |
| 4 | 4 − {{num:prob_e}} | 2.56 | 2.56 × {{num:prob_p4}} |
| | | total | {{num:prob_var}} |

Each squared distance is that distance times itself, so the column can be redone by hand in a minute; the last column multiplies by the weights from point 1 and totals {{num:prob_var}}. Note where the total comes from: the row at zero and the row at four, the two ends, supply about half of it. The mean is quiet about both ends; the variance is mostly about them.

There is a one-line derivation of a shortcut. One task's indicator is 1 with probability p and 0 with probability 1 − p, so its squared distance from its mean p is (1 − p)² with probability p and p² with probability 1 − p. Weight and add: p(1 − p)² + (1 − p)p² = p(1 − p), after factoring out p(1 − p) and noting that the bracket left over is (1 − p) + p = 1. For independent tasks variances add, so a count over n tasks has variance n · p(1 − p): four tasks at 0.60 give 4 × 0.60 × 0.40 = {{num:prob_var}}. This is where independence does work; if two tasks rise and fall together the variances do not simply add, and chapter 7 measures that covariance.

The variance is in squared tasks, a unit nobody reads. Take the square root and the units come back: the standard deviation of the count is the square root of {{num:prob_var}}, which is {{num:prob_sd}}, about one task. So a four-task run at a rate of 0.60 lands within about one task of its mean most of the time — roughly one to three tasks solved. That band, not {{num:prob_e}}, is what a single run looks like.

**Named failure mode — comparing arms by their means alone.** Symptom: two arms average the same solved count across repetitions and the report calls them tied, while one solved the same tasks every time and the other got there by scoring high once and low once. The fix is to print a spread beside every mean and say whose spread it is: fluctuation that comes from the tasks is not fluctuation that comes from the model, and chapters 5 and 7 separate them.

### Point 4 · The binomial coefficient counts the ways

The probability column has been asserted twice; now it is earned. One pattern of four outcomes — solved, failed, solved, solved — has probability 0.60 × 0.40 × 0.60 × 0.60, because independent tasks multiply. Every pattern that solves exactly two has the same probability, 0.60² × 0.40²; the patterns differ only in which two were the solved ones. So the probability of a count is the number of patterns with that count, times the probability of one pattern.

The number of patterns is the binomial coefficient, C(4, k) = 4!/(k!(4−k)!). Three lines of arithmetic give the middle one: C(4, 2) = (4 × 3)/(2 × 1) = 6, the six arrangements of two solved and two failed.

| k | patterns, C(4, k) | probability of one pattern | P(X = k) |
|---|---|---|---|
| 0 | 1 | 0.40⁴ | {{num:prob_p0}} |
| 1 | 4 | 0.60 × 0.40³ | {{num:prob_p1}} |
| 2 | 6 | 0.60² × 0.40² | {{num:prob_p2}} |
| 3 | 4 | 0.60³ × 0.40 | {{num:prob_p3}} |
| 4 | 1 | 0.60⁴ | {{num:prob_p4}} |

One hand computation, redoable on an envelope. The chance of solving none of four tasks is 0.40⁴. Square twice: 0.40² is 0.16, and 0.16² is {{num:prob_p0}}. From that one number comes the cheapest fact in the chapter — the chance of solving at least one of four is one minus the chance of solving none: 1 − {{num:prob_p0}} = {{num:prob_ge1}}. The long way agrees, adding the rows at one through four, at the cost of four additions where the complement costs one; that is why tails here are computed backwards.

Two rows deserve reading aloud. All four solved has probability {{num:prob_p4}}: a 0.60 configuration sweeps a four-task corpus about one run in eight, which is how a small corpus manufactures a large-looking difference out of nothing. At least one solved has probability {{num:prob_ge1}}, which is what almost every run does. Neither number is the per-task rate.

**Named failure mode — quoting a tail as a rate.** Symptom: "this configuration solves {{num:prob_ge1}} of the time" under a table whose per-task probability was 0.60; the printed number is the chance that at least one of four is solved, a different event with a different denominator. The fix is to write the event into the sentence — at least one of four, all four, the task in front of you — and to check that the probability inside the event is the one you meant.

### Point 5 · A sampling distribution is the distribution of an estimate

What a report prints is not X, the count on the corpus that happened to run, but the rate X/n, written with a bar over the X, and the task count n behind it. The thing that has a distribution is the estimate: draw a fresh corpus of n tasks from the same population, and the estimate changes; the spread of those values across corpora is the sampling distribution of the rate. Nobody runs those corpora; the distribution is computed.

Its mean is p, and its standard deviation has its own name, the standard error. Two lines of arithmetic: the count has variance n · p(1 − p), dividing the count by n divides a variance by n², so the variance of the rate is n · p(1 − p) over n², which is p(1 − p)/n. With n = 12: p(1 − p) is 0.24, 0.24/12 is 0.02, and the square root of 0.02 is {{num:prob_se}}. That is the standard error of a pass rate measured on twelve tasks at 0.60, and it is the unit chapter 1's interval is built out of.

Because n sits inside a square root, the error falls like one over the square root of n: triple the corpus and the error drops by a factor of about 1.73, quadruple it and it halves, double it and you gain only a factor of about 1.41. The table applies the same formula to larger corpora, and the slow growth is the point.

| tasks in the corpus, n | standard error of the rate |
|---|---|
| 4 | 0.2449 |
| 12 | {{num:prob_se}} |
| 24 | 0.1000 |
| 48 | 0.0707 |
| 192 | 0.0354 |
| 600 | 0.0200 |

Read the bottom rows as a bill: a standard error of two points needs six hundred tasks, and this book's example corpus held twelve. Read the top row as the same fact from the other side: four tasks has a standard error wide enough to swallow any difference a small corpus could show. Here is the whole chapter as one command, printing the last column of point 1, the totals of points 2 and 3, both tails of point 4, and the twelve-task row above:

```bash
python3 -m booklab.prob
```

```
binomial n=4 p=0.60
  P(X=0) = 0.0256
  P(X=1) = 0.1536
  P(X=2) = 0.3456
  P(X=3) = 0.3456
  P(X=4) = 0.1296
E[X] = 2.4000
Var[X] = 0.9600
sd[X] = 0.9798
P(X = 4) = 0.1296
P(X >= 1) = 0.9744
sd[Xbar] over 12 tasks = 0.1414
```

The program printing those lines is the code that filled the tables, and the lab at `labs/03-the-math-you-need/lab3_prob.py` asserts five of them, exiting non-zero when a formula and its printed value disagree. The last line is the one that changes how a chapter 1 result reads: on twelve tasks a rate at 0.60 has a standard error of {{num:prob_se}}, about 14 percentage points, and no small difference between two arms can be read on top of that without an interval.

**Named failure mode — counting attempts under the square root.** Symptom: an arm repeated twice over twelve tasks is reported with a standard error computed from twenty-four attempts, smaller by about 1.41 than the formula allows, and the sentence concludes that the estimate is sharper than it is. The fix is to put independent units — tasks — where n sits and to print that count beside every standard error, because attempts within a task are not independent draws and repetitions add no corpus.

### Point 6 · A small tail is not a probability that the hypothesis is true

The chapter owes one counter-example, and it is the mistake that looks most like competence. Everything so far computes a probability forwards: given a rate and a task count, the chance of this outcome. A test reads backwards: given this outcome, what does it say about the rate. Only the forward direction has been derived, and the backward one needs an ingredient the forward one never used.

Take a case of the shape chapter 1 met: five tasks on which two configurations disagree, and under the hypothesis that the configurations are equal, each disagreement is a coin flip. A sweep — all five going to the newer configuration — has probability 0.5⁵ = 1/32 = 0.031. An exact one-sided test reports p = 0.031 and the slide says significant.

**Invented counter-example — the sweep that says less than a rate would.** Imagine the lab has run a thousand such corpora. In nine hundred the configurations were genuinely equal, so a sweep came in one corpus of thirty-two: 900/32 = 28 sweeps. In the other hundred the newer configuration was genuinely better and swept every time: 100 sweeps. Seeing a sweep, you are looking at one of about 128 such events, and 28 came from a world where the two are equal — the probability that they are equal, given the sweep, is 28/128, about 0.22. Not 3%: twenty-two percent. Make the history nine hundred and ninety equal corpora against ten superior ones and the same sweep leaves 31 of 41 events from the equal world, about 0.76. The tail is 0.031 either way; the answer to "are they equal?" moves from about a fifth to about three quarters on a base rate the tail cannot see. Those numbers are invented to show the shape of the arithmetic.

So "the models are equal with a 3% chance" is not a loose paraphrase of p; it is another quantity, computed from a prior the experiment did not measure. What p = 0.031 says is: if the configurations were equal, a sweep or something more extreme would happen in about three runs of a hundred — a claim about runs, with no mention of the chance that the configurations are equal. The same error runs the other way: the flat result in chapter 1 is not evidence of equality, only a statement about how often a corpus this size produces a sweep-sized difference when there is none. Chapter 10 does this properly.

**Named failure mode — the prosecutor's fallacy on a results slide.** Symptom: "p = 0.03, so there is a 97% chance the difference is real", or "a 3% chance that the two arms are the same"; a tail has been read as the probability of a hypothesis. The fix is to say what the number is conditioned on — the probability of this sweep or a more extreme one, given equal configurations — and, if a probability of the hypothesis is genuinely wanted, to write the base rate down; without it the question is not answerable from the experiment.

## Self-check

1. Four tasks, each solved with probability 0.60. Compute the chance of solving none by hand, and get the chance of solving at least one without adding four rows.
2. The count has expectation {{num:prob_e}} and standard deviation {{num:prob_sd}}. What is wrong with "this configuration solves {{num:prob_e}} of four tasks", and what belongs beside that number?
3. An exact test reports p = 0.031 on a sweep of five disagreements, and someone says there is now a 3% chance the two arms are equal. Name the error and the ingredient the claim needs.

## How this chapter connects

Chapter 4 takes 0.60 apart and asks where a rate comes from at all — what counts as solved, on which corpus, graded by which command, fixed before the run; that is the operational definition this arithmetic assumes. Chapter 8 turns the standard error of point 5 into an interval, and the square root of the task count is why the interval on a twelve-task corpus was as wide as chapter 1 reported. Chapter 10 turns point 6 into an exact test and a power calculation, and states what a tail may say about a pair of configurations. The sweep of point 6 is where that starts: a corpus can only reach the tail through a sweep, so how often a sweep happens when nothing differs is the ceiling on what the corpus can find.
