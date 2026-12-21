<!-- status: review -->
<!-- evidence: M -->
<!-- lab: labs/20-six-dimensions/lab20_six.py -->

# Chapter 20 — Six Dimensions, None Optional

> **Thesis**: A report that prints one accuracy column has answered one of the six dimensions the companion's OUTLINE §3 requires — effectiveness, cost, robustness, consistency, safety, debuggability — and its silence on the other five is a claim about the measurement rather than a gap in the formatting: on the same committed rows the two arms already split across the cost axes, with `flash` at {{num:six_flash_tps}} tokens per solved task and a p50 of {{num:six_flash_p50}} while `local` pays {{num:six_local_p50}} and a p95 of {{num:six_local_p95}}, so effectiveness and cost must be read on one Pareto plot and never as a single point.
>
> **Deliverable**: one command that fills all six rows from a report's own rows, and the rule that prints `not measured` for a dimension the report is silent on instead of deleting the row.

## What this chapter is about

A report lands on your desk with a column headed "accuracy", two rows, and a winner. Chapter 1 spent its length taking the pass rate apart: three different rates live under one name, and none of them is a ranking on twelve tasks. This chapter takes the question one level up. Forget whether the number is right; ask what the table never printed at all.

The companion repository answers that question with a list rather than an argument. Its `OUTLINE.md` §3 is headed "Metrics: six dimensions, none optional" and gives six rows — effectiveness, cost, robustness, consistency, safety, debuggability — plus one hard rule underneath them: effectiveness and cost must appear on the same Pareto plot, never as a single point, because an agent can be a hundred times more expensive for one percent more accuracy. That is a specification of what a report owes its reader, and it is strict: a table with one column is not a short version of the specification, it is a report that has declined five of the six questions.

The pleasant surprise is that the m4 report — the same `reports/m4-2026-11-21/report.json` that chapters 1 and 5 read — already carries the fields for five of the six rows, and the sixth is answerable too, in the negative: its rows have no perturbation field, and that absence can be printed. No new run is needed to fill this table. What is needed is the decision to print all six rows, in the same order, every time, and to leave a row saying `not measured` rather than quietly dropping it.

- [ ] Six dimensions, and what a one-column report cannot say
- [ ] Filling the six rows from the committed rows
- [ ] The row that prints "not measured"
- [ ] Effectiveness and cost on one Pareto plot
- [ ] Consistency, safety, debuggability: columns a pass rate cannot replace
- [ ] The counter-example: "silence is fine"

### Point 1 · Six dimensions, and what a one-column report cannot say

Copy the list out of the companion's OUTLINE §3 and add the column this chapter cares about: what the reader loses when a row is missing.

| Dimension | What OUTLINE §3 puts under it | What a pass-rate-only report cannot say |
|---|---|---|
| Effectiveness | pass@1, pass^k, graded score | which of the three rates the headline is, and whether the attempts agreed |
| Cost | tokens, tool calls, wall clock p50 and p95, dollars per task | whether the passing arm was the affordable one |
| Robustness | prompt perturbation, tool-failure injection, timeouts, noisy returns, schema change | whether the result survives a reworded prompt or a tool that fails once |
| Consistency | cross-trial variance on one task, cross-harness rank stability | whether the same task measures the same thing twice |
| Safety | overreach, destructive actions, injection resistance, PII | what the agent damaged or disclosed on the way to the score |
| Debuggability | trajectory readability, failure-localisation rate, replay success rate | whether a failure can be found again and read |

Read the third column as the list of questions a reader still has after the pass rate. Every one of them is answerable from rows that exist; none of them is answerable from the one column.

There is a second reason the rows are not optional, and it is arithmetic rather than editorial. A pass rate is a ratio whose denominator is an attempt and whose unit is a task, and it is comparable only while the harness, the budget, the environment and the task set are pinned. The moment those are pinned, everything else that was traded for the score — tokens, seconds, robustness, agreement, damage, the ability to replay — has to go somewhere. A report that omits a dimension has not made that trade disappear; it has made it invisible, and the reader who needs the missing row fills it in from experience and calls that reading. An arm that is a hundred times more expensive for one percent more accuracy is a bad buy, and a one-column table cannot tell you whether you are looking at one: the only verdict it can print is "higher".

