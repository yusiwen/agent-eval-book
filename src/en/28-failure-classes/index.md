<!-- status: done -->
<!-- evidence: M -->
<!-- lab: labs/28-failure-classes/lab28_kinds.py -->

# Chapter 28 — A Solved Count Cannot Tell You Why: Failure Classes

> **Thesis**: Two reports can print the same solved count and license opposite claims: a task scored unsolved because the run reached `final` and failed its tests is evidence about capability, while a task that ended at `timeout`, `step_limit` or `error` is a statement about the budget or the route — so a report that lists failed tasks without their defeat kind cannot say which sentence its failures support.
>
> **Deliverable**: the headroom command's transcript read class by class, a table of three kinds of unsolved task and the claim each one licenses, and the habit of printing the wrong-answer count next to every solved count.

## What this chapter is about

You have a report in front of you: one arm, some tasks solved, some not, a column that adds up. The sentence the table invites is about the arm — it solved this many of how many. Chapter 27 separated three kinds of flat table; this chapter takes the case that is not flat at all, where the arm failed some tasks, and asks the question a solved count cannot answer: what did the failed ones fail *at*?

Because there are two ways to arrive at "not solved" that look identical in the count and mean opposite things. A run reaches `final`, hands back code, and the withheld suite fails: the agent believed it was done, and was wrong. A run hits `step_limit`, or `timeout`, or the provider call comes back `error`: the loop was cut off before it made any claim about the work. The first is a fact about what this configuration can do; the second about the size of a budget or the health of a route. Put both under one minus sign and you have summed two different quantities and printed the total as one.

The companion calls the count that forces this question **headroom**: the tasks an arm did not solve in every repetition. The definition is deliberately narrow — headroom is not "tasks that look hard", it is tasks where this arm's repetitions fall short of a perfect record. This chapter reads two committed reports through that count and the kinds printed beside it: an m6 report on {{num:h6_total}} tasks where one arm has headroom of {{num:h6_headroom}}, and an m7 report where the headroom is {{num:m7_headroom_flash}} for one arm and {{num:m7_headroom_glm}} for the other. The split inside those numbers is the whole point: the second report's failures are mostly timeouts, the first report's are half wrong answers, and a solved count reports both as the same absence.

- [ ] A solved count cannot tell you why
- [ ] The m6 report, read by class
- [ ] One attempt per task: the n=1 case
- [ ] Reading a stop as a verdict
- [ ] The command that prints the kinds
- [ ] A starved agent has a success rate too

### Point 1 · A solved count cannot tell you why

A solved count is a subtraction, and the part being subtracted has internal structure. Three kinds of unsolved task sit inside it, and only one of them is about the model.

The three classes, and the column each is read from:

| Class of an unsolved task | What is in the record | What it says about | Licenses a capability claim? |
|---|---|---|---|
| wrong answer | reached `final`, and the suite failed | what the agent believed it had finished | yes — the only class that does |
| budget or harness defeat | `step_limit`, `timeout`, `budget`, `error` | the budget or the route, not the work | no — it reports a limit |
| never attempted | no stop recorded for the task | the harness never ran it | no — a gap in the run |

{{figure:18}}

Figure 18 lays those two columns out as a 2x2: only the wrong-answer cell is evidence about capability. The middle class is the hard one to keep separate, because chapter 13 already settled that a stop is not a verdict: `final` means the model answered, `error` means a provider call failed, and the two are opposite kinds of event. A class is therefore read from two columns together — the stop and the grade. An attempt that reached `final` with a failing suite is a wrong answer: the agent took a decision about its own work and the tests disagreed. An attempt that ended at `step_limit`, `timeout`, `budget` or `error` never produced that decision, so the only thing it measured is where the loop was cut off. A task with no stop at all was never attempted, and `heval headroom` prints its kinds as `unrecorded` rather than inventing one.

This is why headroom alone is a number and not a reason. A corpus whose unsolved tasks are all timeouts and a corpus whose unsolved tasks are all wrong answers can have the same headroom count; the first was starved, the second was defeated, and only the second licenses the sentence "the arm cannot do this". A floor on headroom answers "is there room in the corpus for the arms to disagree"; it does not answer "what does the room consist of". Both halves have to be printed.

**Named failure mode — the difficulty list.** Symptom: an arm's unsolved tasks are quoted as "the tasks this model cannot do", and every task in the list stopped at `step_limit` or `timeout`. The fix is to print the defeat kind beside each task before the list is quoted, and to count only tasks that reached `final` with a failing suite as things the arm "could not do".

### Point 2 · The m6 report, read by class

The m6 report is `reports/m6-2026-11-21/merged.json` in the companion checkout: one arm, `flash`, on tinycode, {{num:h6_total}} tasks, with no configured step budget (the `max_steps` field is null). It answered a corpus question — are there at least a few tasks that defeat the reference arm — and the headroom report answered: {{num:h6_total}} tasks, {{num:h6_headroom}} of them unsolved in at least one repetition, which clears the floor.

Read the classes now. The five headroom tasks were defeated by `error`, `final` and `step_limit` — all three values appear among their attempts. The command's next two lines split them:

