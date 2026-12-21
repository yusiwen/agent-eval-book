<!-- status: done -->
<!-- evidence: M -->
<!-- lab: labs/18-budget-is-specification/lab18_budget.py -->

# Chapter 18 — The Budget Is Specification

> **Thesis**: Raising a wall-clock limit erased a {{num:ev_budget_gap}} harness gap on one model — an unbudgeted score is partly a score of patience — so the time limit, retry count, context cap and step cap are part of the measurement specification, not harness trivia.
>
> **Deliverable**: the six settings a report must fix before two rows can be compared, a command that reads drift and per-arm repeat stability out of a committed report, and the rule that a budget is pinned in the run file and diffed with `heval repro` before any number is trusted.

## What this chapter is about

Chapter 1 opened with a matrix that came back flat twice, and the difference between the two passes was a step budget nobody had chosen: both arm files carried `max_steps: 40`, the reference driver named none, and one task hit `step_limit` under the cap and finished in {{num:m4_clean_a}} and {{num:m4_clean_b}} steps without it. That was one field, in the arm files. This chapter is about the general rule behind it.

Every attempt of an agent runs against a clock and a counter. There is a wall-clock limit per attempt, a cap on steps, a cap on tokens spent, an allowance of retries, a cap on tool calls, a context window that decides how much of its own transcript the agent can still read. Those numbers get set somewhere — a command-line flag, an arm file, a harness default that nobody wrote down — and they change what the run measures. A model that looks worse under a tight clock may only have been less patient; a harness that looks better at a generous clock may only have been given more room. The tight clock did not make the task harder. It made the task end.

The evidence in this chapter comes the same way it did in chapter 1: one published result about wall-clock budgets, one committed report read by a command you can run, and one step cap this book has already met on a task called `expr-eval`. What they share is a sentence worth memorising: an unbudgeted score is partly a score of patience. So the budget is not a detail of the harness. It is a line of the specification.

- [ ] A budget is a measurement parameter
- [ ] What moving the limit does to a gap
- [ ] Read repeat stability before the score
- [ ] The step budget you already met
- [ ] Settings live in the report
- [ ] The budget was not pinned

### Point 1 · A budget is a measurement parameter

A comparison is only as good as the list of things that were held fixed. For an agent evaluation that list has six entries, and five of them are familiar — people write them down for ordinary software tests without being asked. The sixth is the one this chapter is about.

| Fixed item | Where it is recorded | What breaks if it floats |
|---|---|---|
| Task-set version | corpus revision, not just the corpus name | the two rows are scored on different tasks and the difference is a difference of samples |
| Environment image and snapshot | image digest and snapshot hash beside the run | the same task meets a different toolchain, and pass turns into fail |
| Random seed | the run file | a configuration cannot reproduce its own repetitions |
| Budget — time, tokens, retries, tool-call cap, steps | the report's configuration block | a score measured on a starved or a pampered agent; two rows differ by their clocks |
| Grader version | the test or grading script's digest | an old number and a new number answer two different questions |
| Model version string | the model identifier in the report | a provider's silent update is read as noise, or as a worse model |

Read the table down the fourth row and notice that a budget is not a single dial. Time, tokens, retries, tool calls and steps are five dials with one property: each decides which attempts reach a verdict and which stop early. A retry allowance decides how many times a failing suite gets a second chance. A context cap decides whether the agent can still read its own earlier work when the task gets long. A token cap decides whether a careful agent or a brief one is the one being measured. Set any of them to zero and the score is still a number; it just measures something else.

The row people forget is the budget row, because a budget does not look like a property of the task, the model, or the grader. It looks like how long the job took — a fact about the afternoon, not about the agent. That is exactly backwards. The six rows are the specification of the measured object; a report whose configuration block names a model and a task count but no clock has written a sentence fragment, and the reader completes it with whatever is convenient.

**Named failure mode — the budget left out of the report.** Symptom: two rows differ in solved count, and the wall-clock limit is nowhere in the report; it exists only in the shell history of whoever launched the run. Fix: write time, tokens, retries and the step cap into the report's configuration block, and treat a report without them as incomplete rather than as quiet.

### Point 2 · What moving the limit does to a gap

