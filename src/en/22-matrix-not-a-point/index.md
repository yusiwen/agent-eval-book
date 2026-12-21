<!-- status: review -->
<!-- evidence: M -->
<!-- lab: labs/22-matrix-not-a-point/lab22_matrix.py -->

# Chapter 22 — A Matrix, Not a Point

> **Thesis**: A single point score cannot answer "is this the shell or the model", because averaging over the second axis deletes the interaction term the answer lives in; a matrix is the smallest object that keeps that term, and a merged report is a concatenation of attempts that has to be recomputable from the parts it names — a source that is the report's own copy is not a part.
>
> **Deliverable**: one command that checks a merged report against the batch files it names, row by row, and two tables that separate merging by attempt from merging batch means.

## What this chapter is about

Someone reads you one number per configuration and asks which is better. The honest answer is that the number has already answered a different question: it has averaged over the tasks, the repetitions, and every axis except the one printed in a column, so the question you were asked — is this the shell or the model — has nowhere left to stand.

Chapter 9 fixed the vocabulary: a comparison is a design before it is a result. This chapter looks at the object that carries a design, the matrix. A point is what you get after the axes are thrown away; a matrix is what you keep so that "does the answer depend on the second axis" is still a question. The companion repository has two: m4, read since chapter 1, and m7, which comes with a merged report and the batch files behind it.

Behind both sits a second object, the merged report: a file with a list of sources and a list of rows, where the only thing that makes it evidence is that its rows are the rows of the parts it names. This chapter's lab checks that claim with a command. It finds that one of the named sources is the rendered report itself, and that three of the four named files are parts of it. Both facts are what the file says about itself when you count rows.

- [ ] A matrix, not a point
- [ ] The m4 matrix as built
- [ ] The m7 matrix, and the questions a point cannot answer
- [ ] The lab: a report that names its own parts
- [ ] What merging by attempt preserves
- [ ] Counter-example, and the record defect

### Point 1 · A matrix, not a point

Take a table with one row per configuration and a single rate column. It invites a ranking and it holds exactly enough information for a ranking: the rate of `flash`, the rate of `local`, and which is larger. Every question the rest of this book asks needs something that table dropped: on which tasks did they differ, whether the difference repeats, whether it depends on the shell, and which rows any of it was computed from.

A matrix keeps those axes. Put two factors side by side, fill every combination, and the design can ask not only "did the result change" but "did the change depend on the level of the other factor". That second question is the interaction term, and it is the finding a point score deletes: a difference of averages of zero can mean nothing differs anywhere, or that one arm wins half the tasks and loses the other half. The row of rates is identical in both cases; only the per-task cells separate them.

The companion's m4 matrix is small enough to hold in one hand: two arms, twelve tasks, two repetitions, and {{num:plan_m4_attempts}} attempts in total. Each axis answers a different question and each is used at a different moment.

| Axis | Levels | The question the axis asks | What the axis cannot answer alone |
|---|---|---|---|
| Arm | two: `flash`, `local` | does the configuration differ at all? | whether the difference is the same on every task |
| Task | twelve, each its own block | on which tasks does the difference appear? | whether the answer survives another harness |
| Rep | two, per task per arm | does one configuration answer the same way twice? | whether a budget rather than a model moved the answer |
| Attempt | {{num:plan_m4_attempts}} rows, one per arm × task × rep | which rows is any of the above computed from? | nothing — it is the unit every recount starts from |

Read that table from the bottom up: the first three rows are questions chosen when the design was written, and the last is what makes any of them checkable. A point score is the attempt axis averaged until the other three have disappeared, and with them the interaction.

**Named failure mode — reporting a matrix as a point.** Symptom: one rate per configuration, a sentence saying the arm is ahead by a few points, and no panel that shows what was varied or how many tasks were involved. Fix: name the axes, print the per-cell counts, and quote the difference as one cell of the matrix rather than as the matrix.

