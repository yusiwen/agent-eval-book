<!-- status: review -->
<!-- evidence: M -->
<!-- lab: labs/30-audit-an-evaluation/NO_CODE.md -->

# Chapter 30 — Audit an Evaluation, and Refuse Three Sentences

> **Thesis**: Six checks applied to one report find what the evaluation did not measure, and from those findings alone three sentences can be refused — silence in a report is a finding, not a blank.
>
> **Deliverable**: a verdict table with six rows (pass, fail, or not stated, each with the line that decides it), the sentences you may refuse from that table, and the one thing that would make each of them admissible.

## What this chapter is about

A conclusion arrives before the report does, and usually without it. "Our harness is {{num:outline_harness_87}} accurate." "Model A beats model B." "Just run more tasks and it'll be accurate." Each is a sentence with a rate or a winner or a plan in it, and each was said by someone who did run something. The audit in this chapter is not an accusation. It is six questions that a reader holding only the document can ask, each answered pass, fail, or not stated, and each with one line of the report quoted as the reason.

Six questions, not sixty. Each one comes from a chapter of this book where it was derived: the object from chapters 11 and 12, the unit from 13 and 16, the budget from 18, the grader from 4 and 19, the statistic from 8, 10 and 17, the scope from 6, 23 and 24. The list is the book's own table of contents read as a checklist, and that is deliberate: a check you cannot trace back to a derivation is only an opinion about reports.

The three-valued verdict is the part that takes a chapter to get used to. A pass is a quoted line; a fail is a quoted line plus the rule it breaks; **not stated** is the absence of a line, written down with its location. An audit that comes back with four not-stated rows has not failed to audit — it has found four things the evaluation did not measure, which is the most common result and the most useful one, because a gap someone can name is a gap someone can close.

This chapter has no program. Its exercise is on paper and lives in `labs/30-audit-an-evaluation/NO_CODE.md`: take one committed report from the companion repository `agent-harness-eval` (m4 or m7 will do), run the six checks against it, and record the verdicts with their deciding lines.

- [ ] The six checks
- [ ] What the checks return
- [ ] The three sentences to refuse
- [ ] The paper exercise: six verdicts
- [ ] Refusal is not rejection
- [ ] The sentence with no triple

### Point 1 · The six checks

A check is a question plus a way to answer it out of the report alone. Anything that needs a second document, a conversation with the author, or a re-run is not a check yet — it is homework.

| Check | The question it asks | What decides it: pass / fail / not stated | From |
|---|---|---|---|
| Object | Does the report name the configuration it measured — model × harness × task family × budget — or does it claim a model? | pass: all four printed for every row; fail: a claim about one of them with another missing, or a setting that differs between two passes with no line saying so; not stated: no header names the object at all | ch 11, 12 |
| Unit | Is the denominator the task, and are solved, pass rate and agreement kept apart? | pass: three named columns, each with its denominator; fail: two of them under one name, or attempts counted as evidence; not stated: a single "accuracy" and no denominator | ch 13, 16 |
| Budget | Is the budget pinned, and diffed against the reference the corpus was defined against? | pass: a budget field on each arm plus a `heval repro` line saying what differs from the reference; fail: a budget the reference does not name, with no diff printed; not stated: no budget appears anywhere | ch 18 |
| Grader | Is it a T0 grader where a test exists, tamper-checked, with judges calibrated? | pass: a command exit code, a tamper check with its verdict, a calibration rate against human labels; fail: a judge where a test exists, or a tamper check that never ran; not stated: the report does not say how a verdict was reached | ch 4, 19 |
| Statistic | Point estimate, interval and paired test, with the threshold printed — and cost beside effectiveness? | pass: all three plus the printed minimum discordant and a cost column on the same Pareto; fail: "beats" with no interval, or a p-value whose threshold is unprinted; not stated: one number per arm | ch 8, 10, 17 |
| Scope | Corpus version and its maintenance debt named; what the corpus could not resolve said in words; holdout and shortcuts addressed? | pass: a version, the limit in words and what was withheld; fail: a claim wider than the corpus the report names; not stated: no corpus section | ch 6, 23, 24 |

Look at what the third column does. Every row can be answered "not stated" without leaving the report: you look for the field, you find it absent, you quote the absence. "Budget: no budget field appears in either arm file" is as checkable as any number in the table, and it is a finding about the evaluation rather than a complaint about its author. One rule keeps the table honest — nothing is a pass on charity. A report that never contradicts a check has not passed it.

**Named failure mode — the charitable pass.** Symptom: six rows, five passes and one fail, where the passes were awarded because the report did not disagree with them; the report never mentioned the object and row 1 still says pass. The fix is to require a quoted line for every pass and to write the absence as the deciding line where no line exists.

### Point 2 · What the checks return

An audit does not have to be an opinion, because each check has a measured gap from this book to put beside it. These are the sizes of the things a silent report leaves out.