- {{num:h6_wrong}} were answered wrongly: `coupled-api`, `expr-eval`, `hook-timeout`.
- {{num:h6_budget}} were defeated by a budget or harness failure alone: `root-threading`, `run-compaction`.

The split is mechanical, and it is worth knowing the rule because it explains the edge cases. A task counts as a wrong answer when any of its stops is `final`, and as a budget defeat alone when every stop on it is an early stop. So `coupled-api` and `expr-eval` each have an `error` attempt and a `final` attempt: as a task, each is filed with the wrong answers — and that filing is generous. In both, the `final` attempt passed and the failed attempt was the `error`, so the tool's `{{num:h6_wrong}} were answered wrongly` is a screen, not a measurement; only `hook-timeout` reached `final` on a failing suite. The stop column beside the count is what decides.

Only the wrong-answer class is evidence about capability. The other two say the agent ran out: one of a budget, one of a healthy route. The m6 project note adds the other direction: until this report every failure the project had recorded was `step_limit` or `error`, so the corpus had measured endurance, not understanding. For the first time the headroom set contains a task that reached `final` on a failing suite — `hook-timeout`, the one row a capability claim would rest on.

**Named failure mode — the headroom floor as a capability certificate.** Symptom: the report passes its floor and prints `enough` beside the arm, someone quotes the arm as "capable on the hard band", and every failed task on that band ended in `timeout`. The fix is to read the kinds paragraph before the verdict column, and to quote the wrong-answer count, not the headroom count.

### Point 3 · One attempt per task: the n=1 case

The m7 report is a cross-vendor corpus of Go exercises, two arms driven through the same tinycode binary, one attempt per task. Without a second repetition, every failure is exactly one failed attempt, and the class on that attempt is the only second reading the record contains.

`flash` solved {{num:m7_flash_solved}}, which leaves headroom of {{num:m7_headroom_flash}} — the arm reports `too saturated` and there is nothing left in the corpus to compare. `glm` solved {{num:m7_glm_solved}}, with headroom of {{num:m7_headroom_glm}}: {{num:m7_headroom_tasks}}. One of those reached `final` with a failing suite — {{num:h7_wrong}} wrong answer, the only one in the corpus — and the other two were cut off at `timeout`. Read the class line and the raw stop column together: `glm`'s stops are `{{num:m7_glm_stop}}`, and `flash`'s one non-final stop is `{{num:m7_flash_stop}}`, printed on an arm that solved every task.

That last detail is the chapter's sharpest small fact. A stop records how the loop ended, not whether the work was right: `flash`'s error belongs to a call, while the work in its copy passed the suite, and the solved count never shows it. The same blindness runs the other way: `glm`'s row prints three missing tasks, which reads as a capability gap, while the class line says two of the three are statements about the wall-clock budget and only one is a wrong answer. A solved count hides the error in the perfect row and hides the timeout in the imperfect one.

The n=1 design makes this sharper, not softer. With one attempt per task there is no repetition to average and no agreement figure to lean on, so calling a time-out "an unstable task" is not available: the row's class is what the row is. The m6 reading does not transfer unchanged either — there a task could show `error` on one repetition and `final` on another; here each task has one event, so the record cannot tell an unstable task from a hard one. The failure class is all it can tell.

**Named failure mode — the perfect row.** Symptom: an arm prints every task solved and the stop column is not read, so the single `error` on an attempt that still solved is invisible; a later run on the same route fails one task and the change is blamed on the task. The fix is to print the stop distribution beside the solved count, including when the count is full.

### Point 4 · Reading a stop as a verdict

Chapter 13 established the rule that gets broken here: how an attempt ended and whether it passed are two columns from two sources. `final` and `error` are opposite kinds of event. A run that ended `error` produced no answer at all, and its step count is the length of a story that was cut off; a run that ended `final` produced an answer that may be wrong. Under the column "not solved" they are indistinguishable, which is exactly how a budget stop becomes a capability verdict.

The project's own milestone record shows what the correct reading looks like. PLAN M4 sums its failures in one line: `{{num:plan_m4_failed}}`, `{{num:plan_m4_zero_wrong}}`. Both halves are needed. The failures were a step limit hit under a budget nobody had chosen and provider errors, so no attempt produced a wrong fix; a reader who stopped at the failure count would have scored a budget and a broken call as the configuration failing to fix the task three times. The failure rate has the same value whichever class the failures fell into, so it cannot be the column that tells you whether the arm was wrong. The class column is.

The rule in one line: a failure count counts events, a failure class counts reasons. A report is read correctly when it says how many tasks were solved and then, for the rest, how many were wrong answers, how many were budget or harness defeats and how many were never attempted — and when the sentence about capability is written only from the first of those numbers. That shape is also what makes two arms comparable: measured under the same budget they can be compared on wrong-answer counts; when one was starved and the other was not, their failure counts are not the same quantity.

**Named failure mode — the failure rate as a capability verdict.** Symptom: a reader divides unsolved by total, calls the result the "failure rate", and ranks arms by it while one arm's failures are all `step_limit` and the other's are all `final`. The fix is to report unsolved tasks by class, and to compare wrong-answer counts only between arms measured under the same budget and the same route conditions.