### Point 2 · The m4 matrix as built

The m4 matrix is on disk twice over: `reports/m4-2026-11-21/report.json` is the rows, and `report.md` is the same rows rendered as tables. As built it is one harness, two arms, the same twelve tasks, two repetitions each. The re-measured pass reads {{num:m4_s2_flash_solved}} for `flash` and {{num:m4_s2_local_solved}} for `local`, and those two figures are computed over the {{num:plan_m4_attempts}} attempts that the design fixed before the first one ran.

The two rows are one task apart — the whole of what the ranking column can say, and the reason a one-row-per-arm view is the wrong object for this report: the distance between the arms (one task) is no larger than the distance between two rounds of one arm. What the {{num:plan_m4_attempts}} attempts produced instead is a per-task table, and the report prints it under `Per task`: the arms are indistinguishable on this corpus, and the corpus was short of resolving power before the run started.

A second axis in that table is the repetition, and it is the first thing a point score deletes. With two reps per task, every task has an attempt pair, and the report can say whether a configuration agreed with itself — a claim about the rep axis, not the arm axis, and the only reason to run a rep at all. An arm that solves a task on one rep and fails the next is a different object from an arm that solves it twice; with a single rep both are one row at the same rate. The agreement column exists because the matrix has that axis, and it disappears the moment the design is reduced to one row per arm.

Both facts are statements the matrix makes about itself, and neither can be read off a point score. That is the expense of the summary: it is cheaper to read because it has already decided the answers.

**Named failure mode — reading a flat comparison as a fact about the models.** Symptom: "these two models are equal" written next to a table whose tasks separated almost nothing, with no interval and no discordant count in the sentence. Fix: read the pair as "this corpus could not separate them", and count the tasks where the arms disagreed before writing one word about the models.

### Point 3 · The m7 matrix, and the questions a point cannot answer

m7 is a second matrix with a different set of axes: two vendors on one harness. The arms are `deepseek/deepseek-flash` and `zhipu/glm-5.3-flashx`, the harness is `tinycode` for both, the corpus is sixteen tasks, and there is one rep per task per arm, so the matrix holds {{num:batch_rows_merged}} attempts. The merged file is `reports/m7-2026-11-24/merged.json`; its spec line says it was produced by the merge, its `sources` list names {{num:batch_sources}} files, and its `results` array is the rows the rest of this chapter checks.

The axis m7 holds fixed matters as much as the one it varies. Sixteen tasks under one harness is a statement about those sixteen tasks under that harness: the harness is a level, not a factor, so the shell–model interaction is not estimable from this file alone — chapter 26 supplies the second harness that turns the level into a factor. Reading m7 as "this vendor is better" would be reading a cell as a row.

So the comparison a matrix supports is not one sentence but a small set of them, and it is worth writing down which of them a point score could have answered.

| The question | A point score answers it? | The m7 matrix answers it? |
|---|---|---|
| Which vendor solves more of these sixteen tasks? | only "the larger rate", with the pairing gone | per task, per arm: how many tasks each solved alone |
| Is the difference the shell or the model? | no — the shell is held fixed and so is invisible | partly: one harness level only; the rest is chapter 26 |
| Would the answer repeat? | no — one rep hides it | no — one rep per task, so the axis is present and empty: agreement prints full agreement because one draw agrees with itself (chapter 16) |
| Which attempts produced the number? | no | the {{num:batch_rows_merged}} rows, each a whole attempt record |
| Do the named parts support the total? | no | the sources, matched row by row |

The last row is the one this chapter is about. The merge is defined by attempts, not by totals: a merged row is a source row, keyed by task, configuration and rep, with the whole record alongside it. Merging totals would have produced one row per arm instead of {{num:batch_rows_merged}}, and every question in the table above except the first would have lost its answer — including the pairing, which is the only reason the run was worth its minutes.

