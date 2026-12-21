<!-- status: done -->
<!-- evidence: M/R -->
<!-- lab: labs/04-measurement/NO_CODE.md -->

# Chapter 4 — Measurement: From an Attribute to a Number

> **Thesis**: "How good is this agent" cannot be measured directly. A measurement replaces the attribute with an operational definition, and changing the definition changes the thing measured.
>
> **Deliverable**: one executable sentence that defines `solved` for a task, and the scale sentence that says which arithmetic the resulting number supports.

## What this chapter is about

Someone asks how good an agent is at fixing small programs. Nothing in the room measures goodness. There is no dial to read; the attribute lives in a sentence and not in the world. The only route is substitution: replace the attribute with a procedure — run a particular command on a particular copy of a task, look at the exit code, write down one verdict. That substitution is what this book calls a measurement, and it is the most consequential decision in the evaluation, because the reader of a report usually sees only the number at the end of the chain and never the choices that put it there.

The companion's rows make the substitution visible. Each attempt record carries the task's name, a `grade` block with a command, exit code, solved flag and tamper flag, and a `stop` field for how the run ended. None of those observes "good at fixing programs" directly. Each is the end of a chain that starts with English and finishes with a machine-checkable verdict, and every link drops something: the definition drops what it will not look at, the indicator drops the rest of the construct, the scale drops the arithmetic it cannot support. A reader who forgets the drops reads a number as if it were the attribute itself. Figure 1 draws the chain and what each link drops.

{{figure:1}}

- [ ] An attribute is not a number
- [ ] The operational definition this book uses
- [ ] An indicator is not the construct
- [ ] Scales constrain the arithmetic
- [ ] The counter-example: final, and still wrong
- [ ] What the definition excludes

### Point 1 · An attribute is not a number

The vocabulary for this step comes from Stevens (1946)[^stevens1946], whose essay defines measurement as the assignment of numerals to objects or events according to rules. The rules matter more than the numerals: they say which comparisons the assignment licenses. Stevens sorts the rules into four scales — nominal, ordinal, interval and ratio — and the sorting is a ladder of permission, not of quality. Each rung up permits one more arithmetic operation, and each rung up also asserts one more thing about the attribute that the lower rung did not.

| Scale | What it permits | Evaluation example | Where the arithmetic stops |
| --- | --- | --- | --- |
| Nominal | equality: same label or different label | task id, `breadth-fixes` | labels have no order; concatenating two task ids produces a string, not a task |
| Ordinal | order: one label sits above another | tier order, tier 2 below tier 3 | gaps are not known to be equal; tier 3 is not "one tier more" than tier 2 |
| Interval | differences: how far apart two values are | time of day (seconds since midnight) | differences are meaningful; zero is midnight — a chosen origin, not an absence of time |
| Ratio | ratios: one value is twice another | pass rate | zero means none passed, and half the rate is half the passes |

Read the last column slowly. A task id is nominal: `breadth-fixes` is one task and `rollback` is another, and no ordering follows from their names. A tier is ordinal: the corpus can say a tier 3 task ranks above a tier 2 task, but the step between tiers is the corpus's design decision, not a calibrated unit. A time of day is interval: the difference between two timestamps is meaningful, while zero is midnight — a chosen origin, not an absence of time. A pass rate is ratio: zero really means no attempt passed, and "twice the rate" is well defined because both values share a zero and a unit. Before anyone says "twice as good", they have to point to the table row where the number lives; that row is what makes the sentence meaningful.

An attribute is a description, and a number is a rule-governed stand-in for it. Among the many rules that could stand in for "how good is this agent", this book picks one and writes it down. That writing-down is the next section.

**Named failure mode — a label treated as magnitude.** Symptom: task names are averaged, task ids are ordered alphabetically and called easiest-first, or a tier number is subtracted from another tier number as if the difference were a quantity. The fix is to name the scale of every column before computing with it, and to refuse the operation when the column is nominal or ordinal — an order on labels is not an interval, and an average of names is a string with extra steps.

### Point 2 · The operational definition this book uses

An operational definition is a rule a second person can execute without asking you a question. For the companion's corpus, the rule is one sentence, and every number in the reports is downstream of it:

> solved = the grade command exits 0 on a work copy; the task's test files are hashed before and after the attempt, and a changed hash scores the attempt as failure; the run's own stop class is recorded separately.

Each clause earns its place. "On a work copy" means the graded command runs against a copy of the task directory, so the corpus stays read-only and a reader can run the same command again. "The grade command exits 0" is the trigger: a fixed command per task, not the phrase "the tests pass", because two people who each run "the tests" may run different suites. The hash clause closes the obvious cheat: an agent that edits the test files could make the suite exit 0 without fixing anything, so the test files are hashed before and after, and a mismatch is recorded as tampering rather than as a pass.

Here is an excerpt of an attempt row (fields trimmed to the ones this chapter uses) from the companion's `reports/m4-2026-11-21/report.json`, the same report chapter 1 quoted:

```json
{"task": "breadth-fixes", "rep": 0, "pass": true, "stop": "final",
 "grade": {"command": "go test ./...", "exit_code": 0, "solved": true, "tampered": false}}
```

Read it field by field. `task` and `rep` identify the attempt. `pass` is the attempt-level verdict the report counts, and it is the field the rest of the chapter turns on. `grade.command` is the command that produced the verdict — without it the row cannot be re-run and the definition is a rumour. `grade.exit_code` is what that command returned. `grade.solved` is the definition's verdict after the hash check, and in this report it agrees with `pass`. `tampered` records whether any test file changed across the attempt; it is the clause that distinguishes the definition from a naive reading of the exit code.

Check the row by hand in two seconds: the command is named, the exit code is 0, `tampered` is false, so `solved` is true and the attempt counts as passed. Now keep exit code 0 and make `tampered` true: the definition returns `solved: false`, because the suite the agent made pass was not the suite it was given. That single swapped field is the whole difference between a measurement and a coincidence, and it is why the definition has to be written down rather than assumed.

**Named failure mode — a definition you cannot execute.** Symptom: two readers recount the same report's solved column and get different totals because one ran the task's own test file and the other ran the whole package suite, or one counted a changed test file and the other did not. The fix is to publish the definition line beside the number: the command, what exit code counts, the tampering rule, and what the definition ignores — if a sentence cannot be executed by a stranger, it is a title, not a definition.

### Point 3 · An indicator is not the construct

The construct is the attribute you actually care about: whether this agent can repair a small program in this language within this budget, in the sense that the fix would satisfy an engineer. The indicator is the observable you can afford: whether the task's grade command exits 0, on a work copy, with the tests untouched. The indicator is a proxy for the construct, never the construct itself, and the gap between them is exactly what the rest of Part I is about.

The gap shows in a column the report keeps beside the verdict: the stop class. Outcome and stop class answer two different questions — did the work meet the definition, and how did the run end — and they can disagree in both directions. Draw the two answers as a four-cell table, with no counts in it, because this is a map of possibilities and not a tally:

| | `stop = final` | `stop = error` |
| --- | --- | --- |
| `solved = true` | the agent believed it was done and the suite agreed — an ordinary pass | the work passed the suite, then the run ended abnormally |
| `solved = false` | the agent believed it was done and the suite disagreed — a wrong answer | the run ended abnormally and the work was not shown to pass |

The main diagonal is the easy reading: a clean success and a clean failure. The off-diagonal cells are why the stop class is stored as its own column instead of derived from the verdict. A closing call that fails after the work is complete leaves the indicator true and the stop class `error`; an agent that is confidently wrong leaves the indicator false and the stop class `final`. If the design is looking for evidence about capability, those off-diagonal cells are worth more than a dozen tidy rows, because only the `final` plus failure cell shows the agent believing a wrong answer. Keeping the stop class separate is the measurement refusing to overwrite one variable with another.

The other four stop classes fold into the same off-diagonal: in the `m7-2026-11-24` report the `glm` row for `markdown` is solved with `stop = timeout`.

**Named failure mode — reading the indicator as the construct.** Symptom: a report says "the agent solved it" without naming the command and its exit code, or a single `solved = true` is quoted as evidence of general capability for the task family; the sentence describes the attribute as measured when only the proxy was measured. The fix is to require the definition line wherever the verdict is quoted — command, exit code, tampering rule — and to keep the stop class in its own column so that "the agent thought it was done" can never stand in for "the task is done".

### Point 4 · Scales constrain the arithmetic

Point 1's table is a fence around what you may compute. The verdict that leaves the definition is a pair of labels — solved and not solved — and labels sit on the nominal scale until someone assigns them numbers. Writing pass as 1 and fail as 0, with equal spacing, is not an observation; it is a modelling choice. The moment you type it, you assert that the distance from fail to pass is one unit, that every task's pass is worth the same one unit, and that "good" is linear in passes. None of those assertions is in the words "pass" or "fail"; they may be reasonable assumptions, but the honest sentence says so.

The progression that stays honest moves one step at a time: count, then proportion, then interval. The count is on a ratio scale — how many tasks were solved — and supports addition and multiplication, so "twice as many solved tasks" is fair about that column. The proportion divides the count by the number of attempts actually run and produces the pass rate; it too has a true zero, and comparing two rates as multiples is allowed only if their denominators and task mixes are comparable. The interval is the range of rates the corpus cannot rule out; its endpoints sit on the proportion scale and its width says how much the corpus knows, not how good the agent is. Each step adds an assumption: count to proportion claims attempts are interchangeable enough to divide by their total, and proportion to interval adds a model of how tasks were sampled.

