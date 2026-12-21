<!-- status: done -->
<!-- evidence: D -->
<!-- lab: labs/13-one-attempt/lab13_record.py -->

# Chapter 13 — One Attempt, Recorded in a Neutral Vocabulary

> **Thesis**: One attempt is one trip through the loop — a prompt, a work copy, a record, a verdict — and the verdict is the task's, not the harness's; the record that holds it was not invented for the first product, because two independent projections of the same raw trajectory agree on it field for field.
>
> **Deliverable**: the record's field map — every section, what it holds and whose property it is — plus one command that prints a single attempt in that vocabulary.

## What this chapter is about

Every number in the first twelve chapters is a sum over attempts. A pass rate divides attempts, an agreement rate groups them, a median step count sorts them. And until this point the attempt itself has been a black box: you have been adding up a quantity nobody defined.

That is survivable while there is one harness, because whatever that harness writes down becomes the unit by default. It stops being survivable the moment a second harness arrives: if the record is the harness's own log, then "solved", "steps" and "stopped" mean whatever the author of that log meant, and a table that adds two harnesses together is adding two different words. The companion repository says this out loud in `spec/record.md`: the record is written in a vocabulary no harness owns, and an adapter's whole job is to fill it in.

This chapter reads that page closely: what one attempt is, what the record around it holds, which of its fields are the task's verdict and which are only observation, and how a raw TinyCode trajectory becomes a record without anybody interpreting it. Then it does what this book does with a claim: builds the projection a second time, independently, and checks the two agree — the evidence that the record format is a format rather than a description of one codebase.

- [ ] One attempt is one trip through the loop
- [ ] The record's sections, and whose property each one is
- [ ] Stop is not a verdict
- [ ] The three arrays
- [ ] A projection, not an interpretation
- [ ] The lab: two projections agreeing

### Point 1 · One attempt is one trip through the loop

One attempt is one trip through the loop: a prompt, a work copy, a record of what happened, and a verdict. The prompt is the task's instructions plus whatever the arm adds. The work copy is a directory that starts empty of everything the attempt did not put there, plus, for a harness that keeps state in the home directory, a fresh state directory as well. The record is the raw trajectory the harness wrote and the projected record built from it. The verdict is the task's grade command, run in the work copy after the attempt is over. Figure 9 draws the shape: task, attempt, record, report.

{{figure:9}}

Read the sentence in the spec again, because its second half is the whole design: *the verdict is the task's, not the harness's; everything else is observation*. The harness reports what it saw — how many steps, how many tokens, how the loop ended, which tool calls were refused. Whether the work copy passes the test is not something the harness is asked. The grade command is specified by the task, run by the adapter in the work copy after the run terminates, and it is the only thing in the record that counts as an answer.

The work copy matters as much as the verdict. One attempt, one fresh work copy, one fresh state directory: if attempt two inherits attempt one's edited files, then the second attempt is measuring the first one's leftovers, and the arm's rate has a memory in it. The same suspicion is why a test file's bytes are hashed before and after the attempt. A pass obtained by weakening the test is not a pass, and `grade.tampered` is the field that says so.

**Named failure mode — the harness grading itself.** Symptom: `grade.solved` agrees with what the agent printed about itself, or a run that died before producing an answer is recorded as a failed answer rather than as ungraded. The harness's own words have been copied into the verdict slot. The fix is structural: the grade command belongs to the task, runs outside the harness, and a harness that never finished leaves `solved` null rather than false.

### Point 2 · The record's sections, and whose property each one is

The record is one JSON object with the sections below. Read the third column as carefully as the second: a field whose owner is the task cannot be overruled by the harness that produced the run, and a field whose owner is observation cannot be turned into a verdict later.

| Section | What it holds | Whose property |
|---|---|---|
| `spec`, `task`, `arm`, `rep` | schema version, task slug, arm name, repetition index | the experiment's identity |
| `harness` | name, binary digest, revision | the harness's identity, written by the adapter |
| `model.requested` | the planned route as `provider/model` | the plan's |
| `model.served` | the routes that actually answered, in first-seen order | observation |
| `started_at`, `duration_s` | wall-clock start, and duration from `run.end` | observation |
| `exit` | the harness process's exit code | observation |
| `outcome` | `stop`, `steps`, `tokens`, `cost` | observation |
| `llm_calls`, `tool_calls`, `failovers` | one element per call or route switch; Point 4 opens them | observation |
| `grade` | `command`, `exit_code`, `solved`, `tampered` | the task's verdict |
| `stdout` | digest and character count of the grader's output | the task's, stored by hash |
| `trajectory` | path and digest of the raw file | the primary source |
| `extra` | flags such as a truncated run, plus harness-specific blocks | adapter, no meaning promised |