| What the report was silent about | The gap this book measured | From |
|---|---|---|
| the harness inside the object | swapping the harness moves a score by a median of {{num:ev_drift_median}}, and a table with one row per model hides exactly that | ch 11 |
| the budget | relaxing the limit moves the rate by {{num:ev_budget_gap}}, larger than most model differences this book compares | ch 18 |
| the grader | a single-LLM judge agrees with humans {{num:ev_judge_llm}} of the time, an agent judge {{num:ev_judge_agent}} — the instrument moves results by more than the effects in the table | ch 19 |
| the statistic | a paired test needs {{num:mcnemar_min_discordant}} discordant tasks at {{num:m4_s1_tasks}} to reach significance; m7 prints {{num:m7_p}} on {{num:m7_discordant}} discordances, m4 prints p = {{num:m4_paired_p}} on its split of {{num:m7_discordant}} | ch 1, 10, 27 |
| the corpus's resolving power | a realistic gap needs about {{num:m4_twenty_tasks}} tasks before a paired test registers it | ch 23 |
| the axis the noise lives on | when the uncertainty is dominated by limited scaffold coverage, infinitely many similarly built tasks raise model-ranking reliability by at most {{num:ev_more_tasks_cap}} | ch 7 |

Read that as a list of what a number is missing, not as a list of defects. The report in front of you either has a harness column or it does not; {{num:ev_drift_median}} is why you care, the verdict table is what you found. Keeping the two apart is what stops an audit turning into a lecture about the book.

One row decides a sentence later. If the noise in a comparison comes from which scaffold the agent is running under, the tasks are not the noisy axis at all, and adding more of them cannot sharpen anything — that row is the arithmetic behind the third sentence.

**Named failure mode — the figure borrowed from another report.** Symptom: the audit cites {{num:ev_drift_median}} of harness drift as a finding about the report in hand, which contains no harness comparison and may have drifted by nothing. The fix is to keep this table as reasons to look, quote only lines from the report under audit, and keep the arithmetic that says whether its claim could have been seen apart from the findings.

### Point 3 · The three sentences to refuse

Three sentences recur in slides, memos and hallway conversations about evaluations. The fenced block below is a verbatim quote from the companion repository's `OUTLINE.md`, §9, keeping its two-space indent; it is not a paraphrase.

```text
  "our harness is 87% accurate"      (missing model / task / budget)
  "model A beats model B"            (missing the harness condition)
  "just run more tasks and it'll be accurate"
                                     (if the noise comes from scaffold coverage, tasks are the wrong axis)
```

Take them in order. The first has a number, a thing to attach it to, and no object: {{num:outline_harness_87}} of what, on which task family, under which budget, with which model inside the harness? A harness is not an entity with a rate; a configuration is (chapters 11 and 12). Read literally, the sentence is a claim about a product's quality, which is the one kind of claim this book has no measurement for at all.

The second names two models, one verb and no condition. "Beats" compares two configurations, so the condition is half of each side: same harness, same task family, same budget. If the harnesses differ, then the sentence is about the difference between harnesses and has to say that instead. Swap a scaffold and the score moves by a median of {{num:ev_drift_median}}; a sentence that does not name the scaffold is not telling you about the model.

The third is the most attractive, because it is about method and method is where readers feel expert. It promises that the axis being short is tasks. If the noise is sampling noise between tasks, more tasks is the right lever, and chapter 23 gives the number: about {{num:m4_twenty_tasks}} tasks for a realistic gap. If the noise is scaffold coverage, tasks are the wrong axis: infinitely many similarly built tasks raise model-ranking reliability by at most {{num:ev_more_tasks_cap}}. The sentence does not know which case it is in, so it can be right in at most one of them — and it has not printed the decomposition that would say which.

**Named failure mode — the objection instead of the refusal.** Symptom: the reader answers "which model?" and the conversation moves on to defending the rate, which is now quoted with a model added and still no budget. The fix is to refuse the sentence whole and hand back the slots it was missing in the order of the table — object, unit, budget — before discussing any value.

### Point 4 · The paper exercise: six verdicts

The exercise is `labs/30-audit-an-evaluation/NO_CODE.md`, and there is no program to run: the deliverable is a page you write. Pick one committed report — the companion's m4 or m7 will do — and fill in a row per check with the verdict and the deciding line. The deciding line is the work; the verdict is only its summary.

Two rows of one, to show the shape. The m4 first pass carried `max_steps: 40` in both arm files and the reference driver names no such field, so its Budget row is a **fail**: the line is quoted from each arm file and the rule broken is chapter 18's (a budget the reference does not name, with no `heval repro` diff naming it). Its Unit row is a **pass**: `report.md` prints solved, pass rate and agreement as three named columns. The m7 pairing passes Statistic on a line it volunteers — "exact McNemar needs 6 before an all-one-way split reaches p < 0.05" — and is not stated on Budget. Three rows, two verdicts, none awarded on charity.

| Verdict | What the deciding line looks like |
|---|---|
| pass | a line quoted from the report: the arm's budget field, the paired verdict printed with its threshold, the tamper-check verdict |
| fail | a line plus the rule it breaks: the arm file sets a step budget the reference does not name, and the repro line names no such field |
| not stated | the absence, located: no budget field in either arm file; `report.md` has no budget row |

