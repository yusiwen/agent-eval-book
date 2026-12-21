<!-- status: done -->
<!-- evidence: M -->
<!-- lab: labs/26-a-second-harness/lab26_adapters.py -->

# Chapter 26 — A Second Harness Catches Three Assumptions

> **Thesis**: Porting the record to a real second product is the only proof that it is not one product's shape — OpenCode `{{num:plan_m5_version}}` caught three assumptions in the driver (how the model arrives, what a run returns, where the trajectory lives), while the same two tasks read across the two harnesses differ by {{num:ad_steps_ratio}} in steps and {{num:cost_ratio}} in tokens.
>
> **Deliverable**: the five functions an adapter must expose, the one-line capability declaration that stops a driver assuming a config file, and a reading of a two-harness table in which one arm is a tie on the solved column and one arm is not a comparison at all.

## What this chapter is about

Chapter 13 defined one attempt — prompt, work copy, record, verdict — in a vocabulary no harness owns, and chapter 14 fixed one task and the corpus that owns it. Both were written against a single harness. A schema with one implementation is a description of that implementation, and from inside you cannot tell the two apart: every field fits, every test passes, and "one attempt" is still, quietly, whatever that harness wrote down.

Milestone M5 of the companion repository was aimed at that risk. Its goal was not to support a second product but to make the schema fail: drive a harness nobody on the project had designed the record around, and count the places where the record had stopped being a vocabulary and become a photograph of one tool. The product was OpenCode `{{num:plan_m5_version}}`, driven through its own command line — `opencode run --format json --auto --model …` — with an adapter that reads its event stream into the same Attempt contract.

An adapter written from the specification alone would fill the fields because they are there, and ask nothing. OpenCode raised three, all three in the driver rather than in the new adapter; each had been true of TinyCode and written down as if true of harnesses. Chapter 25 read this milestone back as one line of the project's arc; here it is the subject.

- [ ] A second real product is the only proof
- [ ] Assumption 1: how the model arrives
- [ ] Assumption 2: what a run returns
- [ ] Assumption 3: where the trajectory lives
- [ ] The stop vocabulary proven to be a superset
- [ ] The two tasks, and the arm that did not compare

### Point 1 · A second real product is the only proof

The companion registers {{num:ad_adapters}} adapters, both exposing the same {{num:ad_contract}} functions. That list is the contract: an adapter is a module with those five names, and adding a harness means implementing them rather than editing the report.

| Function | What it must do | What breaks if it does the wrong thing |
|---|---|---|
| `fingerprint(binary)` | name the tool that produced a score: a version, a revision, a digest | two releases of one tool merge into one row of the report |
| `prepare_workcopy(task, dest)` | copy the task tree into a fresh directory, leaving out what the agent must not see | an attempt runs on a tree an earlier attempt has edited |
| `run(...)` | one subprocess with the prompt, the work copy and an isolated state directory; one result back | a hung harness holds a worker, or one run's state leaks into the next |
| `install_hidden(task, workcopy)` | put the withheld suite in after the run, before grading | the agent is graded on tests it could read, or on none |
| `attempt_from_run(...)` | project the harness's own record into the attempt vocabulary | the "record" turns back into a copy of one harness's log |

{{figure:16}}

Figure 16 shows one attempt schema shared by two harnesses, and the three assumptions OpenCode exposed. The five names are unremarkable; who writes the sixth product that has to satisfy them is the point. A toy adapter would have been written by someone who had just read the contract: it would emit the events the schema has names for, stop with the values the stop table lists, and be corrected wherever it disagreed. It would pass and prove nothing, being the schema's own image. OpenCode was written by someone who had not read the contract, and it produced three disagreements — no config file to put a model in, a stdout stream instead of a file, two stop reasons where the table has seven. Those disagreements are the result.

**Named failure mode — the second harness that agrees with you.** Symptom: the second adapter passes on its first run, fills every field, raises no question, and the diff between the two adapter modules is three renamings. The fix is to choose a product nobody designed the schema for, drive it through its own command line and its own documentation, and treat the questions it raises as the milestone's delivery.

