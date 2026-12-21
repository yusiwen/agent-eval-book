<!-- status: done -->
<!-- evidence: M -->
<!-- lab: labs/27-three-kinds-of-flat/lab27_flat.py -->

# Chapter 27 — Flat Has Three Meanings

> **Thesis**: a flat table can mean that there is no difference, that the corpus could not have said otherwise, or that the configuration was broken — three findings with three different next actions — and a report that cannot tell them apart is wrong in both directions; the paired verdict prints both of the first two sentences because they are different claims.
>
> **Deliverable**: a three-row reading of any flat chart, the six printed fields a report must carry for a reader to choose a row, and the margin it cannot print for you.

## What this chapter is about

Every flat table in this book arrived with the same two shapes: two rows, a solved count each, and a difference small enough to be nothing. Chapter 1 recomputed one from its rows, chapter 10 derived the disagreements a paired test needs before it moves, chapter 21 had you write the flat-result sentence before the run. None of this settles what the chart means: it prints two counts and a difference, and the sentence attached to them belongs to whoever holds it.

The same two rows can be three findings. The arms may be the same on the axes measured. The corpus may be too small or too saturated to say anything — a fact about the design. Or the configuration may have been broken: a run that was not the experiment its label claims, flat because the experiment never ran. A reader who cannot tell them apart is wrong in both directions, declaring a tie the test cannot support or discarding a measurement the corpus supports, and a flat chart printed without its reading licenses nothing, not even the modest sentence.

The chapter takes them in the order a report makes them visible: a command that prints two verdict sentences for one run, an earlier flat result carrying the third meaning in its history, and a second command that refuses a comparison outright.

- [ ] Three meanings of a flat table
- [ ] The verdict paragraph prints two sentences
- [ ] The m4 flatness and the third meaning
- [ ] `{{num:paired_not_comparable}}` is an answer
- [ ] What a report must print
- [ ] Counter-example: the verdict that printed one sentence

### Point 1 · Three meanings of a flat table

Put the three candidates side by side before reading any report: the flat sentence reads the same in all three, and only the fields around it differ.

| Meaning | How it reads in a report | What it licenses | Evidence that separates it |
|---|---|---|---|
| No difference | the two arms agree, and the sentence is defended with a margin and a test built to detect equivalence | a claim about the models, scoped to these axes at this budget | an equivalence margin declared before the data and a test for it; a non-significant paired test can supply neither |
| The corpus could not have said otherwise | a verdict of indistinguishable beside a discordant count below the threshold | a statement about the design: this many tasks, this grader, this budget could not separate these arms | the discordant count against the threshold, the interval, the task count |
| The configuration was broken | the run was never the experiment it is labelled; the chart is flat because a setting nobody chose changed the input | nothing about either model: the numbers belong to another configuration wearing the same name | the settings diff against the reference and the stop class of every attempt |

{{figure:17}}

The rows are three questions about one chart. Figure 17 draws the order to ask them in: settings diff, discordant count, margin. The first is a claim about the models — they agreed on these tasks, on the axes measured — and nobody reads it off a non-significant test, which detects a difference rather than certifying absence; equivalence needs a margin declared first and a test built to detect a departure from it, which is why chapter 21 writes that sentence before the data. The middle row is a claim about the measurement, the only one of the three a paired test can print about itself, and only if it prints its inputs. The third is a claim about identity: a score belongs to a configuration, so a field differing from the reference makes the numbers the property of a configuration nobody named.

A flat chart is silent on all three. Its columns are solved counts, pass rates and medians; the setting that broke a run is not a column, and the disagreements a corpus would have needed are not a column either. So a flat chart without a reading licenses nothing: "no difference" is the default sentence a reader supplies, and it is the one row neither flat report here supports. The default costs both ways — a corpus that could not see is filed as a tie and the question closes, and a run that was never the labelled experiment is filed as a tie too, entering a configuration bug as a property of two models.

**Named failure mode — a flat chart given a subject before the candidates are listed.** Symptom: the sentence under the table says the models are equivalent, and the paragraph names neither the discordant count, nor the threshold, nor any setting. The fix is to write the three candidates down — this table will do — and to make every flat sentence say which row it claims and which field puts it there.

### Point 2 · The verdict paragraph prints two sentences

