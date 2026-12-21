<!-- status: done -->
<!-- evidence: M/R -->
<!-- lab: labs/05-error-and-reliability/lab5_reliability.py -->

# Chapter 5 — Error and Reliability: Why One Thing Measures Differently Twice

> **Thesis**: More than half of the pass/fail variance in the two-arm report — {{num:rel_flash_within_share}} for `flash`, {{num:rel_local_within_share}} for `local` — is the part you get back differently by repeating the same task, so reliability is a ratio read off a design (these tasks, this many draws) and not a property of a model.
>
> **Deliverable**: one command that splits a report's pass/fail variance into a between-task part and a within-task part, and the rule that an agreement percentage is a noise floor, never an estimate.

## What this chapter is about

Chapter 4 turned an attribute into a number, and for this book's corpus the number is an indicator: `solved` is 1 when the grading command exits zero and 0 when it does not. This chapter starts where that leaves you. You run the same task twice on the same configuration — same model, same harness, same step budget — and one attempt passes while the other fails.

Which of the two is the measurement of that task? Neither. Both are draws from the distribution of outcomes that this configuration has on that task, and everything below follows from taking that sentence seriously. A repetition is not a second look at the first attempt; it is a second draw from the same urn, and the two draws are allowed to differ.

The chapter works on one committed report: `reports/m4-2026-11-21/report.json`, the two-arm report from chapter 1 — `flash` and `local`, twelve tasks, two repetitions of every task, twenty-four attempts per arm. Its rendered table already carries the column this chapter is about, under the name repetitions agreed: {{num:m4_flash_agreed}} for one arm and {{num:m4_local_agreed}} for the other. Chapter 1 told you not to read that column as a pass rate. Here you find out what it is a floor on, and why a floor is all it can be.

Two questions organise the chapter. How much does an attempt's outcome move when nothing about the task or the configuration changes? And once you know that it moves, which sentences about an arm are still worth saying? The answers are one identity from first-year statistics, one paragraph of arithmetic over rows you already have, and one warning: a number that tells you how much noise sits in your measurement says nothing about whether you measured the right thing.

- [ ] An attempt is one draw, not a value
- [ ] Reliability is a variance ratio
- [ ] Split the pass/fail variance on real rows
- [ ] Agreement is the report-level reading
- [ ] Reliability is local, and it is not validity
- [ ] Run the split yourself

### Point 1 · An attempt is one draw, not a value

Spearman (1904)[^spearman1904] gave the idea its name: an observed measurement carries an error beside what it aims at. Written as a sum, observed = true + error. The "true" part is not mystical — it is the persistent part of an outcome, the part that would come back the same if you could repeat the attempt without resampling anything. For a pass/fail outcome the persistent part has two pieces: the task and what it asks, and the configuration attempting it. The error part is everything the design did not pin down: the model's sampling, the order tool calls landed in, a timing-dependent path, a test that flickers.

That gives one attempt a specific status. A single attempt is one draw from the outcome distribution of that (configuration, task) pair. It tells you what happened once, not what happens. On the committed report, the `flash` arm passed `expr-eval` in one repetition and failed it in the other, on the same task, the same model, the same harness and the same budget. Nothing about the pair changed between those two attempts except the draw. The report records both, which is what makes a column called agreement computable at all.

| What one attempt's outcome contains | Example in this report | Moves when the same task is repeated? | Lands in |
|---|---|---|---|
| the task and what it asks | the spec and grading command of `expr-eval` | no | true part |
| the configuration | the model, the harness, the step budget | no, within one arm | true part |
| everything the design left unpinned | model sampling, call order, tool timing | yes | error part |

The third row is where repetitions live, and it is the only row you can measure without touching the corpus. It is also the row a summary table has averaged away before you read it.

**Named failure mode — one draw read as a value.** Symptom: a per-task table built from single attempts is quoted as a difficulty ranking, and re-running the same matrix reshuffles the middle of the ranking while the extremes stay put. The fix is to record how many draws stand behind each cell, and to treat a task measured once as an interval rather than a point: you know what happened, not what happens.

### Point 2 · Reliability is a variance ratio

If observed = true + error, and the error is uncorrelated with the true part, the variances add:

Var(observed) = Var(true) + Var(error).