### Point 2 · Assumption 1: how the model arrives

The driver called `run(...)` with `model=None`, and the comment beside it said why: the arm's model is already in its config overlay. On TinyCode that is exactly true. A TinyCode model is named in `config.json` under `agents.<mode>.model`, and the overlay an arm carries is merged into that config before the run; an earlier correction had found that sending `--model` where the reference runner sends none changes the trajectory.

On OpenCode the same sentence is false, and nothing about it looks false. There is no config file; `--model provider/model` is the only way in. A driver that passes `None` runs whatever model OpenCode defaults to, while the arm's name — the model the report will print — sits in the variant file and never reaches the process. Nothing fails: the run succeeds, the stop is `final`, the projection fills every field, and the table attributes the score to a model that may not have run.

| What the harness needs to be told | TinyCode | OpenCode |
|---|---|---|
| Where the model is named | `config.json`, `agents.<mode>.model` | `--model provider/model` on the command line |
| A config file to write | yes — merged from the arm's overlay | none |
| What the old driver sent | `model=None`, correct | `model=None`, which would run the default route |
| Declared on the adapter | `MODEL_IN_CONFIG = {{num:ad_tinycode_mic}}` | `MODEL_IN_CONFIG = {{num:ad_opencode_mic}}` |

One line in the driver follows from the table: pass `None` when the declaration is true, the arm's model when it is false. The table is the point, not the line. A driver that says *if this is the opencode adapter* has already lost — the third harness needs a third branch, in driver code where nobody writing an adapter will look.

**Named failure mode — a score attributed to a model that never ran.** Symptom: the report prints the arm's model name, the harness's own record shows another route or none, the token counts do not fit the model claimed, and the run itself is clean. The fix is a declaration on the adapter plus the two fields the record already has: `model.requested` from the arm, `model.served` from what the harness reported, an empty list when nothing was reported.

### Point 3 · Assumption 2: what a run returns

`run_arm` expected a `RunResult` dataclass: exit code, stdout, stderr, duration, trajectory path, home, timed-out flag, and a seed block saying what was copied and what was forced. The OpenCode adapter returned a plain dictionary, and the driver died on `result.duration_s` the first time it reached that line, before a record was written.

That crash is the good outcome. A forgiving driver — `result["duration_s"]` at one call site, `getattr(result, "seed", {})` at the next — would have finished and printed a table: a wall clock from a key that exists for one harness and is defaulted for the other, a seed block populated on one row and empty on another, a trajectory path that is a `Path` here and a string there until the code calling `.exists()` stops working for half the report. Every cell looks measured; none was. A permissive read turns a contract mismatch into a missing value, and a missing value in a table reads as a small number, not an absence.

"One report format" is a promise about one object, not one layout of columns. Two shapes in one driver mean the report printer carries two dialects, every later field is added twice, and nothing stops the two additions disagreeing about units. The fix is the smallest one available: the OpenCode adapter returns the same `RunResult`. Today the class is imported from the TinyCode module; with a third adapter it moves to a module named for the contract — the object is the contract, the import path an implementation detail.

**Named failure mode — a driver that accepts both shapes.** Symptom: the result is read defensively (`getattr`, `.get`, `if isinstance(result, dict)`), defaults differ between the harnesses, and one harness's rows carry a zero duration, an empty seed block and a null trajectory path. The fix is one return type, an exception on anything else, and no duck typing at the boundary between a harness and the record.

### Point 4 · Assumption 3: where the trajectory lives

TinyCode writes one JSONL file per run under `$HOME/.tinycode/trajectories/`, and the adapter's entire state isolation is a redirected `HOME`, so the location follows from the home. OpenCode does neither: it streams newline-delimited JSON to stdout, and its session store is elsewhere. The adapter captures the stream, writes it where it did its work — `opencode-events.jsonl` beside the attempt's state — returns that path on the result, and parses the file it wrote rather than a location it inherited.