**Named failure mode — pooling the arms into one number.** Symptom: a run described by a single solved rate across both configurations, or a vendor axis with no cell per vendor because the configuration column was folded away. Fix: keep `configuration` on every row, and quote a cell or a paired contrast, never the marginal.

### Point 4 · The lab: a report that names its own parts

The chapter's command reads the merged report, opens each file named in `sources`, keys every row by task, configuration and rep, and compares rows canonically. Then it prints what is left after the self-references are set aside.

```bash
python3 -m booklab.batches
```

```
report: reports/m7-2026-11-24/merged.json
sources named: 4
  reports/m7-2026-11-24/report.json: 32 rows — the rendered report itself (self-reference)
  reports/m7-2026-11-24/b2/report.json: 4 rows
  reports/m7-2026-11-24/b3/report.json: 4 rows
  reports/m7-2026-11-24/b4/report.json: 20 rows
merged rows: 32
surviving batches: 3 (28 rows)
rows matched from surviving batches: 28/32
tasks without a surviving batch: book-store, bowling
arms: flash 16 rows, glm 16 rows · tasks 16
PARTIAL: 4 row(s) have no surviving batch file
```

What the check caught, line by line. Of the {{num:batch_sources}} sources named, the first is `reports/m7-2026-11-24/report.json` with {{num:batch_rows_merged}} rows — the rendered report itself, every row equal to the merged row under the same key. It is the report wearing a source's path, so the check marks it self-referential and does not count it. What remains are the parts: `b2` with {{num:batch_rows_b2}} rows, `b3` with {{num:batch_rows_b3}} and `b4` with {{num:batch_rows_b4}} — {{num:batch_surviving}} surviving batches holding {{num:batch_rows_surviving}} rows. Matched against the merged rows: {{num:batch_matched}}. The rows that do not match are the two arms' attempts on `book-store` and `bowling`, and the last line says so before it exits zero.

That output is a fact about the directory, not a rule broken by a person. The merged file is complete — all {{num:batch_rows_merged}} rows, sixteen per arm over sixteen tasks — and the check is not calling it wrong: it reports that {{num:batch_surviving}} of the {{num:batch_sources}} named files are parts of it, and that four of its rows are backed by no surviving file. A reader who quotes those rows is quoting them; nothing on this disk lets anyone recompute them from the attempt records they came from.

A merged report whose parts are gone is evidence of a row and not of a measurement: you can read what it says, you cannot check it, and you cannot move it next to another report that was computed differently. The chapter's lab, `labs/22-matrix-not-a-point/lab22_matrix.py`, runs this command and exits non-zero unless all five lines — four sources, the self-reference, three surviving batches, the matched rows and the two tasks — are present.

**Named failure mode — trusting a merged report whose parts are gone.** Symptom: `merged.json` is the only file in the directory, its `sources` names paths that no longer exist or do not cover the rows, and the printed total cannot be rebuilt from what is on disk. Fix: keep each batch file beside the report, merge only rows, and quote the matched pair rather than the total.

### Point 5 · What merging by attempt preserves

A merged row is not a summary; it is an attempt record with a key. It carries the task, the configuration, the repetition and the record in the vocabulary chapter 13 defined: harness block, model block, start time, stop class, step and token counts, grade block, and the two call arrays. Any aggregate the book has quoted is computable from those fields: a solved count, a pass rate, agreement across reps, a paired contrast over discordant tasks, an interval bootstrapped over tasks, a median over steps. None of it needs the merge well done; it needs the merge to have kept the rows.

Merging pre-aggregated batch means keeps the answer and throws away the ability to check it. Three things go first. An interval is bootstrapped over tasks, not attempts, and a batch mean carries no tasks. A discordant count needs both arms on the same task; two means do not record which tasks are in the pair. A median of steps cannot be computed from means at all. Then the weights: `b2` and `b3` hold {{num:batch_rows_b2}} and {{num:batch_rows_b3}} rows, `b4` holds {{num:batch_rows_b4}}; an unweighted average over the three batch rates gives a sixteen-row batch the same weight as the four-row ones, and the same rows re-cut into different batches produce a different pooled number.