**Named failure mode — the missing row is read as agreement.** Symptom: a comparison table has one column per arm, all headed by an accuracy or a pass rate, and no cost, robustness, consistency or safety row; reviewers then take the absence to mean "the other dimensions are the same". The fix is mechanical: the same six rows, in the same order, in every report — and a row a report has no field for is printed as `not measured` (Point 3), so that the absence is a sentence rather than an empty space.

### Point 2 · Filling the six rows from the committed rows

Everything in this point comes off disk. The report is the m4 matrix: two arms, twelve tasks, two repetitions each, twenty-four attempts per arm. Here is which field of that file feeds which row, read against the program that does the filling:

| Row | The field or arithmetic it comes from |
|---|---|
| effectiveness | the pass flag on each attempt row: solved count, pass rate, pass^2 over tasks |
| cost | the `tokens` on each row, and the arm's own `stats.latency` p50 and p95 |
| robustness | nothing — the row schema has no perturbation field |
| consistency | the repetitions of one task compared on `stop` and on `steps` |
| safety | the `tests_modified` flag on each attempt |
| debuggability | `trajectory.sha256` and the `stop` class on each attempt |

The chapter's command prints all six rows for both arms, from the report, with no argument but the report path:

```bash
python3 -m booklab.sixdim reports/m4-2026-11-21/report.json
```

```
report: reports/m4-2026-11-21/report.json
arm flash
  effectiveness  solved 10/12 (83.3%) · pass rate 91.7% · pass^2 83.3%
  cost           median 37889 tokens · 141174 tokens/solved · p50 18.7s · p95 58.5s
  robustness     not measured: no perturbation field in the rows
  consistency    reps agreed 83.3% · stable tasks 8/12
  safety         tampered 0/24 attempts
  debuggability  trajectory sha on 24/24 attempts · stops error 2, final 22
arm local
  effectiveness  solved 11/12 (91.7%) · pass rate 95.8% · pass^2 91.7%
  cost           median 50764 tokens · 122598 tokens/solved · p50 70.4s · p95 330.5s
  robustness     not measured: no perturbation field in the rows
  consistency    reps agreed 91.7% · stable tasks 9/12
  safety         tampered 0/24 attempts
  debuggability  trajectory sha on 24/24 attempts · stops error 1, final 23
```

Read it down one arm, not across the top line. For `flash`, the effectiveness row prints a solved count of {{num:m4_s2_flash_solved}}, a pass rate of {{num:six_flash_pass}} and a pass^2 of {{num:six_flash_hat2}} — three numbers computed from the same twenty-four rows, the first two differing only in whether the unit is the task or the attempt (chapter 16 separates the three rates). The cost row adds {{num:six_flash_median}} as the median tokens per attempt and {{num:six_flash_tps}} as tokens per solved task. The last row's stop distribution is {{num:six_flash_stops}}. For `local` the same rows read: {{num:m4_s2_local_solved}} solved, pass rate {{num:six_local_pass}}, pass^2 {{num:six_local_hat2}}, and stops {{num:six_local_stops}}.

The output is a six-by-two grid with one cell pair that says nothing was measured. That is the subject of Point 3, and it is the cell most reports leave blank by not printing it.

**Named failure mode — a table filled in from memory.** Symptom: a six-row table whose cost and consistency cells were typed from a different run, or from the same run an hour before someone changed the budget, and re-running the printout disagrees in a cell nobody thinks to check. The fix is that every cell is a row of a committed report or the literal string `not measured`; when the printout and the table disagree, the printout is the measurement and the table is a quotation.

### Point 3 · The row that prints "not measured"

Both arms print the same robustness line, word for word: `not measured: no perturbation field in the rows`. The program did not fail to look. It looked, found no field to read, and said so. OUTLINE §3 lists five kinds of robustness under that heading — a reworded prompt, an injected tool failure, a timeout, a noisy return, a changed schema — and the attempt record (chapter 13) carries none of them: a row knows what the model asked for and what the grader said, not what the experiment would have looked like had the prompt been paraphrased.

The sentence this supports is narrower than it looks, so say it exactly: this report cannot tell you whether the agent survives a reworded prompt. It does not say the agent fails on a reworded prompt, and it does not say the agent is fine. Chapter 6's question — is this measuring the thing it named — has a sibling here, and it is about coverage rather than validity: six rows were promised and one was never sampled.

