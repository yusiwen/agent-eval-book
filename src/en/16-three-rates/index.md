<!-- status: review -->
<!-- evidence: M -->
<!-- lab: labs/16-three-rates/lab16_three_rates.py -->

# Chapter 16 — Three Rates, Not One: pass@k, pass^k, Agreement

> **Thesis**: One arm carries three rates — tasks solved, attempts passed, repetitions agreed — on two different denominators and three different definitions, and quoting one under another's name reports reliability as a success rate; on the two-arm report the k-columns read {{num:rates_flash_pa2}} for both arms, {{num:rates_flash_ph2}} for `flash` and {{num:rates_local_ph2}} for `local`, on the TinyCode baseline {{num:m2_build_rate}} of attempts passed beside {{num:m2_solved}} tasks solved, and only the pair of columns tells you which claim you hold.
>
> **Deliverable**: the two formulas behind the pass@k and pass^k columns, the table that names every rate with its numerator and its denominator, and one command that prints all three rates plus the k-columns from a report's own rows.

## What this chapter is about

Someone sends you a slide with one number on it: {{num:m2_build_rate}}. The sender is not lying, the figure recomputes from a committed file in the companion repository, and the slide is still not answerable as written — {{num:m2_build_rate}} of what, out of how many, and under which claim. The same arm also carries a second number, {{num:m2_solved}}, and it is a different claim: tasks solved in every repetition.

The first is a rate over attempts — how many of the runs the agent was given came back passing. The second is a count over tasks — how many of the things you asked for were solved every time you asked. They share a configuration, a corpus and a week; they do not share a numerator, a denominator or a failure mode. Drop the words and you do not get an average; you get the first one wearing the second one's name, and what it then reports is reliability.

So the companion's own plan puts the warning in one sentence: the summary row prints all three because collapsing them is how "{{num:m2_build_rate}} pass rate" and "{{num:m2_solved}} solved" get quoted as if they were the same claim. That sentence is this chapter's brief.

Two reports carry the examples. One is the two-arm report from chapter 1 and chapter 5 — twelve tasks, two repetitions of every task, twenty-four attempts per arm. The other is the TinyCode baseline whose pass@k block the companion reproduced byte for byte, where the slide's number comes from.

- [ ] One arm, three numbers
- [ ] pass@k and pass^k ask different questions
- [ ] What the summary row hides
- [ ] Agreement is a reliability column, not a success rate
- [ ] Read the two lines
- [ ] Reporting a pass rate as a solved count

### Point 1 · One arm, three numbers

A report row is not one measurement with three names. On the committed two-arm report the `flash` row carries solved {{num:m4_s2_flash_solved}} with two rates beside it, a pass rate and a repetitions-agreed figure, both rounded to whole percentages; the same rows recomputed to a decimal — the command in point 5 — read solved {{num:rates_flash_solved}}, pass rate {{num:rates_flash_pass}} and agreed {{num:rates_flash_agreed}}. Three percentages, one arm, the same twenty-four rows underneath all three.

They are three claims because they are three definitions, and the definitions disagree about what to count. Solved is a task count: a task counts when a strict majority of its repetitions passed, so on two repetitions that means both. Pass rate is an attempt count: passing attempts over attempts run. Agreed is a task count again, but counts a task whose repetitions all landed on the same side — both passed, or both failed.

| Claim | Numerator is | Denominator is | `flash` | `local` |
|---|---|---|---|---|
| solved | tasks a strict majority of repetitions passed | tasks | {{num:m4_s2_flash_solved}} = {{num:rates_flash_solved}} | {{num:m4_s2_local_solved}} = {{num:rates_local_solved}} |
| pass rate | attempts that passed | attempts | {{num:rates_flash_passes}} = {{num:rates_flash_pass}} | {{num:rates_local_passes}} = {{num:rates_local_pass}} |
| agreed | tasks whose repetitions all landed the same side | tasks | {{num:m4_s2_flash_solved}} = {{num:rates_flash_agreed}} | {{num:m4_s2_local_solved}} = {{num:rates_local_agreed}} |

Read the three together and they reconstruct the shape of the twelve tasks. On two repetitions a task can be solved (two passes), split (one and one) or failed twice. With s, m and d counts of those shapes: s + m + d = 12, agreed = s + d, and passes = 2s + m. For `flash`, s = 10 and 2s + m = 22 gives m = 2, d = 0. For `local`, s = 11 and 2s + m = 23 gives m = 1, d = 0. Neither arm has a task that failed twice; `flash` had two tasks split one-and-one, `local` one.