The companion's `heval paired` command compares two single-arm files task by task — here the two files of the m7 matrix, the cross-vendor pair whose p-value chapter 10 quoted. Both tests resample tasks: a task that passes once and fails once is one disagreement, not a distribution.

```bash
python3 -m heval paired reports/m7-2026-11-24/arm-flash.json reports/m7-2026-11-24/arm-glm.json
```

```
# Paired comparison

`flash` against `glm`, paired by task. Both tests resample **tasks**: repetitions of one task are correlated, so resampling attempts would report an interval narrower than the data supports.

- tasks in common: **16**

## Verdict

**Indistinguishable.** The 95% interval on the pass-rate difference contains zero, so this data does not say one arm is better than the other — which is a statement about the corpus as much as about the arms.

**And it could not have said otherwise**: 3 task(s) disagreed, and exact McNemar needs 6 before an all-one-way split reaches p < 0.05. This corpus is too small for the question, not the models too close.

| Test | Statistic | Reading |
| --- | --- | --- |
| Pass-rate difference | +0.188 | 95% interval [+0.000, +0.375], 16 tasks |
| McNemar (exact) | p = 0.250 | 3 task(s) `flash` solved alone, 0 `glm` |
```

Read it in the order printed. Task count first: {{num:paired_m7_tasks}} tasks in common, under a note naming the resampling unit. Then **Indistinguishable** with its reason, the interval containing zero. Then a second bold sentence with a different subject: **And it could not have said otherwise** — {{num:m7_discordant}} tasks disagreed, exact McNemar needs {{num:m7_needed}} before an all-one-way split reaches p < 0.05, and the split was as lopsided as {{num:m7_discordant}} tasks can be, all of them leaning to `flash`. The table prints the pass-rate difference with its interval {{num:m7_diff_interval}} over {{num:paired_m7_tasks}} tasks, and the exact test at {{num:m7_p}}.

The two sentences are printed together because both are true of one run and they are not the same claim. The first answers the comparison: on these tasks, at this budget, this test did not find the arms apart. The second answers the design: the most lopsided split this many disagreements can produce is still above the line, so the run carried a ceiling under 0.05 no outcome could lift. A report with only the first leaves the second to be inferred from habit; one with only the second hides the verdict. Each carries its own next move: the first says look at another axis, cost or latency; the second says buy more tasks or a harder band.

**Named failure mode — a verdict quoted by its boldest word.** Symptom: a summary or a slide carries "Indistinguishable" and the sentence after it does not survive the copy, so the next reader writes "no difference" because nothing in the quotation says otherwise. The fix is to quote the paragraph rather than its first word, and when compression is unavoidable to keep the discordant count, the threshold, the interval and the task count.

### Point 3 · The m4 flatness and the third meaning

The same repository's earlier matrix is flat in a different shape — the extreme case of the second sentence. Paired by task over {{num:m4_s1_tasks}} tasks, `flash` against `local`: {{num:m4_paired_p}}, a pass-rate difference of {{num:m4_paired_diff}}, a 95% interval of {{num:m4_paired_interval}}. At that p the two-sided test found the most ordinary split available; read alone, it is the middle row of Point 1's table once more.

The third row came from the same project, one pass earlier: a grid that came back flat with both arms at the same solved count, and both arm files carrying a field the reference driver — the one the corpus was defined against — never sets: `max_steps: 40`. Under that budget the one task with headroom ended at `step_limit`; with the field removed, the same model finished the task and the attempt ended at `final`. No column of the report shows that field. It surfaced through the check chapter 9 makes you run: `heval repro` diffs a run's settings against a reference and prints the fields that differ before any outcome.

A report that cannot show stop classes and settings cannot see that its flatness is an artifact. Every column agrees: two arms, a small difference, an interval over zero. The fields that separate artifact from corpus live outside the verdict paragraph — the settings diff, and the stop class of each attempt. The post-fix report is flat again, honestly this time ({{num:m4_paired_p}}, {{num:m4_paired_diff}}, {{num:m4_paired_interval}}): the middle meaning, earned by removing the third. Two flat tables from one project, one shape, two findings, told apart only by evidence neither table contains.

**Named failure mode — an unexamined setting produces the flatness.** Symptom: two arm files differing on the model carry the same extra field the reference never sets; the one task with headroom ends at `step_limit`, and removing the field on the same model ends it at `final`. The fix is to diff the settings against the reference before reading the verdict, and to print each attempt's stop class beside it.

