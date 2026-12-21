<!-- status: review -->
<!-- evidence: — -->

# Preface

> **Thesis**: An agent evaluation is a **measurement design** problem — object, unit, budget, grader, statistic — not a benchmark run; a score belongs to a configuration, not to any single variable in it.
>
> **Deliverable**: four questions to ask of any evaluation report, and the part to open for each one it fails.

## What this book is about

This book is written for a situation rather than a job title.

The situation: someone hands you a number about an agent — a pass rate, a leaderboard row, a table in a weekly review — and you have to decide whether it supports the decision in front of you. Or you have to produce that number yourself, and you want the evaluation you hand over to survive the question "how do you know?".

The claim of the whole book is one line: `score = f(Model, Harness, Task, Environment)`. A score belongs to a configuration, not to a model, not to a framework, not to either alone. Swap the scaffold around the same model and the score can move by more than most model upgrades; ask a different task family and the ranking can reverse. The practical consequence is that an evaluation is a piece of measurement design, and the book is about the designs that let a number mean something — and the arithmetic that tells you when a number cannot.

The measured numbers in the book come from one real project, `agent-harness-eval`: a small standard-library tool and the reports it actually produced. You do not have to take them on faith. Chapter 2 puts the offline suite in your hands — {{num:companion_tests}}, no model, no key, no network — and every later chapter quotes a report whose rows you can re-read.

## Three rules

**The specific beats the plausible.** Not "harness choice matters a lot" but "the same model, a different harness, one measured drift with its scope attached". Not "the corpus is too small" but "12 tasks need a 6-to-0 split before exact McNemar reaches p < 0.05". A vague sentence buys a nod; a specific one buys a decision. Wherever a sentence could have been replaced by "it is important to note", it was cut.

**Mechanism before vocabulary.** McNemar's test arrives only after the binomial tail has been computed by hand; "pass^k" arrives only after the difference between the three rates on one row has been seen. Handing a reader a term first is the order that fails quietly: they keep the word and lose the phenomenon, because every later sentence reads as a definition of the word rather than a description of the data.

**A number you have not re-run is a quotation.** Every block of output in this book came from a command in the repository, and the two editions carry byte-identical code. A measured number that appears in prose is a marker expanded from `facts/numbers.toml`, and a machine re-derives each one from its source before the book builds. The price is a thinner book: a few examples I wanted to include are gone because they never ran clean.

## Four questions to ask of any evaluation report

| Question | A suspicious answer looks like | Where the book answers it |
|---|---|---|
| **What is being measured?** Which configuration, and what is the operational definition of "solved"? | a score attributed to a model, with no scaffold, task family or environment named | chapter 4 (measurement), chapters 11–15 (the object) |
| **How many units, and what is the statistic's unit?** | a percentage with no denominator, an interval over attempts rather than tasks | chapter 8 (sampling), chapter 23 (corpus arithmetic) |
| **What was the budget, and was it the binding constraint?** | a score with no time, token or step cap, or one where every failure is a timeout | chapter 18 (budget is specification), chapter 28 (failure classes) |
| **Who graded it, and what would a flat result mean?** | "our harness scores 87%" or "model A beats model B" — no threshold, no meaning assigned to a tie | chapter 19 (graders), chapter 27 (three kinds of flat) |

Every one of those questions has a chapter built around exactly that failure. If a report survives all four, it is not thereby certified; it is only shown not to be one of the usual shapes. The rest of the book says how much more you can ask.

## What this book does not promise

- **It does not rank models.** Its running project never resolved a model axis, and it says so: twelve and sixteen tasks are too few to separate two competent models. The book teaches that as the central lesson rather than hiding it, and it never pretends the example produced a ranking.
- **It does not replace arithmetic.** Chapter 3 derives every statistical idea by hand; chapters 8, 10 and 23 are calculations. If "beginner" means "no arithmetic at all", the book is not for you, and chapter 3 is where you will notice first.
- **It is not a statistics textbook.** The theory part derives the five ideas this book needs and stops. A reader who wants general statistics should read one; a reader who wants those five tied to one real evaluation has this part.
- **It is about one agent family.** The measured material is coding harnesses graded by test suites. Chapter 31 says what changes for GUI agents, user simulators and retrieval, and marks that chapter as literature rather than measurement.
- **It does not cover training.** Evaluation is a read-only measurement; RL changes the weights. The two share a core (task distribution + criterion), but the direction is one-way. Chapter 32 draws that boundary and hands the reader off.

## How to read it

The parts run in the order you will want them: Part 0 gives you one real flat result and the commands to reproduce it; Part I derives the theory; Parts II–V take the design apart piece by piece (the object, the measurement, the experiment, the result); Part VI looks outside this project. Each chapter ends with a self-check and a pointer, and the pointer is worth following when a later chapter says "by the definition in chapter 8".

| If you are | Read |
|---|---|
| about to run your first evaluation | Part 0, then chapter 3, then chapters 4–9 |
| judging a report someone handed you | Preface questions → chapter 1, chapter 10, chapter 27, chapter 30 |
| designing a comparison between two harnesses | chapters 11–15, then 18–23 |
| writing a stats-heavy review or a paper | Part I, then chapter 23 and Appendix E |
| a reader of the Chinese edition | the same chapter order; the slugs are identical |

The Chinese edition is an authored rewrite with the same claim set, the same tables and the same number markers. Where they differ in wording, the English edition leads; the gate checks that both editions carry the same number markers, and a difference in fact is a defect — report it as one.

## How this chapter connects

Chapter 1 starts with the flattest result in the example repository and takes it apart twice; chapter 2 puts the machinery in your hands. The thesis in this preface is the sentence every later chapter either derives, applies, or refuses.