Nothing forces the three numbers to agree. A task failed twice raises agreed without raising solved; a split task lowers both; the pass rate divides by attempts and can be far above either. Averaging them is a weighted mean of two units, not a summary.

**Named failure mode — a rate quoted without its claim.** Symptom: a slide prints {{num:rates_flash_pass}} with no claim name and no denominator, and two readers leave with two claims, one hearing "tasks solved" and the other "attempts passed", both reading the same number. Fix: print the claim and its denominator beside every rate — `solved {{num:m4_s2_flash_solved}}`, `pass rate {{num:rates_flash_passes}}`, `agreed {{num:m4_s2_flash_solved}}`. The fraction is what makes the slip impossible, because the denominator names the unit.

### Point 2 · pass@k and pass^k ask different questions

The two k-orders get introduced as one metric with a typo. They are two metrics with opposite quantifiers: `pass@k` asks whether at least one of k draws passes, `pass^k` whether all k of them do. The companion implements both per task, from that task's attempts n and passes c, and averages over tasks:

pass@k = 1 − C(n−c, k) / C(n, k), and pass^k = C(c, k) / C(n, k),

with C(a, b) the binomial coefficient, zero when b exceeds a. Two behaviours follow from the formulas. At k = 1 both reduce to c/n, the task's pass fraction. And when a task's passes run out, the two estimators sit at opposite ends: take n = 2 with one pass, and pass@2 = 1 − C(1, 2)/C(2, 2) = 1, while pass^2 = C(1, 2)/C(2, 2) = 0. One task, the same two rows, 100% and 0%. No reading of that table makes them one claim.

On the committed report both arms read the same pass@2 and different pass^2:

| Arm | pass@2 — at least one of two passes | pass^2 — both of two pass |
|---|---|---|
| `flash` | {{num:rates_flash_pa2}} | {{num:rates_flash_ph2}} |
| `local` | the same figure, printed in point 5 | {{num:rates_local_ph2}} |

Every one of the twelve tasks passed at least once under both configurations, so the "at least one" column is saturated at the top of its scale. The "all of them" column is not saturated, and the distance between the two columns is the whole distance between can and does.

With two repetitions, pass@1 and pass^1 are both c/n averaged over tasks — the pass rate printed on the summary line — and pass^2 is 1 exactly for the tasks that passed twice, which is the solved rate. So on a two-repetition report the four k-columns reduce to two known numbers and one new one, pass@2. The block in point 5 prints all four, and you can check those identities against it.

Which column you report is a question about deployment, not about arithmetic. A reader who may retry — a batch job that reruns failures, a person who asks again — is buying pass@k. A pipeline that calls the agent every night for a year is buying pass^k, because the night both attempts fail is the night it stops. Reporting the first while the second is what gets paid for is the failure mode below.

**Named failure mode — pass@k read as reliability.** Symptom: a table prints `pass@5` high on the scale and the sentence beside it says "the agent solves this kind of task"; the pass^k column was never printed, so no reader can see that it is lower. Fix: compute and print both columns from the same rows, side by side; the pair is the claim.

### Point 3 · What the summary row hides

The worked example here is not the two-arm report but the companion's TinyCode baseline, where the collapse is written out in points and cannot be dismissed as rounding. `pass@k` on TinyCode's own rows was reproduced byte for byte from the baseline — the diff was the acceptance criterion, and it came back empty — and the same rows put through the other estimator read:

| Arm | Attempts that passed | pass^2 — both of two pass | Tasks solved in every repetition |
|---|---|---|---|
| `build` | {{num:m2_build_rate}} | {{num:m2_build_hat}} | {{num:m2_solved}} |
| `limited` | {{num:m2_limited_rate}} | {{num:m2_limited_hat}} | — |

Take the `build` row. {{num:m2_build_rate}} of attempts passed, {{num:m2_solved}} tasks were solved in every repetition, and pass^2 reads {{num:m2_build_hat}} — the two task-level figures agree to rounding, because on two repetitions pass^2 is the solved rate. The attempt-level figure sits above them both. What separates it is the tasks that passed once and failed once: the times a second draw on the same task did not repeat the first. That quantity appears in no table that prints only the pass@k column. The `limited` row loses more: {{num:m2_limited_rate}} of attempts passed while pass^2 reads {{num:m2_limited_hat}}.