Only one field in that table is a verdict: `grade.solved`. Everything else answers "what happened" rather than "did it work", and the two questions get two fields on purpose. `exit.code` is the harness process's status; `grade.exit_code` is the grade command's, and an adapter that writes one into the other will go on agreeing until the first crash makes them disagree.

The pair that carries most of the weight is `model.requested` and `model.served`. On the fixture the requested route is `{{num:rec_requested}}` and the served list is `{{num:rec_served}}`. The first is a plan: it comes from the run's opening event and says what was asked for. The second is built from the `route` recorded on each model call, in the order the routes first appear, so it says what answered. A run that failed over to a backup route was not a run on one model, and the two fields are how the record refuses to pretend otherwise. On a run whose calls record no route, `served` is empty — an empty list means "not recorded", never "the requested model served it".

`stdout` stores a digest and a character count rather than the text, and `trajectory` a path and a digest, because the projection is a reading and the raw file is the evidence any later claim can be recomputed from.

**Named failure mode — two observers in one field.** Symptom: `exit.code` and `grade.exit_code` are equal on every attempt in the report, including the ones where the harness crashed and the grade command never ran. One field has been written by copying the other, and the crash has become invisible. The fix is to keep the two commands' statuses apart and to leave `grade` empty on a run that left nothing to grade.

### Point 3 · Stop is not a verdict