Divide and you get this book's definition: reliability is the ratio Var(true) / Var(observed), equivalently 1 − Var(error) / Var(observed). Cronbach (1951)[^cronbach1951] is where the reliability coefficient is read as a ratio of variances; the book takes only that reading, not the alpha coefficient that came with it.

Two things about this ratio matter more than its name. The numerator is never observed directly: you can compute the total variance from the rows, and — only if the design repeated each task — the error variance from the disagreements inside tasks, so true variance is what remains after you subtract. And the ratio is defined inside a population — the tasks in the corpus, the draws the design made. Change the corpus and it is a different quantity; change the number of repetitions and it is a different quantity again, because the error part shrinks with more draws while the true part does not. That asymmetry is the practical content of the ratio: more repetitions shrink the error part, only a wider or harder corpus shrinks the between-task part. Chapter 1's flat matrix is the same asymmetry from the other side, where raising repetitions bought no evidence.

The assumption that error is uncorrelated with the true part is a design assumption, not a fact of nature: if the draws were not independent — a cache warm on the first attempt and cold on the second — the variances would not add. Chapter 9 is about the controls that keep that assumption honest.

**Named failure mode — a reliability figure without its design.** Symptom: a reliability number is carried from one report to another, or compared across two runs, and neither sentence says how many draws each task got or which tasks were in the corpus. The fix is to print the design beside the ratio — tasks, repetitions, and what counts as the error part — because the ratio is a property of that design and nothing else until someone re-measures it. Chapter 7 generalises the ratio to several sources of fluctuation at once.

### Point 3 · Split the pass/fail variance on real rows

Now do it for a binary outcome, where there is no freedom about the total variance. Over attempts, a pass/fail outcome with pass rate p has variance p(1 − p): a pass sits (1 − p) from the mean, a fail sits p away, and averaging p(1 − p)² + (1 − p)p² gives p(1 − p). With p = {{num:rel_flash_pass}} that is the {{num:rel_flash_total_var}} the report's own command prints for `flash`.

The split into two parts is the law of total variance, Var(observed) = Var(E[observed | task]) + E[Var(observed | task)]. Read the two terms in the order they are written. The first is the between-task part: how far each task's own pass rate sits from the arm's pass rate — which tasks are hard. The second is the within-task part: the average variance left inside a task — what you get by repeating the same task. Chapter 3 derives the algebra; chapter 7 applies the same decomposition with more than one source of fluctuation at a time.

| Quantity | `flash` | `local` |
|---|---|---|
| pass rate p | {{num:rel_flash_pass}} | {{num:rel_local_pass}} |
| total pass/fail variance, p(1 − p) | {{num:rel_flash_total_var}} | {{num:rel_local_total_var}} |
| between-task: which tasks are hard | {{num:rel_flash_between}} | `total − within` |
| within-task: repeating the same task | {{num:rel_flash_within}} | {{num:rel_local_within}} |
| within-task share of the total | {{num:rel_flash_within_share}} | {{num:rel_local_within_share}} |

The `local` column leaves between-task as a subtraction on purpose; the transcript at the end prints its value.

Do the split once by hand, so that the table stops being a printout. Take `flash`. With two repetitions per task there are only two shapes a task can have: its two draws agree, in which case its own variance is zero, or they split one-and-one, in which case its own variance is (1/2)(1/2) = 1/4. So the within-task part is a quarter of the tasks that disagreed: (1 − {{num:m4_flash_agreed}}) × 1/4. Take the printed agreement as it stands and that product sits a hair above {{num:rel_flash_within}} — the gap is the rounding in an agreement printed as a whole percentage. The same arithmetic on `local` with the printed 92% gives (1 − 92%) × 1/4 = 0.0200 — a hair below 0.0208 for the same rounding reason; exact agreement 11/12 gives 0.0208. Then between is what is left: {{num:rel_flash_total_var}} − {{num:rel_flash_within}} = {{num:rel_flash_between}}. And the share is one division: {{num:rel_flash_within}} divided by {{num:rel_flash_total_var}} is {{num:rel_flash_within_share}}.

The sentence to carry out of this section is the share. Slightly more than half of the pass/fail variance in both arms — {{num:rel_flash_within_share}} for `flash`, {{num:rel_local_within_share}} for `local` — is the repetition. Figure 2 draws that split as a bar, and more than half of it came from the urn, not from the tasks.