The missing column costs one line of arithmetic, computed from the same n and c. That is what makes the omission expensive: a table perfectly correct about attempts gets read as a table about tasks. And the byte-identical reproduction sharpens the point instead of softening it. It says the two programs agree on pass@k and nothing about the column neither prints. A diff that comes back empty certifies agreement between two programs, not reliability of an arm.

**Named failure mode — a summary row with pass@k only.** Symptom: `pass@1` at {{num:m2_build_rate}} is on the slide, the pass^k column is absent from the tool's output, and the reader concludes the arm can be relied on to pass. Fix: print pass^k beside pass@k for every arm, and when a table is copied from a tool that prints only one, notice that its caption describes a ceiling.

### Point 4 · Agreement is a reliability column, not a success rate

Chapter 5 read the agreement column as a floor on the noise — how far a pass rate can move for reasons that have nothing to do with the model. This point uses it more narrowly, and it is why the column sits beside a solved count: agreement is the only one of the three that an arm failing everything can maximise.

The definition says it as soon as it is stated in full. A task agrees when all its repetitions landed on the same side, and both sides count, so a task failed in both repetitions is agreed and not solved. With two repetitions, agreed = solved + d, where d counts tasks failed twice: agreement is always at least the solved count, and equals it exactly when the arm never fails a task twice. On the two-arm report that is the case for both arms — point 1 recovered d = 0 — which is why `flash` prints {{num:rates_flash_agreed}} beside {{num:rates_flash_solved}} and `local` prints {{num:rates_local_agreed}} beside {{num:rates_local_solved}}.

That equality is a fact about this corpus and this design, not an identity. Put the two columns on a harder corpus, or on an arm with a task that fails every time, and they separate by exactly the tasks the arm fails every time — the arm's headroom. Agreed counts those tasks; solved does not. How many tasks are free to disagree is also the quantity that decides whether a pair of arms can be separated on this corpus at all; chapter 10 derives that count.

Agreement is also the column that goes vacuous first. An arm that solves every task in every repetition has nothing for its repetitions to disagree about, so it prints a perfect agreement that has measured nothing: the figure is produced by the design having no headroom, not found in the data. A design that gives each task a single draw does the same for a cheaper reason, since one draw agrees with itself. That is why agreement quoted without its repetitions-per-task is not a number you can use.

**Named failure mode — agreement quoted as a success rate.** Symptom: "the arm is 100% reliable" appears beside a solved count of ten of twelve, or a one-draw design is reported as the best agreement in the book, or an arm that fails every task every time is called consistent. Fix: read agreement beside solved from the same rows; if they are equal, say why (no task failed twice); if agreement is perfect, print the repetitions per task and the headroom before calling it reliability.

### Point 5 · Read the two lines

Here is the chapter's one command. It reads the committed report, groups rows by arm and by task, recomputes the three rates from the rows and each k-column from the same per-task pairs, and prints two lines per arm:

```bash
python3 -m booklab.rates
```

```
arm flash: solved 10/12 = 83.3% · pass rate 22/24 = 91.7% · agreed 10/12 = 83.3%
  pass@1 91.7% · pass@2 100.0% · pass^1 91.7% · pass^2 83.3%
arm local: solved 11/12 = 91.7% · pass rate 23/24 = 95.8% · agreed 11/12 = 91.7%
  pass@1 95.8% · pass@2 100.0% · pass^1 95.8% · pass^2 91.7%
```

Read each arm's first line before its second. The first is the three rates with their denominators printed as fractions and a word in front of each — solved, pass rate, agreed — so that nothing on it can be merged and no denominator can be dropped. The second is the k-order, and the shortcut from point 2 keeps it short: pass@1 and pass^1 restate the pass rate, pass^2 restates the solved rate, and the column that is new is pass@2, which is at the top of its scale for both arms, {{num:rates_flash_pa2}}.

So the `flash` block reads in full: ten of twelve tasks solved twice, twenty-two of twenty-four attempts passed, ten of twelve tasks agreed; allow two attempts and every task is solved at least once, require both and ten of twelve are solved. The `local` block reads the same way with its own two task-level figures, {{num:rates_local_solved}} solved and {{num:rates_local_ph2}}.

The printout also answers the question a reader is usually too polite to ask — which of these printed figures is the report's score — with none, since all of them are printed. The companion's summary row carries solved, pass rate and agreement for the same reason this chapter keeps repeating: printing one of them is how the other two get quoted under its name.