`outcome.stop` has seven values (the spec's heading says six, its table lists seven; the table wins), and the report's summary table shows one of them next to a solved count, which is how a stop turns into a verdict by accident.

| `stop` | Meaning |
|---|---|
| `final` | the model answered and the loop ended |
| `budget` | a token budget stopped the run before another call |
| `step_limit` | the step budget ran out |
| `blocked` | a terminal refusal ended the run |
| `timeout` | the harness killed it at the wall-clock bound |
| `error` | the provider call or a summary call failed |
| `cancelled` | the context was cancelled |

The distinction that matters, and that a solved count hides, is that `final` and `error` are opposite kinds of event. A run that ended `final` produced an answer that may be wrong. A run that ended `error` produced no answer at all, and its step count is the length of a story that was cut off. A column that lists the two together under "not solved" reports one number for two situations that call for different next moves: one is a harder task, the other is a broken route. The companion's spec records the instance: in the TinyCode baseline `build` had one failure in 36 attempts and it was an `error` — a harness failure recorded in the same column as a wrong fix.

So the record holds two independent questions. How did this loop end — that is `stop`. Did the work copy pass the test — that is `grade.solved`. Each is recorded from a different source, and neither is ever computed from the other: `stop` is never derived from `grade.solved`, and `grade.solved` is never derived from `stop`. The fixture's outcome line prints `{{num:rec_steps}}`, `{{num:rec_tokens}}` and `{{num:rec_duration}}` — the loop's own tally of what it spent.

The proof that the two columns are independent is a pair of numbers from the companion's `limited` arm: it ended every one of its attempts on `budget`, and it still solved a majority of its tasks. Both halves are true of the same arm. The fix landed in the work copy before the budget ran out; the call that would have reported it had no budget left. A stop of `budget` therefore says nothing about whether the work was right, and a stop of `final` says nothing about whether it was either.

**Named failure mode — a stop column computed from the verdict.** Symptom: `stop` is `final` exactly on the attempts that solved, and never on any other; raise the step budget and the stop distribution moves while nothing else in the record does. One column has become a copy of the other. The fix is to write `stop` from the loop's own end event, delete any line of code that reads `grade` to choose it, and check that the limited arm's pair stays possible in your data.

### Point 4 · The three arrays

Three per-call arrays carry the detail that the totals throw away: one element per model call, one per tool call, one per route switch.

Each `llm_calls` element holds `step`, `duration_ms`, `ttft_ms`, `outcome` (`final`, `tool_calls` or `empty`), `tokens` and `route`. The field to stare at is `ttft_ms`, time to first token, because of how it behaves when nothing streamed: it is **absent, not zero**. The fixture prints `{{num:rec_ttft}}`, and the call without the field is the call that never streamed a token to the client. Written as zero it would enter an average as an instant first token — the best possible observation — when no observation exists; absent lets a reader count how many calls were observed.

Each `tool_calls` element holds `step`, `call`, `tool`, `args`, `result`, `duration_ms` and `status`, with `args` and `result` stored as a digest plus a character count. `status` has six values, and they are not interchangeable:

| `status` | Reading |
|---|---|
| `ok` | the tool ran and returned |
| `error` | a tool that failed |
| `refused` | the harness refused the call — a rule it enforced |
| `denied` | the harness denied the call — a rule it enforced |
| `blocked` | the harness blocked it — a rule, not a failure, stopped it |
| `timeout` | the call exceeded its bound |

`refused`, `denied` and `blocked` are the harness enforcing a rule; `error` is a tool that failed. Counting them together reports one number for two different things, and the report will then blame a tool for a policy. The fixture prints `{{num:rec_status}}`.

Each `failovers` element holds `step`, `from`, `to` and `reason`; the fixture prints a reason of `{{num:rec_reason}}`. They are recorded so that a cost figure is attributable to the route that charged it. `outcome.cost` is a list of amounts, and without the reason and the route names a reader cannot say which model earned which charge — the companion makes the point plainly: a run that silently moved to a different model mid-task did not measure one model. A failover is also not an error. It is a recovery, it leaves `stop` alone, and it is the reason `model.served` can hold more than one name.

**Named failure mode — a refused call counted as a failed tool.** Symptom: the tool error rate jumps the day a permission rule ships and no tool changed; `denied` sits in the same bucket as `error`, so the policy's work reads as the tool's unreliability. The fix is six statuses and two collectors: harness-enforced rules apart from tool failures.

### Point 5 · A projection, not an interpretation

TinyCode writes one JSONL file per run, with six event types inside an envelope of `v`, `type`, `run`, `parent`, `session`, `agent` and `at`. The adapter that turns that file into a record is a pure projection: no guessing, no filling in, and the mapping table is the entire adapter.

| TinyCode event | Attempt field | Note |
|---|---|---|
| `run.start` | `model.requested`, `harness.name`, `started_at` | `provider`/`model` is the route **planned**, not served |
| `llm.call` | `llm_calls[]` | `ttft_ms` omitted when nothing streamed; `route` feeds `model.served` |
| `route.failover` | `failovers[]` | |
| `tool.call` | `tool_calls[]` | |
| `step.end` | — | redundant with `run.end.steps`; dropped |
| `run.end` | `outcome.*`, `duration_s` | `stop`, `steps`, `tokens`, `cost` |

Two rows in that table are the ones to check against a real file. `run.start` supplies the requested route and nothing else about the model: the opening event records what was going to be tried, so the field is named `requested` and read as a plan. And `step.end` is dropped, not lost — the same information arrives in `run.end.steps`, and the projection's transcript prints the counts of the five event kinds it consumes, so a reader can compare that sum with the file's line count and see which events were discarded.

The row that is not in the table is the interesting one: a file with no `run.end`. The run was cut off before the loop wrote its own ending. The projection then writes `stop` as `timeout` and sets a `truncated` flag in `extra`. That is not an observation — the loop never said how it ended — and the flag is how the record keeps the default from being quoted as one. A reader who filters on `stop = timeout` gets a category with a boundary in it; a reader who does not look at `extra` will treat a crashed run as a run that ran out of time.

**Named failure mode — an adapter that interprets.** Symptom: two runs with visibly different raw files project to the same record, because the adapter filled in a plausible value where the field was empty; or an event kind the adapter does not recognise vanishes from the record without a trace. The fix is the table above and nothing else: every field traceable to one event, a missing value left `null` or absent, anything the table does not cover parked in `extra` where no reader will mistake it for an observation.

**Named failure mode — the crash that reads as finished.** Symptom: a trajectory with no `run.end` comes back with `stop = final`, and the only way to notice is to open the raw file. The fix is a default of `timeout` plus the `truncated` flag, so that the absence is visible in the record itself.

### Point 6 · The lab: two projections agreeing

Here is the whole chapter in one command. It reads the committed full fixture through the book's own projection and prints the record:

```bash
python3 -m booklab.record
```

```
file: tests/fixtures/tinycode_full.jsonl
events: run.start 1, llm.call 2, tool.call 2, route.failover 1, run.end 1
model requested: deepseek-flash/deepseek-v4-flash · served: deepseek-flash, backup
outcome: stop=final steps=2 tokens=2200 duration_s=5.0
llm_calls: 2 (ttft_ms present on 1) · tool_calls: 2 (status ok, denied) · failovers: 1 (rate_limit)
```

Read it as a checklist against the tables. The events line counts what the projection consumed. The model line separates the requested route from the routes that answered. The outcome line reports the loop's own accounting, and the last line reports the three arrays: how many calls carried a `ttft_ms`, the tool statuses, and the failover's reason. Nothing on those five lines is a verdict — the grade is not in this record at all, because the fixture is a trajectory and the grade belongs to the task.

The part that makes this evidence rather than demonstration is that `booklab/record.py` was written from the companion's mapping table without importing `heval.project`, and the lab asserts the two projections produce equal records on three fixtures: the full one above, a minimal one with a single call and no tool events, and a truncated one with no ending. The lab also prints the two edge cases:

```bash
python3 labs/13-one-attempt/lab13_record.py
```

```
model: deepseek-flash/deepseek-v4-flash · served deepseek-flash, backup
outcome: stop=final steps=2 tokens=2200 duration_s=5.0
llm_calls 2 (ttft_ms on 1) · tool_calls 2 · failovers 1
projection agrees with heval.project on tinycode_full.jsonl
tinycode_minimal.jsonl: stop=final truncated=False
tinycode_truncated.jsonl: stop=timeout truncated=True
lab13: ok
```

The minimal fixture is the case with no `route` on its call, so its served list is empty and its tokens come from `run.end`. The truncated fixture is the case with no `run.end`, and the line shows the default and the flag together. Two implementations built from one table, landing on the same record including those two cases, is evidence that the table has a single reading: not that the projection is right about the world, but that the format is not a property of the first product that implemented it.

**Named failure mode — filling an unobserved field with a default.** Symptom: `ttft_ms` is `0` on a call that never streamed, so a median time to first token reads instantaneous; `model.served` equals `model.requested` on a run whose calls carry no route; `cost` is `0` where the provider reported no price. Each one turns an absence into a claim, and the claim is that the agent was fast and the run was free. The fix is the rule the specification states in one line — unknown is not zero, and not free — carried by `null` or an absent key, with an explicit flag (`truncated`, `cost_unknown_calls`) wherever the absence itself is worth reporting.

One more rule from the same page, because it will bite a reader of old reports. `spec` is an integer, and a change that breaks compatibility bumps it. A reader that meets a higher `spec` must refuse rather than do its best: a projection that silently drops a field is how two numbers that look comparable stop being comparable.

**Named failure mode — a best-effort read of a newer record.** Symptom: two reports from two schema versions are diffed field by field, agree on everything they share, and one of them quietly lacks the field that changed the conclusion. The fix is to compare `spec` before any field and stop on a version mismatch rather than project what you can read.

## Self-check

1. The record has one verdict field. Name it, say who writes it, and say why `exit.code` is not it.
2. An arm ends every attempt on `budget` and still solves a majority of its tasks. What would a stop column computed from `grade.solved` have recorded, and what does the real pair tell you?
3. A trajectory arrives with no `run.end`, a call with no `ttft_ms`, and no `route` on any call. What does the projection write into `outcome.stop`, `llm_calls[].ttft_ms` and `model.served`, and what is the one field that explains the first of the three?

## How this chapter connects

Chapter 14 closes the other half of the unit: a task is a prompt, a work copy setup and one grade command, and a corpus owns those and nothing else. Chapter 16 turns attempts into three rates that divide the same rows differently. Chapter 26 puts a second harness behind this record, where its adapter's whole job is to fill it in; and chapter 28 builds the failure classes that `outcome.stop` and `tool_calls[].status` make countable.