{{figure:2}}

**Named failure mode — total variance read as the noise.** Symptom: a report's variance is quoted as its noise, when nearly half of it here is the real difference in difficulty between tasks — and on a more mixed corpus the between-task part would be larger still. The fix is to split it before calling any part noise: the noise is the within-task part, and you need at least two draws per task before you can see it.

### Point 4 · Agreement is the report-level reading

The report does not print a variance column for this; it prints something shorter, in task units, where a reader can find it: repetitions agreed, the share of tasks whose draws all landed on the same side. On this report that is {{num:m4_flash_agreed}} for `flash` and {{num:m4_local_agreed}} for `local` — the same two facts as the table above, in the unit a person can say out loud.

Keep it apart from the solved count sitting next to it. `flash` solved {{num:m4_s2_flash_solved}} and `local` solved {{num:m4_s2_local_solved}}; solved means a task passed in every repetition, while agreed means a task's repetitions agreed. In this report the two counts happen to coincide — every unsolved task was a split task, none failed both times — but they come apart in general: a task that failed both times is agreed and not solved. One column answers "how consistent are the draws"; the other answers "how much did this arm solve"; neither is the other's estimate.

| Reading of the same fact | `flash` | `local` | Unit |
|---|---|---|---|
| tasks whose repetitions agreed | {{num:m4_flash_agreed}} | {{num:m4_local_agreed}} | per task |
| within-task share of pass/fail variance | {{num:rel_flash_within_share}} | {{num:rel_local_within_share}} | share of variance |
| one draw's reliability, 1 − within-share | `1 − {{num:rel_flash_within_share}}` | `1 − {{num:rel_local_within_share}}` | ratio |

The design note the companion repository carries is the rule this table follows: agreement stays in the report and is never replaced by an interval, because one is a noise floor and the other an estimate. Say the difference in your own words. An estimate says where a quantity is; a floor says how far a number can move for reasons that have nothing to do with the quantity, and the agreement column is the second. It is not an interval on the pass rate — that interval comes from resampling tasks, and chapter 8 builds it — and it is not a success rate either: the three rates the companion prints, per attempt, per task and per repetition, are separated in chapter 16, where agreement is the third.

One more reading from this chapter's data, because it decides the next point. The same column on the cross-vendor report prints {{num:m7_flash_agreed}} for `flash` over sixteen tasks. That run took one attempt per task: with a single draw per task, every task agrees with itself, and a perfect agreement is made by the design rather than found in the data.

**Named failure mode — agreement read as an estimate.** Symptom: an agreement figure is quoted as "the arm is {{num:m4_flash_agreed}} reliable", or a perfect agreement is quoted as evidence that a table is accurate, or the {{num:m7_flash_agreed}} a one-draw design produced is quoted as the strongest agreement in the book. The fix is to print repetitions per task beside the figure and to keep the unit in the sentence: agreement is a floor under the noise, not a location for the number.

### Point 5 · Reliability is local, and it is not validity

If reliability is a ratio inside a design, then it is a property of that design and not of a model. Put the two reports side by side and the point is forced. The `flash` arm, same model, same harness, reads {{num:m4_flash_agreed}} on the twelve-task two-repetition corpus and {{num:m7_flash_agreed}} on the sixteen-task cross-vendor corpus. A reader holding only those two numbers wants to say the arm became more reliable, or that the second corpus is the reliable one. Both sentences are wrong for a reason already in front of you: the second figure came from a design with one draw per task, so it can see no repetition noise at all, and a within-share computed there would be zero by construction rather than by being a good arm.

| Report | Tasks | Repetitions per task | `flash` agreement | What the figure can see |
|---|---|---|---|---|
| `m4-2026-11-21` | twelve | two | {{num:m4_flash_agreed}} | repetition noise, in task units |
| `m7-2026-11-24` | sixteen | one | {{num:m7_flash_agreed}} | nothing: one draw agrees with itself |

Reliability is task-family and corpus specific in a plainer sense too. The twelve tasks are one band of one corpus; a figure measured there says what that band does to those two arms. Whether it holds on another band or another harness is an empirical question with its own run attached. What transfers between corpora is the method, not the number.