### Point 4 · `{{num:paired_not_comparable}}` is an answer

`heval compare` answers one kind of question and states its precondition aloud. A score belongs to a configuration, so the command aligns two reports by configuration name — the same arm before and after — and applies a rule fixed before the data: regressed when the baseline solved a task in every attempt and this run in none, improved the mirror, everything else inconclusive. On two reports sharing no configuration name it prints this:

```bash
python3 -m heval compare reports/m4-2026-11-21/report.json reports/m5-2026-11-22/merged.json
```

```
# Comparison

Rule, fixed before the data: a task is regressed when the baseline solved it in every attempt and this run solved it in none; improved is the mirror; everything else is inconclusive.

**Not comparable**: the two reports share no configuration.
```

`{{num:paired_not_comparable}}`: the two reports share no configuration. They are the m4 matrix of chapter 1 and the m5 two-harness matrix of chapter 26, whose arm names come from different experiments; no row of one is a before or an after of a row of the other. The command was asked whether configuration X moved between these runs, and there is no X, so it declines rather than define one by guessing. A report printing a number here would have chosen a unit — sums over arms, rows matched on the model name — and every number in it would carry a unit nobody wrote down.

| Comparison question | Command | The answer printed |
|---|---|---|
| Did this configuration regress between two runs of it? | `heval compare before.json after.json` | the per-task rule applied to shared tasks — or `{{num:paired_not_comparable}}` when no configuration name is shared |
| Is arm A better than arm B on one corpus? | `heval paired arm-a.json arm-b.json` | the verdict paragraph and both sentences; {{num:paired_m7_tasks}} tasks in common in the m7 pair |
| Does this run's configuration match the reference? | `heval repro this.json --reference reference.json` | the settings that differ, or a clean reproducibility report (chapter 9) |

Each command answers one question and refuses the other two: `compare` requires a shared configuration name, `paired` knows nothing of before and after, `repro` ranks nothing and prints settings only. The refusals are the specification; where a report bends one into a number, the bend is where a flat result or a difference loses its subject.

**Named failure mode — a refusal patched into an answer.** Symptom: `{{num:paired_not_comparable}}` appears and somebody adds a fallback comparing on the model name or on totals, so the report prints a quantity whose unit is undefined. The fix is to read the refusal as a precondition and either supply it by comparing one configuration across two runs, or switch to `paired`, which is a different question rather than a workaround.

### Point 5 · What a report must print

A flat verdict needs six printed fields to place it in one of Point 1's rows — four a paired paragraph carries, two it does not — and a seventh that is not a printed field at all: a margin declared before the data, which is what separates the first row from the second.

| Finding | Fields a reader must see | What the row collapses into without them |
|---|---|---|
| No difference | a margin declared before the data, and a test that can detect equivalence | "not significant", indistinguishable from the middle row |
| The corpus could not have said otherwise | discordant tasks, the threshold, the interval, the task count | "no difference", because a p-value alone has neither a floor nor a width |
| The configuration was broken | the settings diff against the reference, the stop class of every attempt | unreadable: the test computes a verdict from an input it cannot audit |

The discordant count ({{num:m7_discordant}}) says how much room the test had: p is a function of that count and of how the disagreements split between the two arms — all one way is the cheapest case — which is why chapter 10 lets you recompute it by hand from the two counts behind the split. The threshold ({{num:m7_needed}}) says what the count had to reach before the test could move, printed next to the verdict rather than looked up. The interval ({{num:m7_diff_interval}}) says which range of true differences the data admits. The task count ({{num:paired_m7_tasks}}) bounds the rest: an interval over that many tasks shrinks by buying tasks, never by adding repetitions.

The settings diff puts a run in the third row: a report printing every setting that reached the agent, and every field differing from the reference, cannot be read as a flat result of an experiment it was not. The stop class per attempt is the second edge of the same defect: a task ending at `step_limit` and one ending at `final` with a failing suite both count as unsolved, and only the stop class says whether the budget was measured or the task. Neither belongs in the verdict paragraph, and no verdict paragraph replaces either.

That is the division of labour the lab reads: `paired` prints the first four in the verdict, `compare` the refusal, `repro` the settings diff, and the per-attempt rows the stop class. No single command prints all six, which is why a report assembled from one is easy to misread.