The clearest evidence that a budget is a measurement parameter comes from a benchmark that moved one. Buchanan et al. (2026)[^benchmarks-as-software], in *Benchmarks as Software*, relaxing the wall-clock bound found that the change closed a {{num:ev_budget_gap}} gap between harnesses on one model, and shrank a {{num:ev_budget_gap_wide}} gap on a smaller model to {{num:ev_budget_gap_small}}. The scope of that finding is the benchmarks audited in that paper, not this book's corpus; nothing here says the same number would appear on ours.

Nothing here needs it to. The shape of the result is what transfers: with the same models, the same tasks and the same grader, giving the agent more time made two harnesses that had been a clear distance apart come together, and pulled a third, larger separation down to a fraction of itself. The comparison that had been read as a ranking of harnesses was, to a large extent, a ranking of how well each harness spent a clock it was not being compared on. A gap of that size is not a rounding detail. It is bigger than most of the effects these evaluations are run to detect, which means a table that does not state its budget is not stating an effect size either.

The same paper's other finding sits one line away and carries the same lesson about versions rather than clocks: a grading fix in one domain made earlier scores incomparable with later ones. The remedy stated there is blunt, and it is the same remedy for a budget — across versions you re-grade, you never compare. A score is a function of its configuration; change the grader, the task-set version or the clock and the old number belongs to a configuration that no longer exists.

**Named failure mode — a gap attributed to the model that the clock produced.** Symptom: two rows differ sharply at one budget and almost not at all at a looser one, and the article about the difference quotes the tight-budget row. Fix: report the budget next to every gap, and when a gap matters, check whether a task that stopped early in the losing arm finishes when given room.

### Point 3 · Read repeat stability before the score

The companion's second read is short and it happens before any comparison. Run `heval repro` on a single committed report with no `--reference` and it has nothing to diff the configuration against, so the drift section says so in one line; the rest of the command reads repeat stability out of the report's own per-attempt rows.

```bash
python3 -m heval repro reports/m4-2026-11-21/report.json
```

```
# Reproducibility

**Not reproducible**: unstable arm(s): `flash` 8/12, `local` 9/12.

## Config drift

No setting differs from the reference.

## Repeat stability

Per **arm**: a task is stable when its step range is within 50% of its median, and 80% of an arm's tasks must be stable. Pooling arms would measure the gap between them, not the noise inside either.

| Arm | Task | Solved | Steps | Spread | Stops | Stable |
| --- | --- | --- | --- | --- | --- | --- |
| `flash` | `breadth-fixes` | 2/2 | [9, 12] | 3 | final | yes |
| `flash` | `coupled-api` | 1/2 | [6, 9] | 3 | error, final | **no** |
| `flash` | `duration-spec` | 2/2 | [12, 21] | 9 | final | **no** |
| `flash` | `expr-eval` | 1/2 | [6, 8] | 2 | error, final | **no** |
| `flash` | `merge-inversions` | 2/2 | [7, 9] | 2 | final | yes |
| `flash` | `rollback` | 2/2 | [7, 12] | 5 | final | **no** |
| `flash` | `t2-inventory` | 2/2 | [6, 6] | 0 | final | yes |
| `flash` | `t2-ledger` | 2/2 | [6, 9] | 3 | final | yes |
| `flash` | `t2-report` | 2/2 | [5, 5] | 0 | final | yes |
| `flash` | `t3-boundary` | 2/2 | [5, 6] | 1 | final | yes |
| `flash` | `t3-cache` | 2/2 | [5, 6] | 1 | final | yes |
| `flash` | `t3-extension` | 2/2 | [5, 6] | 1 | final | yes |
| `local` | `breadth-fixes` | 2/2 | [5, 8] | 3 | final | yes |
| `local` | `coupled-api` | 2/2 | [6, 7] | 1 | final | yes |
| `local` | `duration-spec` | 1/2 | [5, 8] | 3 | error, final | **no** |
| `local` | `expr-eval` | 2/2 | [7, 12] | 5 | final | **no** |
| `local` | `merge-inversions` | 2/2 | [5, 7] | 2 | final | yes |
| `local` | `rollback` | 2/2 | [6, 7] | 1 | final | yes |
| `local` | `t2-inventory` | 2/2 | [6, 7] | 1 | final | yes |
| `local` | `t2-ledger` | 2/2 | [5, 11] | 6 | final | **no** |
| `local` | `t2-report` | 2/2 | [8, 11] | 3 | final | yes |
| `local` | `t3-boundary` | 2/2 | [8, 10] | 2 | final | yes |
| `local` | `t3-cache` | 2/2 | [6, 10] | 4 | final | yes |
| `local` | `t3-extension` | 2/2 | [6, 7] | 1 | final | yes |

- `flash`: **67%** stable (8/12)
- `local`: **75%** stable (9/12)
```