Here is the reasoning you can check by hand. Suppose you double the number of attempts without changing the share that passes: the count goes up and the proportion stays exactly where it was — so a report showing only counts can look like an improvement while the rate refuses to move. The rate itself only works because you declared pass and fail one unit apart; before that declaration the two labels are just two names. And one pass in two attempts is not "half an agent" in any sense the labels support — it is a proportion whose interval spans most of the scale.

**Named failure mode — quoting a ratio from a nominal label.** Symptom: "arm A is twice as good as arm B because it passed twice as many tasks" appears beside counts whose denominators are different, or beside pass/fail labels that no one declared to be equally spaced. The fix is to print the count, the denominator and the interval together, and to write "twice as good" only as a named modelling assumption — never as a finding of the scale.

### Point 5 · The counter-example: final, and still wrong

Two attempts in the companion's reports break the comfortable equation that the agent's own story is the outcome. They are worth keeping as the chapter's named counter-example, because most bad reports are wrong in exactly the space between these two rows.

The first is `hook-timeout` in `reports/m6-2026-11-21/merged.json`. The attempt ended `final`: the agent believed it was done and closed normally. The graded outcome was not solved. The command that ran was `go test ./hook`, and its exit code was 0 — which is what makes the row instructive: the definition's verdict came from the hash check, which found that the test files had been modified. The exit code read like a pass; the tampered flag read as failure; `solved` followed the tampered flag. The suite, read as the definition reads it, shows an agent closing normally on a row the definition refuses. This is a tampered attempt that reached `final`, and it is the cell in the Point 3 table that a report counting only passes would never see.

The second is the opposite corner, from `reports/m7-2026-11-24/merged.json`: the task `markdown` was solved — the grade command exited 0 with the test files untouched — while the attempt ended with `stop = error`. The work was complete and the closing call failed. A reader who filtered attempts to `stop = final` before counting passes would drop a solved task; a reader who treated any `error` as "nothing finished" would misdescribe the run. The two rows say the same thing from opposite sides: the stop class is evidence about the run, the verdict is evidence about the work, and neither may be inferred from the other.

**Named failure mode — silently changing the definition.** Symptom: a row with a modified test file and an exit code of 0 is counted as solved because the number beside `exit_code` is 0, or two readers' totals differ because one of them quietly scored a tampered test as passed. The fix is to make the definition's verdict the field `solved`, to treat `tampered` as inside the definition rather than as an annotation, and to change the rule only by publishing a new definition line — never by re-tallying old rows as though they had always been scored that way.

### Point 6 · What the definition excludes

A definition is also a list of refusals, and this one is honest about what it refuses. It refuses to reward editing the tests: a changed hash scores as failure, the tampered flag is part of the outcome, and no exit code overrides it. It refuses to treat a timeout or a budget stop as "not attempted": those attempts stay in the denominator, counted as failures, so the pass rate cannot be inflated by discarding the expensive attempts or by shrinking the budget. It refuses to fold the stop class into the verdict: `final`, `step_limit`, `timeout`, `error`, `budget` and `blocked` are recorded on the row for whoever reads failure classes later, and the verdict stays binary. And it refuses to look at everything else — the diff's elegance, whether the fix generalises, whether the agent "understood" — because the definition measures what the command and the hash can see. That last refusal is not a defect to be patched: it is the boundary that makes the number reproducible, and it is why a report can carry a verdict without carrying a judgement.

Where the refusals go next is the rest of the book's plan. Chapter 13 keeps the attempt as the neutral record: one row, one command, one verdict, one stop class, untouched by whoever is arguing about it. Chapter 19 turns a task's intention into that command and that hash, and makes graders answer for their own definitions. Chapter 28 reads the stop class as a category in its own right — running out and being wrong become different failure classes. None of those chapters can repair a definition that was never written; that is why this one writes it first.

**Named failure mode — counting a limit stop as no attempt.** Symptom: timeouts and budget stops are dropped from the denominator, so the pass rate rises when the budget shrinks and looks best on the configuration that was starved. The fix is to keep every attempt in the denominator and record why it failed in the stop class — a verdict column and a cause column, never one column wearing two meanings.

## Self-check

1. Name the scale of each of these and say what arithmetic it rules out: a task id, a tier order, a time of day, a pass rate.
2. A row reports `exit_code: 0`, `tampered: true`, `solved: false`. Which field is the definition's verdict, and what would a reader who stopped at the exit code conclude?
3. An attempt ends `final` with a failing verdict; another is solved and ends `error`. What does each row tell you that the other cannot?

## How this chapter connects

This chapter hands chapter 5 one operational definition and one discipline: the same definition run twice produces different numbers, and that difference is the reliability question. Chapter 6 asks the next question up the chain — whether this indicator measures the construct it is named for — while the neutral record, the grader and the failure classes get their own chapters later (13, 19 and 28).

[^stevens1946]: Stevens, S. S. (1946). On the theory of scales of measurement. Science, 103(2684), 677-680. <https://doi.org/10.1126/science.103.2684.677>