**Named failure mode — a flat report with no stop-class column.** Symptom: rows are rolled up by arm, no column says how an attempt ended, and an attempt that ran out of budget is recorded identically to one that answered wrongly. The fix is to print the stop class next to the verdict and carry the settings diff with the report, so a flat row can be audited instead of trusted.

### Point 6 · Counter-example: the verdict that printed one sentence

The counter-example is easy to state and was nearly this project's result: a flat chart called "no difference" without asking whether the test could speak. The m7 paragraph prints four of the six fields, in words and in a table; the m4 paired paragraph prints only the first sentence — {{num:m4_s1_tasks}} tasks, p = 1.000, `1 task(s) flash solved alone, 2 local` — with no threshold line and no "could not have said otherwise" beside it. A reader who keeps only *indistinguishable* has removed the fields saying which row of Point 1 the finding sits in, and the next reader supplies the subject from expectation.

The misreadings run both ways. In one direction the middle finding is read as the first — the models are equal — promoting a statement about a design with a ceiling under 0.05 into a claim about the world. In the other the third is read as the middle: a broken configuration recorded as "too small a corpus" sends the next run to buy tasks for a setting bug, and an honest flat result recorded as "the run was broken" discards a measurement the corpus supports. Both mistakes are invisible in the chart, because the chart is flat either way.

The m4 history is the cleanest small example: one project produced two of the three with one vocabulary. The first pass was flat, and a reader keeping only "indistinguishable" would have written "no difference" about {{num:m4_s1_tasks}} tasks whose arm files both carried `max_steps: 40`. The third meaning — and only the settings diff and the stop classes say so.

**Named failure mode — a flat verdict printing only one of its two sentences.** Symptom: the report says "indistinguishable" with no discordant count, no threshold and no interval beside it, so nothing tells a reader whether the corpus was unable to speak or the arms were in fact close. The fix is to print the discordant count, the threshold, the interval and the task count beside the verdict; a reader who can see the count against the threshold cannot mistake the finding for a tie.

The chapter's program runs both commands and checks that those fields are still printed:

```bash
python3 labs/27-three-kinds-of-flat/lab27_flat.py
```

```
  - tasks in common: **16**
  **Indistinguishable.** The 95% interval on the pass-rate difference contains zero, so this data does not say one arm is better than the other — which is a statement about the corpus as much as about the arms.
  **And it could not have said otherwise**: 3 task(s) disagreed, and exact McNemar needs 6 before an all-one-way split reaches p < 0.05. This corpus is too small for the question, not the models too close.
  | Pass-rate difference | +0.188 | 95% interval [+0.000, +0.375], 16 tasks |
  | McNemar (exact) | p = 0.250 | 3 task(s) `flash` solved alone, 0 `glm` |
  **Not comparable**: the two reports share no configuration.
lab27: ok
```

It keeps the lines that carry the counts and exits non-zero if any is missing: the task count, the second bold sentence, the threshold, the p-value, the interval or the refusal. It reads no number as a finding; it checks that a report still prints the fields that let a reader pick a row.

What this chapter does not prove: that the six fields make a flat verdict right, or that the three rows exhaust the readings — they let a reader name which row the report is in and refuse the fourth, unargued sentence.

## Self-check

1. {{num:paired_m7_tasks}} tasks in common, {{num:m7_discordant}} discordant all one way, {{num:m7_p}}. A colleague writes "the models are the same on this task set." Which of the three meanings did they claim, and which does the paragraph support?
2. The m4 report prints {{num:m4_paired_p}}, a difference of {{num:m4_paired_diff}} and an interval of {{num:m4_paired_interval}}. Which field would you ask for before deciding whether the flatness is about the corpus or about the run, and which command prints it?
3. `heval compare` returns `{{num:paired_not_comparable}}` on two reports. Why is that correct, and which command would answer the question you probably meant?

## How this chapter connects

Chapter 9 owns the command that prised the third meaning open: `heval repro` diffs a run's settings against a reference, and chapter 18 extends that to the budget, where a setting is the specification. Chapter 10 derives the threshold printed beside the verdict, and chapter 21 makes you write the second sentence — the corpus could not have said otherwise — before the run. The concept handed to chapter 28 is the stop-class column, the field that turns a zero into a failure class; chapter 30 turns the three rows and six fields into an audit.