| Property | Merging by attempt | Merging batch means |
|---|---|---|
| What a row is | one attempt: task, configuration, rep, the record | one batch: a rate and a count, with no tasks |
| Solved count | recounted from the rows | summed from counts, if counts were kept |
| Interval | bootstrapped over tasks | not recomputable: no tasks survive |
| Discordant count / paired test | from both arms on the same tasks | impossible: the task pairing is gone |
| Median steps or tokens | sorted from rows | not a median |
| Matching to a part | every row keyed to the batch it came from | a mean matches no row |
| Adding a batch | append rows and recompute | re-average, with weights nobody wrote down |

That is why the merge's input is a list of attempt rows and its output is a longer list of the same rows — no arithmetic in between. The merge is a concatenation with provenance, and its test is the one from point 4: every output row must be found among the parts, key for key and value for value.

**Named failure mode — averaging batch percentages unweighted.** Symptom: the pooled rate changes when the same rows are re-cut into different batches, or a merged total moves when the batch sizes are mentioned for the first time. Fix: merge rows and weight by rows only if you must aggregate early, then check that the surviving rows sum to the merged rows.

### Point 6 · Counter-example, and the record defect

Two counter-examples close the chapter, and both are the same file.

The first is the m7 merged report as it stands. Its `sources` list reads like a receipt: {{num:batch_sources}} files, all in the same directory, all JSON. Read the rows instead: one of the four has {{num:batch_rows_merged}} rows and is the report itself; the other three have {{num:batch_rows_b2}}, {{num:batch_rows_b3}} and {{num:batch_rows_b4}} rows, {{num:batch_rows_surviving}} in total; the check matched {{num:batch_matched}}. A reader who counted the source list would say the report rests on {{num:batch_sources}} parts. It rests on {{num:batch_surviving}}, and four of its rows — the two arms on `book-store` and `bowling` — are not supported by a surviving file. The total is not corrupt; it is partly unverifiable, and those are different things.

The second is what happens if you re-cut those rows and merge means. Split the same {{num:batch_rows_surviving}} surviving rows into batches of a different size and average their rates: a pooled mean over batch rates is a function of the batch boundaries, not of the configuration. A rate that changes when the files are reorganised measures the filing, not the configuration. Merging by attempt has no such freedom: the sum over rows is the same whatever the batch boundaries were, because the unit is the attempt in both cases.

**Named failure mode — merging reports as if they were numbers.** Symptom: a merged total is asserted and then the batch rows add up to less than it, or the total changes when batches are re-cut, or `sources` includes a rendered report. Fix: merge rows, key them by attempt, keep each part beside the report, and run the check after every merge.

**Record defect — a part that is self-referential is not a part.** Symptom: `sources` lists a file whose rows equal the merged report row for row and key for key. Fix: keep each batch file and merge only rows; a report that names its own rendering among its sources is counting its own copy as evidence. The check in point 4 is what makes this visible without reading the JSON by hand, and its output is the difference between {{num:batch_rows_merged}} and {{num:batch_rows_surviving}}: the size of the part you cannot check.

## Self-check

1. Why can a point score not answer "is this the shell or the model"? Name the axis it averaged away and the term of the design that went with it.
2. The m7 merged report names {{num:batch_sources}} sources. How many of them are parts, how many rows do they cover, and which command tells you?
3. Merging by attempt or merging batch means: which one can still produce an interval and a discordant count, and what does the other one lose first?

## How this chapter connects

The matrix is now an object with named axes, and the merge a concatenation a command can check. Chapter 25 reads the whole run back as one arc of milestones, where these matrices appear as rows rather than endpoints; chapter 26 puts a second harness under the same arms, turning the harness level this chapter held fixed into a factor, so the interaction between shell and model becomes estimable rather than assumed.