What this chapter does not prove: that the classes decide whether a task was solvable, or that `error` is always a harness fault — the m7 `flash` row shows an `error` on an attempt that passed, and nothing in the class list says which error is a route and which a task.

### Point 5 · The command that prints the kinds

Reading a report by class is one command, run from the companion checkout:

```bash
python3 -m heval headroom reports/m6-2026-11-21/merged.json
```

```
Headroom: tasks the arm did not solve in every repetition. The floor shown is **3**; report only — see `readiness()` for the gate.

| Arm | Headroom | Total | Verdict |
| --- | --- | --- | --- |
| `flash` | 5 | 15 | enough |

`flash` headroom tasks: `coupled-api`, `expr-eval`, `hook-timeout`, `root-threading`, `run-compaction` — defeated by error, final, step_limit.

  Of those, 2 were defeated by a budget or a harness failure alone (`root-threading`, `run-compaction`): the agent ran out, which is a statement about the budget.

  **3 were answered wrongly** (`coupled-api`, `expr-eval`, `hook-timeout`): the run reached `final`, so the agent believed it was done. That is the only failure class that is evidence about capability rather than about a limit.
```

Read the last two paragraphs, not the table. They are the part that does the work: the first names the tasks defeated by a budget or a harness failure alone and says what that is a statement about; the second names the tasks that were answered wrongly and says what makes them the only evidence about capability. The command has already done the split the previous points did by hand — it took the headroom tasks from the task rows, collected the stop values that appear on them, and printed both lists with a sentence saying what each list licenses.

Two things about the output's shape. The verdict column is a floor verdict, not a gate: the header line calls the floor report-only and points at `readiness()`, because the gate that refuses a run is the task count (chapter 23). And the classifier is literal: a wrong answer needs `final` among its stops, a budget defeat needs every stop early, and a task whose stops are empty prints as unrecorded. The lab wrapper `labs/28-failure-classes/lab28_kinds.py` runs the same command on the m6 and m7 reports and exits non-zero if any printed line is missing.

**Named failure mode — the transcript read only for the table.** Symptom: the headroom table is quoted, the two indented paragraphs under it are skipped, and the arm is described by the number in its row. The fix is to read to the end of the block: the last two paragraphs are where the count is turned into a reason.

### Point 6 · A starved agent has a success rate too

Here is the counter-example that fixes the rule, and this project ran it: m4's first pass set `max_steps: 40` in both arm files; the only task with headroom ended at `step_limit` instead of `final`, and the solved count fell with the budget while the model was unchanged (chapter 27, Point 3). Raise the budget instead and the same configuration improves on the solved column without learning anything. That is what it means to say that scoring a budget stop as a failure reports the success rate of a starved agent. The arithmetic is not wrong; the quantity it measures moved with the budget. The headroom report avoids that by printing, next to the count, how each task was defeated: the m6 report clears its floor with {{num:h6_headroom}} of {{num:h6_total}}, and its class line splits those into {{num:h6_wrong}} wrong answers and {{num:h6_budget}} budget defeats. A report that stopped at the number would hand you a count and leave you to supply the meaning.

The class line cuts both ways, and the second direction is the one readers forget. A corpus whose headroom tasks are all wrong answers says more about capability than one whose headroom tasks are all timeouts — but it also says the budget was not binding on that band, which is what makes a wrong answer a fair test. An arm allowed to finish and still wrong is informative; an arm cut off is evidence about the limit it hit. The wrong-answer count is the numerator of the only capability claim available, and the budget-defeat count says whether the denominator was generous enough for that claim to mean anything.

**Named failure mode — a solved count cannot tell you why.** Symptom: a report lists failed tasks with no defeat kind, or prints a headroom number without the paragraph that names the kinds, and every reader supplies their own explanation from the count. The fix is to print the class next to every solved count, to read the wrong-answer count as the capability evidence, and to read the budget-defeat count as a statement about the limit it names.

## Self-check

1. One arm has {{num:h6_headroom}} headroom tasks out of {{num:h6_total}}, of which the command files {{num:h6_wrong}} with wrong answers and {{num:h6_budget}} as budget defeats. Reading the stop column, only one of the three wrong-answer filings reached `final` on a failing suite. Which sentence about the model do those numbers support, and which one do they not?
2. `flash` solved {{num:m7_flash_solved}} and its stop column reports `{{num:m7_flash_stop}}`. Is that row evidence the model is perfect, and what does the `error` belong to?
3. PLAN M4 records `{{num:plan_m4_failed}}` and `{{num:plan_m4_zero_wrong}}`. What would a failure-rate reader have concluded, and which column would have stopped them?

## How this chapter connects

The concept being handed forward is the record's independence of stop and grade: chapter 29 takes the same rows and asks whose latency the wall clock is, and the stop classes of chapter 13 decide whether a slow row was the model thinking or the budget running out. The six dimensions of chapter 20 are where a failure class has to be reported as a dimension rather than a footnote, and the three kinds of flat in chapter 27 are what this chapter assumed a table was not.