The command exits 1. That is the verdict, not a crash: at least one arm is unstable. Two lines at the bottom carry the decision — `flash` {{num:budget_flash_unstable}} tasks stable, `local` {{num:budget_local_unstable}} — and the rule behind them is printed above the table in its short form. A task is stable when the range of its step counts across repetitions lies within 50% of its median and all its repetitions agree on the solved verdict (a task that passes once and fails once is unstable); an arm passes when 80% of its tasks are stable. The `Stable` column applies both clauses. The rule is computed per arm, and the tool says why in the same paragraph: pooling arms would measure the gap between them, not the noise inside either.

Work the arithmetic once. The `flash` row for `duration-spec` records steps {{num:budget_spread}}, a spread of 9 around a median of 16.5; half of 16.5 is 8.25, so the task is unstable and is marked so. Its neighbour `breadth-fixes` records `[9, 12]`, a spread of 3 against a median of 10.5, and passes. Both tasks were solved in both repetitions; what separated them is not whether the agent got there but how much the route varied on the way. Four `flash` tasks fail this test — `duration-spec` and `rollback` on spread, `coupled-api` and `expr-eval` because their two attempts disagree — and three `local` ones do (`duration-spec` on the verdict, `expr-eval` and `t2-ledger` on spread); both arms fall short of the 80% threshold.

Read the drift section of the output again before reading the stability verdict. It says no setting differs from the reference, so neither arm is running a different clock than the spec names. The spread in these tasks is the ordinary width of an agent's route at two repetitions, and it is a budget question anyway: a task can only show a step spread if the cap leaves it room to spread, and the tightest cap turns spread into `step_limit` stops instead. The chapter's lab runs the same command and checks these four lines; its exit code is the check. The {{num:budget_flash_unstable}} and {{num:budget_local_unstable}} figures and the 50%/80% rule belong to m4's rows as the companion's convenience, not as a general threshold for other corpora.

**Named failure mode — pooling arms to measure noise.** Symptom: a task whose two arms work at different step counts is called noisy — the pooled range is wide, and the "spread" being measured is the distance between the arms; a task stable in both arms gets marked unstable. Fix: compute median and spread per arm, apply the 80% rule per arm, and read a pooled range as an arm gap.

### Point 4 · The step budget you already met

Point 2 was a clock the literature moved. Chapter 9's matrix was the same thing in a different field. Both arm files carried `max_steps: 40`, a field the reference driver does not name; under it, the one task with headroom, `expr-eval`, hit `step_limit` at {{num:m4_burn_steps}} steps having spent {{num:m4_override_tokens}} tokens. With the override removed, the same model finished the same task in {{num:m4_clean_a}} and {{num:m4_clean_b}} steps. Nothing about the task changed between those two sentences. The cap made the attempt end; it did not make the task harder, and the tokens it burned bought nothing except a larger number in a column.

The two cases are the same object: a budget written into a run file, one field named `timeout_s`, one named `max_steps`. A report has no column for either unless someone adds one, and the summary table looks the same in both directions — a solved count and a pass rate do not say whether the attempt stopped early. That is why the stop class has to be printed beside the step count: `step_limit` at {{num:m4_burn_steps}} steps says "the budget ran out", while `final` at {{num:m4_clean_a}} steps says "the task was done". Both can be marked unsolved, and they mean opposite things about the agent.