Where the failure lands matters as much as that it lands. A report hard-coding the `$HOME` convention would work for the first harness and break on the second in the last step, after the run is paid for, when the report hashes or replays the trajectory. Keeping the raw record is a rule, not a nicety: `trajectory.path` and its digest are what let a later claim be recomputed from the original. A null path means no digest, and that harness's attempts are quotations.

The same redirect carries a second lesson, from the project log. Chapter 12 puts environment in the configuration with the same standing as model and harness, and a redirected home is where that slot becomes visible. A clean home was hiding the toolchain: Go on that machine is a mise shim whose data lives under `$HOME/.local/share/mise`, so a redirected home printed `mise ERROR go is not a valid shim`, the agent's test tool failed before reaching the compiler, and solvable exercises came back as `error` stops. The fix was symlinks for mise's share, config and state — each missing one a different failure that looks like a task failure from inside an attempt. So "the harness keeps its state under `$HOME`" is a property of one harness; and the redirect that gives an attempt a clean state can hide the environment the task needs. Both halves belong on the result: the home, and what was seeded into it.

**Named failure mode — the trajectory path is a schema field.** Symptom: `trajectory.path` is null on one harness's rows, or the report raises a missing-file error only for the second harness and only when re-reading. The fix is that the adapter decides where the raw record lives and returns the path, the record stores path and digest, and no path convention belongs in the report.

### Point 5 · The stop vocabulary proven to be a superset

The record's stop table lists seven values — the spec heading above it says six, and this chapter follows the table — and chapter 13 established that none is a verdict. What the second harness settles is whether that list describes one product or is a vocabulary wider than any product needs. OpenCode produces `stop` and `tool-calls` as step reasons and nothing else — no step-budget stop, no token-budget stop, no cancelled. Exactly one of the seven is reachable from its end event: the adapter's entire mapping is `{{num:ad_stop_map}}`. Every other reason ends the run with no verdict, which the adapter writes as `error`.

The omission is deliberate. `tool-calls` inside a run means the assistant's turn ended by asking for tools and the loop continues — a step's reason, not a run's ending. A run whose last reason is still `tool-calls` stopped in the middle of its own loop, with no answer produced; the harness has no word for it and the adapter does not invent one. A schema that grew a stop value per harness would be a union of products, and a report built on a union says nothing about a third.

What keeps a superset honest is a field on the attempt: `stop_vocabulary`, the reasons the harness actually emitted in that run. With it, a reader tells "this harness has no `step_limit`" from "this run did not hit one". Without it, a table with no `step_limit` rows invites the conclusion that the budget was generous.

One thing the port confirmed. OpenCode's `step_finish` carries a `reason` and a `tokens` object; TinyCode's `step.end` carries the step's end and the run's totals. The mapping is close to one-to-one: a step where a harness finishes an assistant turn, tokens where it reports them. Two products written by different people settled on the same shape for "one turn of the loop" — what it looks like when an abstraction was not invented for one tool.

**Named failure mode — trimming the schema to the vocabulary you have seen.** Symptom: a stop value no current adapter can emit is deleted as unused ("nothing produces budget"), and later a harness that does hit a budget stop is recorded as `error`, or worse as `final` with a wrong fix. The fix is to keep the superset, record the vocabulary on each attempt, and map an unknown reason to the class that says "no verdict".

### Point 6 · The two tasks, and the arm that did not compare

The m5 matrix is the smallest comparison in this book: two tier-1 tasks (`dedupe` and `reverse-words`), one attempt each, three configurations across two harnesses.

| Configuration | Harness | Model route | Solved | Median steps | Median tokens |
|---|---|---|---|---|---|
| `tc-flash` | tinycode | `deepseek-flash` | both tasks | {{num:ad_tc_steps}} | {{num:cost_m5_tc_median}} |
| `oc-deepseek` | opencode | `opencode/deepseek-v4.1-flash-free` | both tasks | {{num:ad_oc_steps}} | {{num:cost_m5_oc_median}} |
| `oc-glm` | opencode | `opencode/glm-5.3-flash-free` | neither task, both attempts `error` | none spent | not defined |