Now the counter-example. Suppose the sixteen-task figure had come from a design that repeated every task, and had stayed at {{num:m7_flash_agreed}} — real repetition, perfect agreement. A reader writes: "the arm is reliable, therefore the evaluation is valid; its solved count measures capability." That inference fails twice. It fails on what agreement licenses: agreeing draws say the draws are consistent, which is about noise and not about the attribute. And it fails on what `solved` measures at all: a grader whose command always exits zero yields perfect reliability and measures nothing, and a suite that checks an artifact of the harness is perfectly repeatable without being a measurement of writing a correct program. Reliability is necessary — noise would swamp whatever an unreliable number measured — and it is not sufficient, and it is not evidence. Validity is argued from a different kind of evidence: what the task asks, what the grader checks, whether the tasks still are what they were built to be. Chapter 6 keeps that argument, including the corpus's registry of tasks that stopped measuring what they were written for.

**Named failure mode — reading reliability as a licence.** Symptom: a repeat-agreement figure is quoted in the same sentence as "so this evaluation is trustworthy", with no argument about what the tasks ask or what the grader checks. The fix is to state reliability and validity as two claims with two sources of evidence, and to let the second one be made out loud rather than inherited from the first.

### Point 6 · Run the split yourself

Here is the chapter's one command. It reads the committed report, re-derives the pass/fail variance from the per-attempt rows, and prints the split for each arm:

```bash
python3 -m booklab.reliability reports/m4-2026-11-21/report.json
```

```
arm flash: pass 0.917 · total var 0.0764 · between-task 0.0347 · within-task 0.0417
  agreement 83% of 12 tasks · within-share 54.5%
arm local: pass 0.958 · total var 0.0399 · between-task 0.0191 · within-task 0.0208
  agreement 92% of 12 tasks · within-share 52.2%
```

Read the second line of each arm aloud first. The within-share is the number this chapter exists to put in front of you: {{num:rel_flash_within_share}} and {{num:rel_local_within_share}}. Everything else on those four lines is that number's arithmetic — the pass rate, the total it multiplies, the two parts that sum to it, and the agreement that says it in task units. The `local` between-task figure printed there is the subtraction the table left open, and it is real output: the total minus the within-task part, with the two parts summing to the total, which the lab checks.

The chapter's program runs the same split and asserts it:

```bash
python3 labs/05-error-and-reliability/lab5_reliability.py
```

```
flash: pass 0.917 total 0.0764 between 0.0347 within 0.0417 agreement 83%
local: pass 0.958 total 0.0399 between 0.0191 within 0.0208 agreement 92%
lab5: ok
```

It exits non-zero if the four printed headlines move or if the two parts stop summing to the total. Nothing in either transcript calls a model: the noise you are measuring was already in the rows the run committed.

**Named failure mode — a split from a design with no repeats.** Symptom: a one-attempt-per-task run is put through the same arithmetic, prints a within-task part of zero and a within-share of zero, and the zero is read as "no noise". The fix is to require at least two draws per task before computing the split: with one draw the within-task part is not zero, it is unmeasured, and the command's zero is a statement about the design.

## Self-check

1. One task, two repetitions, one pass and one fail, on one configuration. Which row of the table in point 1 moved, and what did that attempt actually measure?
2. `flash` has total pass/fail variance {{num:rel_flash_total_var}} and within-task part {{num:rel_flash_within}}. Which of the two would you call the noise, and what does a bigger corpus shrink that more repetitions do not?
3. The cross-vendor report prints {{num:m7_flash_agreed}} agreement over sixteen tasks. What does it say about the arm, and what would you change in the design for it to say anything at all?

## How this chapter connects

Chapter 6 takes the other half of the pair: validity, whether the number measures the attribute it is named for. Reliability is what makes a measurement repeatable; it does not make it right, and "reliable, therefore valid" is the sentence chapter 6 dismantles. The interval on a pass rate, built by resampling tasks, is chapter 8; the three rates — per attempt, per task, per repetition — are separated in chapter 16; and the three meanings of a flat or perfect table are pulled apart in chapter 27.

[^spearman1904]: Spearman, C. (1904). The proof and measurement of association between two things. The American Journal of Psychology, 15(1), 72-101. <https://doi.org/10.2307/1412159>
[^cronbach1951]: Cronbach, L. J. (1951). Coefficient alpha and the internal structure of tests. Psychometrika, 16(3), 297-334. <https://doi.org/10.1007/BF02310555>