**Named failure mode — a step count at the cap read as a property of the task.** Symptom: the task called hardest stops at `step_limit` in every repetition, its token count dominates the arm's total, and the difficulty disappears the moment the cap is lifted. Fix: print the stop class beside the step count, and test the claim by removing the cap once before believing the ranking.

### Point 5 · Settings live in the report

Chapter 9 ran the other half of `heval repro`, the one with `--reference`, on two committed reports: a merged run and the m4 reference. The first line of that diff reported {{num:repro_drift_count}} settings different between them, and named the fields that reached the agent: model, reps, route, timeout_s. Two of those fields are the experiment a reader expects — model and route, the thing being compared. The other two — a repetition count (`reps`) and a budget (`timeout_s`) — are the ones nobody remembered, and there is a reason: an arm file can set `max_steps` and a merged run can set `timeout_s`, and neither shows up as a column in the table of results.

That is the whole failure in one image. A reader who looks at the solved count and not at the diff has compared two experiments whose clocks and repetition counts differed, and has attributed the difference to the model. The tool prints the diff so that the sentence cannot be written by accident; the first line of the table and the first line of the diff belong to the same claim.

The rule this gives a report is short. An unbudgeted score is partly a score of patience, so the budget belongs in the line a reader reads: in the report's configuration block, and in the table header or a column beside the number, at the same height as the pass rate. A score that cannot name its budget cannot be compared with any other score — including a rerun of itself a week later on a different afternoon. Chapter 17 reads the same fields from the cost side; tokens per solved is a budget measurement reported as a price.

**Named failure mode — a settings diff run after the number is quoted.** Symptom: the drift table exists and is correct, but the number was pasted into a slide or a chapter first, and the diff then reports that a field differed. Fix: run the diff before reading the table, and treat its first line as the caption that a number has to earn before it is quoted.

### Point 6 · The budget was not pinned

The counter-example is the two passes of the m4 matrix, side by side. Pass one: both arm files carried `max_steps: 40`. Pass two: the field was removed. Both were labelled as the same matrix with the same two models, same twelve tasks, same two repetitions; the only visible difference in the summary was the counts. Pass one was not a wrong result about the models — it was a correct result about a configuration nobody intended to run, and the reason anyone knows that is that a stop class was read on a task whose step count sat at the cap.

Put the two configurations in one frame and the sentence writes itself: comparing two arms whose budgets differ is not a model comparison, it is a comparison of how each arm spent its clock. One arm with `timeout_s: 900` against one with `timeout_s: 420` differs in the same way. Two arms with `max_steps: 40` against one with no cap differ in the same way. The gap you measure is then partly the gap between two budgets, and the only way to be sure it is not is to pin the four numbers the spec names — time, tokens, retries, steps — in the run file, and diff the file that a number came from *before* the number is read.

**Named failure mode — the budget was not pinned.** Symptom: the same task flips its step count and stop class when a field changes. Fix: pin time, tokens, retries and steps in the run file, and diff it with `heval repro` before trusting a number.

A budget pinned in the run file, printed in the report, and diffed before a table is read: those three steps are this chapter's deliverable. None of them is statistical. Statistics can tell you how much a contrast could have moved by chance; it cannot tell you that the agent you gave a longer clock to was the one that won.

## Self-check

1. A report gives two arms and `heval repro` with a reference reports `timeout_s` 420 against 900. What is the difference between the rows a measurement of, and what is the smallest thing you would do before quoting it?
2. In the repro output `duration-spec` for `flash` is {{num:budget_spread}} and `breadth-fixes` is `[9, 12]`; which task passes the stability test and by how much arithmetic?
3. The drift section says no setting differs from the reference and the command still exits 1. What did the command decide, and which section of the output did it read to decide that?

## How this chapter connects

Chapter 20 turns the pin into a template: six dimensions a report must declare, none optional, and the budget is the dimension this chapter has been pinning. Chapter 22 takes the last step and reads a result as a matrix of settings rather than a point, which is where a budget column stops being a footnote and becomes an axis.

[^benchmarks-as-software]: Buchanan, E. K., Zhou, C., & Linderman, S. W. (2026). Benchmarks as Software: Terminal-Bench and the Case for Continuous Benchmarks. arXiv:2611.08417. <https://arxiv.org/abs/2611.08417>