Read the solved column first: two arms solved every task, so it says they are equal. Read across: the arms that tie on solved took {{num:ad_tc_steps}} steps and {{num:cost_m5_tc_median}} tokens at the median against {{num:ad_oc_steps}} steps and {{num:cost_m5_oc_median}} tokens — {{num:ad_steps_ratio}} in steps and {{num:cost_ratio}} in tokens. That is the harness axis of chapters 11 and 12 in one table: the row names a model, and the thing that moved was the loop. Chapter 17 read the same table for its cost columns.

Two caveats. With two tasks and one attempt each, each arm's median is one of its two attempts. And the arms do not share a model route: harness and model differ at once. So {{num:cost_ratio}} compares two configurations — enough to show what a tie on the solved column hid, not enough to attribute the gap to a vendor.

The third arm is the counter-example. `oc-glm` returned `provider.no-route: Model unavailable` on both attempts: neither task solved, no steps, no tokens, both stops `error`. That is not a model failing at code but a request the provider refused, and it is the difference the stop vocabulary exists for. Reading that row as a score reads a routing failure as ability; a driver that crashed on a provider error would have lost the table entirely.

One command reads the two adapters and the committed matrix and prints all of it:

```bash
python3 -m booklab.adapters
```

```
adapters: opencode, tinycode (2)
contract functions present in both: fingerprint, prepare_workcopy, run, install_hidden, attempt_from_run (5)
MODEL_IN_CONFIG: tinycode=True opencode=False
opencode STOP_BY_REASON: stop -> final (1 mapping)
m5 tc-flash: median 28 steps · 328274 tokens
m5 oc-deepseek: median 5 steps · 5941 tokens
median steps ratio: 5.6x · token ratio: 55.3x
```

The program is unimpressive on purpose: it imports both adapter modules from the pinned companion, prints the contract functions both carry, the two declarations, the one-entry mapping, then reads the merged matrix and divides two medians. It names no harness except to ask each module for its own facts. The lab wrapper exits non-zero if a line is missing, so the day a third adapter forgets `install_hidden`, this page goes red before a report does.

**Named failure mode — one adapter's assumptions become the schema's description.** Symptom: a contract field only one harness can fill — a trajectory path inside `$HOME`, a step unit only one loop counts — or a driver that assumes a config file exists, in a contract that still passes because the only adapter tested this week is the one it was written for. The fix is a capability declared on the adapter (`MODEL_IN_CONFIG`), one return type shared by every adapter, a per-attempt record of the stop vocabulary, and the habit of adding a second real product before trusting a report shape.

**Named failure mode — a refused model read as a result.** Symptom: an arm's row shows no steps, no tokens and a zero score, the report ranks it last, and no cell says `error`. The fix is to read the stop column before counting anything and to print "not measured" wherever the stop means no answer was produced.

## Self-check

1. The driver passes `model=None` and the arm's model name still appears in the report. What would have to be true for that score to belong to the named model, and which declaration tells you whether it is?
2. One adapter returns a dictionary and the other a dataclass. Why is a driver that reads both defensively worse than one that crashes on the first line? Name two cells that would look measured and be absent.
3. OpenCode never emits `step_limit`. Which field on the attempt stops a reader concluding that the harness does not need one, and what goes wrong if the schema deletes the value instead?

## How this chapter connects

The forward pointer here goes to your own second product rather than to a page; the chapters after this one audit a whole evaluation (chapter 30), take other agent shapes (chapter 31), and ask what changes when the weights do (chapter 32). The concept handed off is the capability declaration: a schema is a vocabulary only once a second implementation has tested it, and what makes that implementation evidence is that it was written without reading the schema. Chapter 13 gave you the attempt it fills, chapter 14 the task it copies, chapter 17 the cost column the two harnesses split, chapter 25 the milestone arc.