The most common verdict is not stated, and saying so out loud matters more than it sounds. Readers trained on reviews treat an audit's empty rows as items the auditor could not assess, which would make the exercise a test of the auditor rather than of the report. The opposite is true: "the report never states a budget" is a complete, checkable finding about the report, and it is the finding that turns into a sentence you can refuse. A report with four not-stated rows can support almost no conclusion, and you can say which four things are missing.

Finish by writing, from the table, which of the three sentences you can refuse for that report and which you cannot. Some audits end with all three refused, some with none: an audit of m7 that finds a pinned budget, a T0 grader and a printed threshold can refuse none of them, and that is a clean report rather than a failed exercise. What must not happen is a table of empty cells. An audit nobody can disagree with is not an audit.

**Named failure mode — the blank left blank.** Symptom: cells marked with a dash, or left empty, where the report said nothing, so the reader cannot tell "no field found" from "not looked at". The fix is to write `not stated` and quote the absence with its location — the file, the section, and the field you looked for.

### Point 5 · Refusal is not rejection

Refusing a sentence is not calling it false. A refused sentence has not said enough to be true or false yet, and the refusal is useful only if it arrives with the thing that would make the sentence admissible. Each of the three has its own form.

For the first, it is the triple: **model × task family × budget**, with the harness named beside them and the number given its denominator and interval. A sentence that names the harness, the model inside it, the task family and the budget, and prints what it divided by, is an ugly sentence and an admissible one. The rate is not the problem; the missing triple is.

For the second, it is the matrix: the two models crossed with the harness conditions being compared, so the claim names the condition it holds under. "Model A beats model B on this harness at this budget, paired by task, with the threshold printed" is admissible in a way that "model A beats model B" never is. If the harness changed too, the matrix is what shows which factor moved.

For the third, it is the variance axis: a decomposition saying where the noise lives. If most of it is between tasks, more tasks is the right lever and chapter 23 says how many. If most of it is scaffold coverage, the lever belongs to the scaffold and the task count will not move the answer. A sentence about method can only be assessed by the axis it names.

There is a symmetry here worth keeping. The audit refuses a sentence because the report did not print something; the report refuses its own conclusion when it printed a threshold the result failed. A report that cannot print its threshold cannot refuse anything: its "indistinguishable" is as unfalsifiable as anyone's "beats", and the audit's finding becomes that the report has no bar at all. That is why the statistic row asks for the printed minimum discordant and not only for a p-value.

**Named failure mode — the threshold that is not printed.** Symptom: a report calls two arms "not significantly different" and prints no p-value, no interval and no minimum discordant, so no result could have made it say otherwise; the reader is asked to trust the silence. The fix is to demand the threshold beside every verdict and to record its absence as not stated, which is a finding about the report rather than about the result.

What this chapter does not prove is that a report passing all six rows measured the right thing: the checks read what the document prints, so a report that pins a budget can still have burned it on the wrong task family, and a tamper check that ran does not show the suite tests the construct.

### Point 6 · The sentence with no triple

Here is the counter-example the chapter is named for, written the way it arrives:

> "Our harness is {{num:outline_harness_87}} accurate and beats the baseline, and we've already queued the next batch of tasks to tighten it up."

Four claims in one breath: a rate, a comparison, a plan, and the implication that the rate belongs to a product. Audited with the six checks, the rows read: Object not stated (the sentence names a harness and no model, no task family, no budget); Unit not stated ({{num:outline_harness_87}} of what, over which denominator); Budget not stated; Grader not stated; Statistic not stated (no interval, no paired test, no threshold); Scope not stated (no corpus, no version). Six rows of not stated is not a weak audit. It is the finding — and notice that the three sentences are this one sentence printed three ways: the first is the rate alone, the second the comparison alone, the third the plan alone.

The audit's answer is three refusals and one list of what to print. Not "I doubt your number" — the number may be perfectly measured — but "this sentence names no object, no unit and no budget, so it cannot be true or false yet; print the triple, the matrix and the variance axis and it becomes a claim a test can fail." A refusal that arrives with an admissibility list is a service. A refusal without one is just an argument.

**Named failure mode — the sentence with no triple.** Symptom: a conclusion with no model, harness or budget attached, in a slide, a README, a cover email or a chat message; the audit asks which model and the answer is a different number. The fix is to run the six checks, print the verdict table with its six deciding lines, refuse the sentence, and name what would make it admissible.

## Self-check

1. A report prints solved, pass rate and agreement as three columns but never states a budget. Which verdict does the budget row get, and what is the deciding line?
2. "Model A beats model B" is refused. Name the matrix and the condition it must print.
3. Why can a report that prints no threshold not refuse its own result, and which check catches that?

## How this chapter connects

The concept handed off is admissibility: the six checks do not end an argument, they state what a sentence would need before it could be true. Chapter 2 puts the reports this audit reads within reach on your own machine, chapter 21 has you write the claim before the run so the audit has something falsifiable to check, and chapter 27 separates the three meanings of a flat table that the statistic row asks about. Chapter 31 takes the same six checks to agent shapes this book has not measured — agents whose tasks have no exit code — which is where the grader row meets its hardest case.