The chapter's lab, `labs/16-three-rates/lab16_three_rates.py`, reruns the same recomputation, prints the three rates and the k-columns per arm, checks each against its expected value, and exits non-zero if a solved rate and a pass rate ever come out identical for an arm — which would mean the claims had collapsed inside the program and not only on the slide. The exit code is the only verdict.

**Named failure mode — the first number on a line treated as the score.** Symptom: the printout is summarised as "accuracy" from `pass@2` on the upper line or from `pass@1` on the lower one, with the claim name dropped in the summary. Fix: quote the pair and keep the k attached to its direction; a number is not a claim until it carries its name, its k and its denominator.

### Point 6 · Reporting a pass rate as a solved count

Now the counter-example the chapter has been earning. The companion's plan names it in a line: the summary row prints all three because collapsing them is how "{{num:m2_build_rate}} pass rate" and "{{num:m2_solved}} solved" get quoted as if they were the same claim. Both sentences are about the `build` arm of the TinyCode baseline, and both numbers are real. Here is what each counts:

| Sentence | Counts | Value |
|---|---|---|
| "{{num:m2_build_rate}} of attempts passed" | attempts, one draw at a time | {{num:m2_build_rate}} |
| "{{num:m2_build_hat}} of attempts pass twice" | pairs of draws on one task | {{num:m2_build_hat}} |
| "{{num:m2_solved}} tasks solved" | tasks, every repetition passed | {{num:m2_solved}} |

A deck that prints "{{num:m2_build_rate}} of tasks solved" has not rounded anything and has not misreported a measurement. It has moved a rate from the first row of that table onto the claim in the third, where the denominator is eighteen tasks and the value is {{num:m2_solved}}. The error leaves no arithmetic trace — the number on the slide does exist in the file — which is why it survives review, and why the fix has to be structural rather than numerical.

The pass^k column is the witness. {{num:m2_build_rate}} of attempts passed; the same rows put through pass^2 read {{num:m2_build_hat}}. The attempt-level rate overstates what the arm does twice by the share of tasks that pass in one draw and fail in the next. On `limited` the witness is louder, {{num:m2_limited_rate}} against {{num:m2_limited_hat}} — the error is not a rounding offence on a saturated arm, it grows as the arm gets worse.

**Named failure mode — reporting {{num:m2_build_rate}} pass rate as a solved count.** Symptom: a slide quotes a percentage with no denominator and no claim name, and the sentence around it says "of tasks solved". Fix: print the claim's name and its denominator beside every rate — pass rate {{num:m2_build_rate}} over attempts, solved {{num:m2_solved}} over tasks — so that moving the number from one claim to the other needs the sentence and the denominator edited together.

That generalises into a rule you can apply before the slide exists. Every rate this book prints comes out as a fraction with a unit word in front of it, and every k comes out with its direction attached: pass@k is a ceiling on what k tries can find, pass^k a floor on what one try will do, and the two are comparable only on the same rows. Print both and the reader sees the gap. Print one and the gap is where the quoting error lives.

What this chapter does not prove: that these numbers describe another corpus or another repetition count. The {{num:rates_flash_solved}} and {{num:rates_flash_pass}} columns belong to the twelve-task, two-repetition m4 report, the {{num:m2_build_rate}} and {{num:m2_solved}} pair to the TinyCode baseline, and the four k-columns collapse to three known rates only because each task has two repetitions.

## Self-check

1. `flash` prints solved {{num:m4_s2_flash_solved}}, pass rate {{num:rates_flash_passes}} and agreed {{num:m4_s2_flash_solved}}. Which two coincide, and what does the coincidence say about the twenty-four attempts?
2. A task has two attempts, one of them a pass. What do pass@2 and pass^2 read, and which combination produces each?
3. A slide says "{{num:m2_build_rate}} of tasks solved" for the `build` arm. Which claim was that number taken from, and which two figures would you print beside it?

## How this chapter connects

Chapter 17 adds the column that costs money: the same attempts spent steps and tokens, and a pass@2 of {{num:rates_flash_pa2}} bought with a second attempt is a bill as well as a claim, so the rate and its price have to be read on one pair of axes. Chapter 20 collects these columns into the six dimensions a score has to report, reliability among them, carrying this chapter's rule forward: three rates are three columns, never one column with three names.