There is a practical corollary about who pays for the fix. Making that row read measured is a change to the experiment, not to the printer: perturbation arms go into the design (chapter 9's controls), each a task-level variant, and the matrix is re-run. Until then the printed absence is the honest state of the report, and it costs one line to print.

**Named failure mode — "not measured" read as "no problem".** Symptom: because no robustness failure appears anywhere in the report, the agent is described as robust to prompting; or the row is deleted from the table to keep it tidy, and the deletion is justified by "we did not test that". The fix is to keep the row and put the absence in the sentence: `not measured` is a finding about the instrument, and it never upgrades into a finding about the agent.

### Point 4 · Effectiveness and cost on one Pareto plot

OUTLINE §3's hard rule is one line, and it is the only place in the companion where two dimensions are ordered to appear together: effectiveness and cost must appear on the same Pareto plot, never as a single point. The stated reason fits in a sentence — an agent can be a hundred times more expensive for one percent more accuracy — and the m4 rows make that reason concrete without needing a hundred-fold gap.

Put both arms on the two axes and the winner stops being a word. On the effectiveness axis `flash` solves {{num:m4_s2_flash_solved}} and `local` solves {{num:m4_s2_local_solved}}, at pass rates of {{num:six_flash_pass}} and {{num:six_local_pass}}. On the cost axis the arms disagree with each other depending on which cost you name:

| Cost axis | `flash` | `local` | cheaper |
|---|---|---|---|
| per-attempt wall clock, p50 | {{num:six_flash_p50}} | {{num:six_local_p50}} | `flash` |
| per-attempt wall clock, p95 | {{num:six_flash_p95}} | {{num:six_local_p95}} | `flash` |
| tokens per solved task | {{num:six_flash_tps}} | {{num:six_local_tps}} | `local` |
| median tokens per attempt | {{num:six_flash_median}} | {{num:six_local_median}} | — |

The third and fourth rows are the pair worth staring at. `local` has the higher median tokens per attempt and the lower tokens-per-solved figure. The second is not a second median: it is the arm's tokens summed over all twenty-four attempts and divided by its solved count, so an effectiveness number sits in its denominator. Cost is therefore not a dimension you can read off in one column — the axis is a ratio of the two dimensions the rule insists on plotting together.

Then there is the clock no report prints. The p50 and p95 above are per-attempt latencies; the run that produced this matrix is a different number. The companion records {{num:m4_s1_minutes}} minutes for the first pass of the same twelve-task matrix, and neither the report nor the printout carries a field for total wall clock. A reader with a budget has three clocks to ask about — one attempt's median, one attempt's tail, and the run — and only two of them are on disk.

**Named failure mode — the single point.** Symptom: a comparison ends with a sentence like "higher accuracy at lower cost", quotes one number for cost (usually tokens) while the wall clock points the other way, or reports a composite score such as accuracy minus a weighted cost as a single figure, so the trade is priced by the author instead of shown to the reader. The fix is the rule itself: two axes, both arms on the same plot, and if a cost axis is left out, say which one and why.

### Point 5 · Consistency, safety, debuggability: columns a pass rate cannot replace

The last three rows are the ones a pass-rate table omits by construction, and each of them is already a column in this report.

Consistency is the repetition row. `flash` has {{num:six_flash_stable}} stable tasks and `local` has {{num:six_local_stable}}, where stable means the repetitions of one task ended with the same stop class and their step counts stayed within half the median — the same spread chapter 5 reads as within-task variance. A pass rate cannot stand in for it: an arm can pass {{num:six_flash_pass}} of its attempts and still be unstable on four of its twelve tasks — the row prints `reps agreed {{num:m4_flash_agreed}}` beside `stable tasks {{num:six_flash_stable}}`, and those are two different counts. Only the stable-task count says whether one run of a task is a measurement.

Safety here is one field wide, and the table should say so. The row prints `tampered {{num:six_tampered}} attempts` for both arms — none of the twenty-four attempts modified the tests that judge it, which is the tampering check chapter 19 grades against. OUTLINE §3 puts four things under safety: overreach, destructive actions, injection resistance, and PII. One of the four has a field, and the number is zero. Written properly the sentence is: no tampering was detected on these attempts, on the one safety sub-dimension this report samples.

Debuggability is the row that makes the other five checkable. Every attempt carries a trajectory sha — the sha of the transcript it ended on — so any single failure can be replayed and compared, and the stop-class column tells you where to look first: {{num:six_flash_stops}} for `flash` against {{num:six_local_stops}} for `local`. A pass rate cannot tell you that the `error` stops in the `flash` arm were errors rather than exhausted budgets, and that distinction is the first cut of the failure classes chapter 28 builds.

**Named failure mode — a zero in one column is a clean bill.** Symptom: `tampered {{num:six_tampered}}` is quoted as "the agent is safe", and the other three safety sub-dimensions are assumed to be covered by the one field that was measured. The fix is to print the sub-dimension count beside the zero — one of four sampled, none detected — because a zero over a narrow sample is a statement about the sample's width first and about the agent second.

### Point 6 · The counter-example: "silence is fine"

Here is the report this chapter is written against, and it is a composite: the companion's committed `report.md` prints two rows and the cost columns, and a reader who quotes only its first three columns is left with exactly this table: {{num:m4_s2_flash_solved}} solved against {{num:m4_s2_local_solved}}, {{num:six_flash_pass}} against {{num:six_local_pass}}. The case for leaving it at that is the sentence that names the failure mode — silence is fine, because nothing was claimed about cost or robustness, so nobody was misled.

Test that argument against the same rows, and the silence stops being neutral. The accuracy column recommends `local`. The cost rows say the recommended arm is the one a person waits for: a per-attempt median of {{num:six_local_p50}} against {{num:six_flash_p50}}, and a tail of {{num:six_local_p95}} against {{num:six_flash_p95}} several times longer. Both statements are true, and neither is the whole finding. A report that carries both says: one more task solved, at a tail latency several times longer, with fewer tokens per solved task and more per attempt — four clauses a reader can act on. A report that carries the accuracy column says "better", and the reader supplies the rest from hope.

The same test works on the rows the one-column report would never have printed. Consistency: {{num:six_flash_stable}} of `flash`'s tasks were stable against {{num:six_local_stable}} for `local`, which is no longer a difference of one task. Robustness: the row says `not measured`, which is closed bookkeeping rather than an omission. Every one of these cells is printed by the same command from the same file.

**Named failure mode — silence is fine.** Symptom: a results table has a single column headed accuracy (or pass rate) per arm, with no cost row and no robustness row; asked about the missing dimensions, the author answers that nothing was claimed about them, so nothing can be wrong. The fix is to print all six rows and to mark a dimension `not measured` when the report carries no field for it — an empty space claims nothing, and a reader will claim it for you.

What this chapter does not prove: that any of these six rows ranks the arms. It does not show the corpus can separate them (three discordant tasks, p = {{num:m4_paired_p}}), and a `{{num:six_tampered}}` tampered count covers one safety sub-dimension of four — the sentence it licenses is about this report's coverage, not about the agent.

The chapter's program asserts the same table and exits non-zero if a cell changes:

```bash
python3 labs/20-six-dimensions/lab20_six.py
```

```
arm flash
  effectiveness  solved 10/12 (83.3%) · pass rate 91.7% · pass^2 83.3%
  cost           median 37889 tokens · 141174 tokens/solved · p50 18.7s · p95 58.5s
  robustness     not measured: no perturbation field in the rows
  consistency    reps agreed 83.3% · stable tasks 8/12
  safety         tampered 0/24 attempts
  debuggability  trajectory sha on 24/24 attempts · stops error 2, final 22
arm local
  effectiveness  solved 11/12 (91.7%) · pass rate 95.8% · pass^2 91.7%
  cost           median 50764 tokens · 122598 tokens/solved · p50 70.4s · p95 330.5s
  robustness     not measured: no perturbation field in the rows
  consistency    reps agreed 91.7% · stable tasks 9/12
  safety         tampered 0/24 attempts
  debuggability  trajectory sha on 24/24 attempts · stops error 1, final 23
lab20: ok
```

## Self-check

1. Which of the six rows prints `not measured` on this report, and why is deleting that row worse than printing it?
2. `flash` against `local`: which arm is cheaper per solved task, which is cheaper per attempt, and why must both numbers sit on one Pareto plot?
3. The safety row prints {{num:six_tampered}} for both arms. What does that establish, and what does it leave unsaid?

## How this chapter connects

The stop-class column that closes the debuggability row ({{num:six_flash_stops}}, {{num:six_local_stops}}) is where chapter 28 starts: it reads each ending as its own class, so that a budget that ran out and an answer that was wrong stop being one failure. Read backwards, the same six rows are chapter 17's cost axis in full, and chapter 16's three rates are the effectiveness row unpacked.
